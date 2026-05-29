import { randomUUID } from 'node:crypto';
import { Injectable, NotFoundException } from '@nestjs/common';
import { KyselyService } from '@anchan828/nest-kysely';

import type { Database } from '../database/interfaces/database';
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
   * Get tiddler with all its fields by bag name and title
   */
  public async getTiddlerWithFields(
    bagName: string,
    title: string,
  ): Promise<TiddlerWithFields | null> {
    return this.kysely.db
      .transaction()
      .execute<TiddlerWithFields | null>(async (trx) => {
        const bag = await trx
          .selectFrom('bag')
          .selectAll()
          .where('bag_name', '=', bagName)
          .executeTakeFirst();
        if (!bag) {
          return null;
        }

        const tiddler = await trx
          .selectFrom('tiddler')
          .selectAll()
          .where('bag_uid', '=', bag.uid)
          .where('title', '=', title)
          .where('is_deleted', '=', false)
          .executeTakeFirst();
        if (!tiddler) {
          return null;
        }

        const fields = await trx
          .selectFrom('field')
          .selectAll()
          .where('tiddler_uid', '=', tiddler.uid)
          .execute();

        const fieldMap: Record<string, string> = {};
        for (const field of fields) {
          fieldMap[field.field_name] = field.field_value;
        }
        return { tiddler, fields: fieldMap };
      });
  }

  /**
   * Check if a tiddler exists in a bag
   */
  public async isTiddlerExists(
    bagName: string,
    title: string,
  ): Promise<boolean> {
    return this.kysely.db.transaction().execute(async (trx) => {
      const bag = await trx
        .selectFrom('bag')
        .selectAll()
        .where('bag_name', '=', bagName)
        .executeTakeFirst();
      if (!bag) {
        return false;
      }
      const tiddler = await trx
        .selectFrom('tiddler')
        .selectAll()
        .where('bag_uid', '=', bag.uid)
        .where('title', '=', title)
        .where('is_deleted', '=', false)
        .executeTakeFirst();

      return tiddler !== null;
    });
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
    return this.kysely.db.transaction().execute(async (trx) => {
      const bag = await trx
        .selectFrom('bag')
        .selectAll()
        .where('bag_name', '=', bagName)
        .executeTakeFirst();
      if (!bag) {
        throw new NotFoundException(`Bag "${bagName}" not found`);
      }

      // Generate new revision ID
      const revisionId = randomUUID();

      const existingTiddler = await trx
        .selectFrom('tiddler')
        .selectAll()
        .where('bag_uid', '=', bag.uid)
        .where('title', '=', title)
        .where('is_deleted', '=', false)
        .executeTakeFirst();

      if (existingTiddler) {
        // Mark existing tiddler as deleted
        await trx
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

      await trx.insertInto('tiddler').values(newTiddler).execute();

      // Get the newly created tiddler's UID
      const createdTiddler = await trx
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

        await trx.insertInto('field').values(newField).execute();
      }

      return revisionId;
    });
  }

  /**
   * Delete a tiddler (soft delete)
   * Returns the new revision_id after deletion
   */
  public async deleteTiddler(bagName: string, title: string): Promise<string> {
    return this.kysely.db.transaction().execute(async (trx) => {
      const bag = await trx
        .selectFrom('bag')
        .selectAll()
        .where('bag_name', '=', bagName)
        .executeTakeFirst();
      if (!bag) {
        throw new NotFoundException(`Bag "${bagName}" not found`);
      }

      const tiddler = await trx
        .selectFrom('tiddler')
        .selectAll()
        .where('bag_uid', '=', bag.uid)
        .where('title', '=', title)
        .where('is_deleted', '=', false)
        .executeTakeFirst();
      if (!tiddler) {
        throw new NotFoundException(`Tiddler "${title}" not found in bag`);
      }

      // Generate new revision ID
      const revisionId = randomUUID();

      // Mark tiddler as deleted
      await trx
        .updateTable('tiddler')
        .set({ is_deleted: true, revision_id: revisionId } as TiddlerUpdate)
        .where('uid', '=', tiddler.uid)
        .execute();

      return revisionId;
    });
  }
}
