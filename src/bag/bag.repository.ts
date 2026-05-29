import { Injectable, NotFoundException } from '@nestjs/common';
import { KyselyService } from '@anchan828/nest-kysely';
import { randomUUID } from 'crypto';

import type { Database } from '../database/interfaces/database';
import { Bag } from '../database/interfaces/bag';
import {
  Tiddler,
  NewTiddler,
  TiddlerUpdate,
} from '../database/interfaces/tiddler';
import { NewField } from '../database/interfaces/field';

export interface TiddlerWithFields {
  tiddler: Tiddler;
  fields: Record<string, string>;
}

@Injectable()
export class BagRepository {
  constructor(private readonly kysely: KyselyService<Database>) {}

  /**
   * Get the Kysely database instance
   */
  private get db() {
    return this.kysely.db;
  }

  /**
   * Find a bag by name
   */
  private async findBagByName(bagName: string): Promise<Bag | null> {
    const result = await this.db
      .selectFrom('bag')
      .selectAll()
      .where('bag_name', '=', bagName)
      .executeTakeFirst();
    return result ?? null;
  }

  /**
   * Get a bag by name or throw NotFoundException
   */
  private async getBagByName(bagName: string): Promise<Bag> {
    const bag = await this.findBagByName(bagName);
    if (!bag) {
      throw new NotFoundException(`Bag "${bagName}" not found`);
    }
    return bag;
  }

  /**
   * Find a tiddler by bag UID and title
   */
  private async findTiddlerByBagAndTitle(
    bagUid: number,
    title: string,
  ): Promise<Tiddler | null> {
    const result = await this.db
      .selectFrom('tiddler')
      .selectAll()
      .where('bag_uid', '=', bagUid)
      .where('title', '=', title)
      .where('is_deleted', '=', false)
      .executeTakeFirst();
    return result ?? null;
  }

  /**
   * Get a tiddler by bag UID and title or throw NotFoundException
   */
  private async getTiddlerByBagAndTitle(
    bagUid: number,
    title: string,
  ): Promise<Tiddler> {
    const tiddler = await this.findTiddlerByBagAndTitle(bagUid, title);
    if (!tiddler) {
      throw new NotFoundException(`Tiddler "${title}" not found in bag`);
    }
    return tiddler;
  }

  /**
   * Get tiddler with all its fields by bag name and title
   */
  public async getTiddlerWithFields(
    bagName: string,
    title: string,
  ): Promise<TiddlerWithFields | null> {
    const bag = await this.findBagByName(bagName);
    if (!bag) {
      return null;
    }

    const tiddler = await this.findTiddlerByBagAndTitle(bag.uid, title);
    if (!tiddler) {
      return null;
    }

    const fields = await this.getFieldsByTiddlerUid(tiddler.uid);

    return { tiddler, fields };
  }

  /**
   * Get all fields for a tiddler
   */
  private async getFieldsByTiddlerUid(
    tiddlerUid: number,
  ): Promise<Record<string, string>> {
    const fields = await this.db
      .selectFrom('field')
      .selectAll()
      .where('tiddler_uid', '=', tiddlerUid)
      .execute();

    const fieldMap: Record<string, string> = {};
    for (const field of fields) {
      fieldMap[field.field_name] = field.field_value;
    }
    return fieldMap;
  }

  /**
   * Check if a tiddler exists in a bag
   */
  public async tiddlerExists(bagName: string, title: string): Promise<boolean> {
    const bag = await this.findBagByName(bagName);
    if (!bag) {
      return false;
    }

    const tiddler = await this.findTiddlerByBagAndTitle(bag.uid, title);
    return tiddler !== null;
  }

  /**
   * Save a tiddler (create or update)
   * Returns the new revision_id
   */
  public async saveTiddler(
    bagName: string,
    title: string,
    fields: Record<string, unknown>,
  ): Promise<string> {
    const bag = await this.getBagByName(bagName);

    // Generate new revision ID
    const revisionId = randomUUID();

    // Check if tiddler already exists
    const existingTiddler = await this.findTiddlerByBagAndTitle(bag.uid, title);

    if (existingTiddler) {
      // Mark existing tiddler as deleted
      await this.db
        .updateTable('tiddler')
        .set({ is_deleted: true } as TiddlerUpdate)
        .where('uid', '=', existingTiddler.uid)
        .execute();
    }

    // Create new tiddler
    const newTiddler: NewTiddler = {
      revision_id: revisionId,
      bag_uid: bag.uid,
      title: title,
      is_deleted: false,
      attachment_hash: (fields['attachment_hash'] as string) || null,
    };

    await this.db.insertInto('tiddler').values(newTiddler).execute();

    // Get the newly created tiddler's UID
    const createdTiddler = await this.db
      .selectFrom('tiddler')
      .selectAll()
      .where('revision_id', '=', revisionId)
      .executeTakeFirst();

    if (!createdTiddler) {
      throw new Error('Failed to create tiddler');
    }

    // Insert fields
    const fieldEntries = Object.entries(fields).filter(
      ([key]) => key !== 'attachment_hash',
    );

    for (const [fieldName, fieldValue] of fieldEntries) {
      const newField: NewField = {
        tiddler_uid: createdTiddler.uid,
        field_name: fieldName,
        field_value: String(fieldValue),
      };

      await this.db.insertInto('field').values(newField).execute();
    }

    return revisionId;
  }

  /**
   * Delete a tiddler (soft delete)
   * Returns the new revision_id after deletion
   */
  public async deleteTiddler(bagName: string, title: string): Promise<string> {
    const bag = await this.getBagByName(bagName);
    const tiddler = await this.getTiddlerByBagAndTitle(bag.uid, title);

    // Generate new revision ID
    const revisionId = randomUUID();

    // Mark tiddler as deleted
    await this.db
      .updateTable('tiddler')
      .set({ is_deleted: true, revision_id: revisionId } as TiddlerUpdate)
      .where('uid', '=', tiddler.uid)
      .execute();

    return revisionId;
  }
}
