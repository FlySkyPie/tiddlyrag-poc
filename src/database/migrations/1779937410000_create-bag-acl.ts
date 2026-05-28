import type { Kysely } from 'kysely'

// `any` is required here since migrations should be frozen in time. alternatively, keep a "snapshot" db interface.
export async function up(db: Kysely<any>): Promise<void> {
	await db.schema
		.createTable('bag_acl')
		.addColumn('acl_id', 'integer', (col) => col.autoIncrement().notNull())
		.addColumn('bag_id', 'text', (col) => col.notNull())
		.addColumn('role_id', 'text', (col) => col.notNull())
		.addColumn('permission', 'text', (col) => col.notNull())
		.execute()

	await db.schema
		.createIndex('bag_acl_acl_id_idx')
		.on('bag_acl')
		.column('acl_id')
		.execute()

	await db.schema
		.createIndex('bag_acl_bag_id_idx')
		.on('bag_acl')
		.column('bag_id')
		.execute()
}

// `any` is required here since migrations should be frozen in time. alternatively, keep a "snapshot" db interface.
export async function down(db: Kysely<any>): Promise<void> {
	await db.schema.dropTable('bag_acl').execute()
}
