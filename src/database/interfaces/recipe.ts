import { Selectable, Insertable, Updateable, Generated } from 'kysely';

export interface RecipeTable {
  uid: Generated<number>;

  /**
   * MWS's original design, this would treat as "business id".
   */
  recipe_id: string;

  recipe_name: string;
  description: string;
  owner_uid: number | null;
  plugin_names: string;
  skip_required_plugins: boolean;
  skip_core: boolean;
  preload_store: boolean;
  custom_wiki: string | null;

  /**
   * MWS's original design, remember "correct" this in API level.
   */
  // owner_id: string | null;
}

export type Recipe = Selectable<RecipeTable>;

export type NewRecipe = Insertable<RecipeTable>;

export type RecipeUpdate = Updateable<RecipeTable>;
