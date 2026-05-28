import type { Kysely } from 'kysely'

// `any` is required here since migrations should be frozen in time. alternatively, keep a "snapshot" db interface.
export async function up(db: Kysely<any>): Promise<void> {
	await db.schema
		.createTable('tiddlers')
		.addColumn('pk', 'integer', (col) => col.autoIncrement().notNull())
		.addColumn('revision_id', 'text', (col) => col.notNull())
		.addColumn('bag_id', 'text', (col) => col.notNull())
		.addColumn('title', 'text', (col) => col.notNull())
		.addColumn('is_deleted', 'integer', (col) => col.notNull().defaultTo(0))
		.addColumn('attachment_hash', 'text', (col) => col)
		.execute()

	await db.schema
		.createIndex('tiddlers_revision_id_idx')
		.on('tiddlers')
		.column('revision_id')
		.execute()

	await db.schema
		.createIndex('tiddlers_bag_id_idx')
		.on('tiddlers')
		.column('bag_id')
		.execute()

	await db.schema
		.createIndex('tiddlers_bag_id_title_idx')
		.on('tiddlers')
		.columns(['bag_id', 'title'])
		.unique()
		.execute()
}

// `any` is required here since migrations should be frozen in time. alternatively, keep a "snapshot" db interface.
export async function down(db: Kysely<any>): Promise<void> {
	await db.schema.dropTable('tiddlers').execute()
}
