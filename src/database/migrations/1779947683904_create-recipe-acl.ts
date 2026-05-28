import type { Kysely } from 'kysely';

// `any` is required here since migrations should be frozen in time. alternatively, keep a "snapshot" db interface.
export async function up(db: Kysely<any>): Promise<void> {
  await db.schema
    .createTable('recipe_acl')
    .addColumn('acl_id', 'integer', (col) => col.autoIncrement().primaryKey())
    .addColumn('role_uid', 'integer', (col) => col.notNull())
    .addColumn('recipe_uid', 'integer', (col) => col.notNull())
    .addColumn('permission', 'text', (col) => col.notNull())
    .execute();
}

// `any` is required here since migrations should be frozen in time. alternatively, keep a "snapshot" db interface.
export async function down(db: Kysely<any>): Promise<void> {
  await db.schema.dropTable('recipe_acl').execute();
}
