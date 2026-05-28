import type { Kysely } from 'kysely'

// `any` is required here since migrations should be frozen in time. alternatively, keep a "snapshot" db interface.
export async function up(db: Kysely<any>): Promise<void> {
	await db.schema
		.createTable('recipe_bags')
		.addColumn('recipe_uid', 'integer', (col) => col.notNull())
		.addColumn('bag_uid', 'integer', (col) => col.notNull())
		.addColumn('position', 'integer', (col) => col.notNull())
		.addColumn('with_acl', 'boolean', (col) => col.notNull().defaultTo(false))
		.addColumn('load_modules', 'boolean', (col) => col.notNull().defaultTo(false))
		.execute()

	await db.schema
		.createIndex('recipe_bags_recipe_uid_idx')
		.on('recipe_bags')
		.column('recipe_uid')
		.execute()

	await db.schema
		.createIndex('recipe_bags_recipe_uid_bag_uid_idx')
		.on('recipe_bags')
		.columns(['recipe_uid', 'bag_uid'])
		.unique()
		.execute()
}

// `any` is required here since migrations should be frozen in time. alternatively, keep a "snapshot" db interface.
export async function down(db: Kysely<any>): Promise<void> {
	await db.schema.dropTable('recipe_bags').execute()
}
