import type { Kysely } from 'kysely';

// `any` is required here since migrations should be frozen in time. alternatively, keep a "snapshot" db interface.
export async function up(db: Kysely<any>): Promise<void> {
  await db.schema
    .createTable('fields')
    .addColumn('tiddler_uid', 'integer', (col) => col.notNull())
    .addColumn('field_name', 'text', (col) => col.notNull())
    .addColumn('field_value', 'text', (col) => col.notNull())
    .execute();

  await db.schema
    .createIndex('fields_tiddler_uid_field_name_idx')
    .on('fields')
    .columns(['tiddler_uid', 'field_name'])
    .unique()
    .execute();
}

// `any` is required here since migrations should be frozen in time. alternatively, keep a "snapshot" db interface.
export async function down(db: Kysely<any>): Promise<void> {
  await db.schema.dropTable('fields').execute();
}
