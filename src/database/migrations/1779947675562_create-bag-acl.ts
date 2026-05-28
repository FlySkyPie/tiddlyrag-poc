import type { Kysely } from 'kysely'

// `any` is required here since migrations should be frozen in time. alternatively, keep a "snapshot" db interface.
export async function up(db: Kysely<any>): Promise<void> {
	await db.schema
		.createTable('bag_acl')
		.addColumn('acl_id', 'integer', (col) => col.autoIncrement().primaryKey())
		.addColumn('bag_uid', 'integer', (col) => col.notNull())
		.addColumn('role_uid', 'integer', (col) => col.notNull())
		.addColumn('permission', 'text', (col) => col.notNull())
		.execute()

	await db.schema
		.createIndex('bag_acl_bag_uid_idx')
		.on('bag_acl')
		.column('bag_uid')
		.execute()

	await db.schema
		.createIndex('bag_acl_role_uid_idx')
		.on('bag_acl')
		.column('role_uid')
		.execute()
}

// `any` is required here since migrations should be frozen in time. alternatively, keep a "snapshot" db interface.
export async function down(db: Kysely<any>): Promise<void> {
	await db.schema.dropTable('bag_acl').execute()
}
