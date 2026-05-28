import type { Kysely } from 'kysely'

// `any` is required here since migrations should be frozen in time. alternatively, keep a "snapshot" db interface.
export async function up(db: Kysely<any>): Promise<void> {
	await db.schema
		.createTable('bags')
		.addColumn('uid', 'integer', (col) => col.autoIncrement().primaryKey())
		.addColumn('bag_id', 'text', (col) => col.notNull())
		.addColumn('bag_name', 'text', (col) => col.notNull())
		.addColumn('description', 'text', (col) => col.notNull())
		.addColumn('owner_uid', 'integer', (col) => col)
		.execute()

	await db.schema
		.createIndex('bags_bag_id_idx')
		.on('bags')
		.column('bag_id')
		.execute()

	await db.schema
		.createIndex('bags_bag_name_idx')
		.on('bags')
		.column('bag_name')
		.unique()
		.execute()
}

// `any` is required here since migrations should be frozen in time. alternatively, keep a "snapshot" db interface.
export async function down(db: Kysely<any>): Promise<void> {
	await db.schema.dropTable('bags').execute()
}
