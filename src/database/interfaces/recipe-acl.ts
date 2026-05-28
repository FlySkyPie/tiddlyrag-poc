import { Selectable, Insertable, Updateable } from 'kysely';

export interface RecipeAclTable {
  /**
   * @todo implement it
   */
}

export type RecipeAcl = Selectable<RecipeAclTable>;

export type NewRecipeAcl = Insertable<RecipeAclTable>;

export type RecipeAclUpdate = Updateable<RecipeAclTable>;
