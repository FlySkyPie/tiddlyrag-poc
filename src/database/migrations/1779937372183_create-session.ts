import { sql, type Kysely } from 'kysely'

// `any` is required here since migrations should be frozen in time. alternatively, keep a "snapshot" db interface.
export async function up(db: Kysely<any>): Promise<void> {
	await db.schema
		.createTable('sessions')
		.addColumn('uid', 'integer', (col) => col.autoIncrement().primaryKey())
		.addColumn('session_id', 'text', (col) => col.notNull().unique())
		.addColumn('created_at', 'timestamp', (col) => col.notNull().defaultTo(sql`now()`))
		.addColumn('last_accessed', 'timestamp', (col) => col.notNull())
		.addColumn('session_key', 'text', (col) => col)
		.addColumn('user_uid', 'integer', (col) => col.notNull())
		.execute()

	await db.schema
		.createIndex('sessions_user_uid_idx')
		.on('sessions')
		.column('user_uid')
		.execute()
}

// `any` is required here since migrations should be frozen in time. alternatively, keep a "snapshot" db interface.
export async function down(db: Kysely<any>): Promise<void> {
	await db.schema.dropTable('sessions').execute()
}
