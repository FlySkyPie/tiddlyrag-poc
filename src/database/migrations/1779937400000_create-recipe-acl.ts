import type { Kysely } from 'kysely'

// `any` is required here since migrations should be frozen in time. alternatively, keep a "snapshot" db interface.
export async function up(db: Kysely<any>): Promise<void> {
	await db.schema
		.createTable('recipe_acl')
		.addColumn('acl_id', 'integer', (col) => col.autoIncrement().notNull())
		.addColumn('role_id', 'text', (col) => col.notNull())
		.addColumn('permission', 'text', (col) => col.notNull())
		.addColumn('recipe_id', 'text', (col) => col.notNull())
		.execute()

	await db.schema
		.createIndex('recipe_acl_acl_id_idx')
		.on('recipe_acl')
		.column('acl_id')
		.execute()

	await db.schema
		.createIndex('recipe_acl_recipe_id_idx')
		.on('recipe_acl')
		.column('recipe_id')
		.execute()
}

// `any` is required here since migrations should be frozen in time. alternatively, keep a "snapshot" db interface.
export async function down(db: Kysely<any>): Promise<void> {
	await db.schema.dropTable('recipe_acl').execute()
}
