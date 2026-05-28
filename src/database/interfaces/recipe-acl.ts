import { Selectable, Insertable, Updateable } from 'kysely';

export type Permission = 'READ' | 'WRITE' | 'ADMIN';

export interface RecipeAclTable {
  acl_id: number;
  role_id: string;
  permission: Permission;
  recipe_id: string;
}

export type RecipeAcl = Selectable<RecipeAclTable>;

export type NewRecipeAcl = Insertable<RecipeAclTable>;

export type RecipeAclUpdate = Updateable<RecipeAclTable>;
