import { Selectable, Insertable, Updateable } from 'kysely';

export interface RecipeTable {
  /**
   * @todo implement it
   */
}

export type Recipe = Selectable<RecipeTable>;

export type NewRecipe = Insertable<RecipeTable>;

export type RecipeUpdate = Updateable<RecipeTable>;
