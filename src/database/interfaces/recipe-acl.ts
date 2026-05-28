import { Selectable, Insertable, Updateable } from 'kysely';

export type Permission = 'READ' | 'WRITE' | 'ADMIN';

export interface RecipeAclTable {
  acl_id: number;

  role_uid: number;
  recipe_uid: number;
  permission: Permission;

  /**
   * MWS's original design, remember "correct" this in API level.
   */
  // recipe_id: string;
  // role_id: string;
}

export type RecipeAcl = Selectable<RecipeAclTable>;

export type NewRecipeAcl = Insertable<RecipeAclTable>;

export type RecipeAclUpdate = Updateable<RecipeAclTable>;
