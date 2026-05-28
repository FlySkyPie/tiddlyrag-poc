import type { Kysely } from 'kysely'

// `any` is required here since migrations should be frozen in time. alternatively, keep a "snapshot" db interface.
export async function up(db: Kysely<any>): Promise<void> {
	await db.schema
		.createTable('recipe_bags')
		.addColumn('recipe_id', 'text', (col) => col.notNull())
		.addColumn('bag_id', 'text', (col) => col.notNull())
		.addColumn('position', 'integer', (col) => col.notNull())
		.addColumn('with_acl', 'integer', (col) => col.notNull().defaultTo(0))
		.addColumn('load_modules', 'integer', (col) => col.notNull().defaultTo(0))
		.execute()

	await db.schema
		.createIndex('recipe_bags_recipe_id_idx')
		.on('recipe_bags')
		.column('recipe_id')
		.execute()

	await db.schema
		.createIndex('recipe_bags_bag_id_idx')
		.on('recipe_bags')
		.column('bag_id')
		.execute()

	await db.schema
		.createIndex('recipe_bags_recipe_id_bag_id_idx')
		.on('recipe_bags')
		.columns(['recipe_id', 'bag_id'])
		.unique()
		.execute()
}

// `any` is required here since migrations should be frozen in time. alternatively, keep a "snapshot" db interface.
export async function down(db: Kysely<any>): Promise<void> {
	await db.schema.dropTable('recipe_bags').execute()
}
