import type { Kysely } from 'kysely'

// `any` is required here since migrations should be frozen in time. alternatively, keep a "snapshot" db interface.
export async function up(db: Kysely<any>): Promise<void> {
	await db.schema
		.createTable('tiddlers')
		.addColumn('uid', 'integer', (col) => col.autoIncrement().primaryKey())
		.addColumn('revision_id', 'text', (col) => col.notNull())
		.addColumn('bag_uid', 'integer', (col) => col.notNull())
		.addColumn('title', 'text', (col) => col.notNull())
		.addColumn('is_deleted', 'boolean', (col) => col.notNull().defaultTo(false))
		.addColumn('attachment_hash', 'text', (col) => col)
		.execute()

	await db.schema
		.createIndex('tiddlers_revision_id_idx')
		.on('tiddlers')
		.column('revision_id')
		.execute()

	await db.schema
		.createIndex('tiddlers_bag_uid_idx')
		.on('tiddlers')
		.column('bag_uid')
		.execute()

	await db.schema
		.createIndex('tiddlers_bag_uid_title_idx')
		.on('tiddlers')
		.columns(['bag_uid', 'title'])
		.unique()
		.execute()
}

// `any` is required here since migrations should be frozen in time. alternatively, keep a "snapshot" db interface.
export async function down(db: Kysely<any>): Promise<void> {
	await db.schema.dropTable('tiddlers').execute()
}
