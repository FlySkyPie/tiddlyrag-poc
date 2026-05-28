import type { Kysely } from 'kysely';

// `any` is required here since migrations should be frozen in time. alternatively, keep a "snapshot" db interface.
export async function up(db: Kysely<any>): Promise<void> {
  // Add foreign key for bag_acl -> bags (bag_uid)
  await db.schema
    .alterTable('bag_acl')
    .addForeignKeyConstraint(
      'bag_acl_bags_fk',
      ['bag_uid'],
      'bags',
      ['uid'],
      (cb) => cb.onDelete('cascade').onUpdate('cascade'),
    )
    .execute();

  // Add foreign key for bag_acl -> roles (role_uid)
  await db.schema
    .alterTable('bag_acl')
    .addForeignKeyConstraint(
      'bag_acl_roles_fk',
      ['role_uid'],
      'roles',
      ['uid'],
      (cb) => cb.onDelete('cascade').onUpdate('cascade'),
    )
    .execute();

  // Add foreign key for recipe_acl -> recipes (recipe_uid)
  await db.schema
    .alterTable('recipe_acl')
    .addForeignKeyConstraint(
      'recipe_acl_recipes_fk',
      ['recipe_uid'],
      'recipes',
      ['uid'],
      (cb) => cb.onDelete('cascade').onUpdate('cascade'),
    )
    .execute();

  // Add foreign key for recipe_acl -> roles (role_uid)
  await db.schema
    .alterTable('recipe_acl')
    .addForeignKeyConstraint(
      'recipe_acl_roles_fk',
      ['role_uid'],
      'roles',
      ['uid'],
      (cb) => cb.onDelete('cascade').onUpdate('cascade'),
    )
    .execute();

  // Add foreign key for recipe_bags -> recipes (recipe_uid)
  await db.schema
    .alterTable('recipe_bags')
    .addForeignKeyConstraint(
      'recipe_bags_recipes_fk',
      ['recipe_uid'],
      'recipes',
      ['uid'],
      (cb) => cb.onDelete('cascade').onUpdate('cascade'),
    )
    .execute();

  // Add foreign key for recipe_bags -> bags (bag_uid)
  await db.schema
    .alterTable('recipe_bags')
    .addForeignKeyConstraint(
      'recipe_bags_bags_fk',
      ['bag_uid'],
      'bags',
      ['uid'],
      (cb) => cb.onDelete('cascade').onUpdate('cascade'),
    )
    .execute();

  // Add foreign key for tiddlers -> bags (bag_uid)
  await db.schema
    .alterTable('tiddlers')
    .addForeignKeyConstraint(
      'tiddlers_bags_fk',
      ['bag_uid'],
      'bags',
      ['uid'],
      (cb) => cb.onDelete('cascade').onUpdate('cascade'),
    )
    .execute();

  // Add foreign key for fields -> tiddlers (tiddler_uid)
  await db.schema
    .alterTable('fields')
    .addForeignKeyConstraint(
      'fields_tiddlers_fk',
      ['tiddler_uid'],
      'tiddlers',
      ['uid'],
      (cb) => cb.onDelete('cascade').onUpdate('cascade'),
    )
    .execute();

  // Add foreign key for sessions -> users (user_uid)
  await db.schema
    .alterTable('sessions')
    .addForeignKeyConstraint(
      'sessions_users_fk',
      ['user_uid'],
      'users',
      ['uid'],
      (cb) => cb.onDelete('no action').onUpdate('no action'),
    )
    .execute();

  // Add indexes on foreign key columns for better query performance

  // Index on bag_acl.bag_uid
  await db.schema
    .createIndex('bag_acl_bag_uid_idx')
    .on('bag_acl')
    .column('bag_uid')
    .execute();

  // Index on bag_acl.role_uid
  await db.schema
    .createIndex('bag_acl_role_uid_idx')
    .on('bag_acl')
    .column('role_uid')
    .execute();

  // Index on recipe_acl.recipe_uid
  await db.schema
    .createIndex('recipe_acl_recipe_uid_idx')
    .on('recipe_acl')
    .column('recipe_uid')
    .execute();

  // Index on recipe_acl.role_uid
  await db.schema
    .createIndex('recipe_acl_role_uid_idx')
    .on('recipe_acl')
    .column('role_uid')
    .execute();

  // Index on recipe_bags.recipe_uid
  await db.schema
    .createIndex('recipe_bags_recipe_uid_idx')
    .on('recipe_bags')
    .column('recipe_uid')
    .execute();

  // Index on recipe_bags.bag_uid
  await db.schema
    .createIndex('recipe_bags_bag_uid_idx')
    .on('recipe_bags')
    .column('bag_uid')
    .execute();

  // Index on tiddlers.bag_uid
  await db.schema
    .createIndex('tiddlers_bag_uid_idx')
    .on('tiddlers')
    .column('bag_uid')
    .execute();

  // Index on fields.tiddler_uid
  await db.schema
    .createIndex('fields_tiddler_uid_idx')
    .on('fields')
    .column('tiddler_uid')
    .execute();

  // Index on sessions.user_uid
  await db.schema
    .createIndex('sessions_user_uid_idx')
    .on('sessions')
    .column('user_uid')
    .execute();
}

// `any` is required here since migrations should be frozen in time. alternatively, keep a "snapshot" db interface.
export async function down(db: Kysely<any>): Promise<void> {
  // Drop indexes

  await db.schema.dropIndex('sessions_user_uid_idx').execute();
  await db.schema.dropIndex('fields_tiddler_uid_idx').execute();
  await db.schema.dropIndex('tiddlers_bag_uid_idx').execute();
  await db.schema.dropIndex('recipe_bags_bag_uid_idx').execute();
  await db.schema.dropIndex('recipe_bags_recipe_uid_idx').execute();
  await db.schema.dropIndex('recipe_acl_role_uid_idx').execute();
  await db.schema.dropIndex('recipe_acl_recipe_uid_idx').execute();
  await db.schema.dropIndex('bag_acl_role_uid_idx').execute();
  await db.schema.dropIndex('bag_acl_bag_uid_idx').execute();

  // Note: SQLite does not support DROP FOREIGN KEY directly in ALTER TABLE.
  // To fully remove foreign keys, you would need to recreate the tables without them.
  // For rollback purposes, dropping the indexes is sufficient as they were added in this migration.
}
