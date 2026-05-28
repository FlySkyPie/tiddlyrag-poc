import type { Kysely } from 'kysely';

// `any` is required here since migrations should be frozen in time. alternatively, keep a "snapshot" db interface.
export async function up(db: Kysely<any>): Promise<void> {
  await db.schema
    .createTable('recipes')
    .addColumn('uid', 'integer', (col) => col.autoIncrement().primaryKey())
    .addColumn('recipe_id', 'text', (col) => col.notNull().unique())
    .addColumn('recipe_name', 'text', (col) => col.notNull().unique())
    .addColumn('description', 'text', (col) => col.notNull())
    .addColumn('owner_uid', 'integer', (col) => col)
    .addColumn('plugin_names', 'text', (col) => col.notNull())
    .addColumn('skip_required_plugins', 'boolean', (col) =>
      col.notNull().defaultTo(false),
    )
    .addColumn('skip_core', 'boolean', (col) => col.notNull().defaultTo(false))
    .addColumn('preload_store', 'boolean', (col) =>
      col.notNull().defaultTo(false),
    )
    .addColumn('custom_wiki', 'text', (col) => col)
    .execute();
}

// `any` is required here since migrations should be frozen in time. alternatively, keep a "snapshot" db interface.
export async function down(db: Kysely<any>): Promise<void> {
  await db.schema.dropTable('recipes').execute();
}
