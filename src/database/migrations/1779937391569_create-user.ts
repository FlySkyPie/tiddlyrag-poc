import type { Kysely } from 'kysely'

// `any` is required here since migrations should be frozen in time. alternatively, keep a "snapshot" db interface.
export async function up(db: Kysely<any>): Promise<void> {
	await db.schema
		.createTable('users')
		.addColumn('uid', 'integer', (col) => col.autoIncrement().primaryKey())
		.addColumn('user_id', 'text', (col) => col.notNull())
		.addColumn('username', 'text', (col) => col.notNull())
		.addColumn('email', 'text', (col) => col.notNull())
		.addColumn('password', 'text', (col) => col.notNull())
		.addColumn('created_at', 'datetime', (col) => col.notNull().defaultTo('$now'))
		.addColumn('last_login', 'datetime', (col) => col)
		.execute()

	await db.schema
		.createIndex('users_user_id_idx')
		.on('users')
		.column('user_id')
		.execute()

	await db.schema
		.createIndex('users_username_idx')
		.on('users')
		.column('username')
		.unique()
		.execute()

	await db.schema
		.createIndex('users_email_idx')
		.on('users')
		.column('email')
		.unique()
		.execute()
}

// `any` is required here since migrations should be frozen in time. alternatively, keep a "snapshot" db interface.
export async function down(db: Kysely<any>): Promise<void> {
	await db.schema.dropTable('users').execute()
}
