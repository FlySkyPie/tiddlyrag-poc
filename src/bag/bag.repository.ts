import { randomUUID } from 'node:crypto';
import { Injectable, NotFoundException } from '@nestjs/common';
import { KyselyService } from '@anchan828/nest-kysely';

import type { Database } from '../database/interfaces/database';
import {
  Tiddler,
  NewTiddler,
  TiddlerUpdate,
} from '../database/interfaces/tiddler';
import { Field, NewField } from '../database/interfaces/field';
import { Bag, NewBag, BagUpdate } from '../database/interfaces/bag';

export interface TiddlerWithFields {
  tiddler: Tiddler;
  fields: Field[];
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

        return { tiddler, fields };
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

  /**
   * Create or update a bag
   * Returns the bag
   */
  public async createOrUpdateBag(
    bagName: string,
    description: string | undefined,
    ownerUid: number | null,
    createOnly: boolean,
  ): Promise<Bag> {
    return this.kysely.db.transaction().execute(async (trx) => {
      const existing = await trx
        .selectFrom('bag')
        .selectAll()
        .where('bag_name', '=', bagName)
        .executeTakeFirst();

      if (!existing) {
        const newBag: NewBag = {
          bag_id: randomUUID(),
          bag_name: bagName,
          description: description ?? '',
          owner_uid: ownerUid,
        };

        await trx.insertInto('bag').values(newBag).execute();

        const created = await trx
          .selectFrom('bag')
          .selectAll()
          .where('bag_name', '=', bagName)
          .executeTakeFirst();

        if (!created) {
          throw new Error('Failed to create bag');
        }

        return created;
      }

      if (createOnly) {
        throw new Error(`A bag with this name already exists`);
      }

      // Update existing bag
      const updateData: BagUpdate = {
        description: description ?? existing.description,
      };

      // Only update owner if provided
      if (ownerUid !== undefined) {
        updateData.owner_uid = ownerUid;
      }

      await trx
        .updateTable('bag')
        .set(updateData)
        .where('bag_name', '=', bagName)
        .execute();

      const updated = await trx
        .selectFrom('bag')
        .selectAll()
        .where('bag_name', '=', bagName)
        .executeTakeFirst();

      if (!updated) {
        throw new Error('Failed to update bag');
      }

      return updated;
    });
  }

  /**
   * Delete a bag
   * @param bagName - The name of the bag to delete
   * @throws Error if bag not found or bag has tiddlers
   */
  public async deleteBag(bagName: string): Promise<void> {
    return this.kysely.db.transaction().execute(async (trx) => {
      const bag = await trx
        .selectFrom('bag')
        .selectAll()
        .where('bag_name', '=', bagName)
        .executeTakeFirst();

      if (!bag) {
        throw new NotFoundException(`Bag "${bagName}" not found`);
      }

      // Check if bag has tiddlers
      const tiddlerCount = await trx
        .selectFrom('tiddler')
        .select(({ fn }) => [fn.countAll().as('count')])
        .where('bag_uid', '=', bag.uid)
        .where('is_deleted', '=', false)
        .executeTakeFirst();

      if (tiddlerCount && Number(tiddlerCount.count) > 0) {
        throw new Error('Bag has tiddlers added and can no longer be deleted.');
      }

      // Delete the bag
      await trx.deleteFrom('bag').where('bag_name', '=', bagName).execute();
    });
  }
}
