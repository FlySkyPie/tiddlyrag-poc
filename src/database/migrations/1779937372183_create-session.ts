import type { Kysely } from 'kysely'

// `any` is required here since migrations should be frozen in time. alternatively, keep a "snapshot" db interface.
export async function up(db: Kysely<any>): Promise<void> {
	await db.schema
		.createTable('sessions')
		.addColumn('pk', 'integer', (col) => col.autoIncrement().notNull())
		.addColumn('session_id', 'text', (col) => col.notNull())
		.addColumn('created_at', 'datetime', (col) => col.notNull().defaultTo('$now'))
		.addColumn('last_accessed', 'datetime', (col) => col.notNull())
		.addColumn('session_key', 'text', (col) => col)
		.addColumn('user_id', 'text', (col) => col.notNull())
		.execute()

	await db.schema
		.createIndex('sessions_session_id_idx')
		.on('sessions')
		.column('session_id')
		.execute()

	await db.schema
		.createIndex('sessions_user_id_idx')
		.on('sessions')
		.column('user_id')
		.execute()
}

// `any` is required here since migrations should be frozen in time. alternatively, keep a "snapshot" db interface.
export async function down(db: Kysely<any>): Promise<void> {
	await db.schema.dropTable('sessions').execute()
}
