import type { Kysely } from 'kysely'

// `any` is required here since migrations should be frozen in time. alternatively, keep a "snapshot" db interface.
export async function up(db: Kysely<any>): Promise<void> {
	await db.schema
		.createTable('roles')
		.addColumn('uid', 'integer', (col) => col.autoIncrement().primaryKey())
		.addColumn('role_id', 'text', (col) => col.notNull())
		.addColumn('role_name', 'text', (col) => col.notNull())
		.addColumn('description', 'text', (col) => col)
		.execute()

	await db.schema
		.createIndex('roles_role_id_idx')
		.on('roles')
		.column('role_id')
		.execute()

	await db.schema
		.createIndex('roles_role_name_idx')
		.on('roles')
		.column('role_name')
		.unique()
		.execute()
}

// `any` is required here since migrations should be frozen in time. alternatively, keep a "snapshot" db interface.
export async function down(db: Kysely<any>): Promise<void> {
	await db.schema.dropTable('roles').execute()
}
