import type { Kysely } from 'kysely'

// `any` is required here since migrations should be frozen in time. alternatively, keep a "snapshot" db interface.
export async function up(db: Kysely<any>): Promise<void> {
	await db.schema
		.createTable('users')
		.addColumn('uid', 'integer', (col) => col.autoIncrement().primaryKey())
		.addColumn('user_id', 'text', (col) => col.notNull().unique())
		.addColumn('username', 'text', (col) => col.notNull().unique())
		.addColumn('email', 'text', (col) => col.notNull().unique())
		.addColumn('password', 'text', (col) => col.notNull())
		.addColumn('created_at', 'datetime', (col) => col.notNull().defaultTo('$now'))
		.addColumn('last_login', 'datetime', (col) => col)
		.execute()
}

// `any` is required here since migrations should be frozen in time. alternatively, keep a "snapshot" db interface.
export async function down(db: Kysely<any>): Promise<void> {
	await db.schema.dropTable('users').execute()
}
