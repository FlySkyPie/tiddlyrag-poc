import { Selectable, Insertable, Updateable } from 'kysely';

export type Permission = 'READ' | 'WRITE' | 'ADMIN';

export interface RecipeAclTable {
  uid: number;

  role_uid: number;
  recipe_uid: number;
  permission: Permission;

  /**
   * MWS's original design, remember "correct" this in API level.
   */
  // recipe_id: string;
  // role_id: string;
  // acl_id: number;
}

export type RecipeAcl = Selectable<RecipeAclTable>;

export type NewRecipeAcl = Insertable<RecipeAclTable>;

export type RecipeAclUpdate = Updateable<RecipeAclTable>;
