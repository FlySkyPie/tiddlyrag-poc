import { Selectable, Insertable, Updateable, Generated } from 'kysely';

export interface RecipeTable {
  pk: Generated<number>;
  recipe_id: string;
  recipe_name: string;
  description: string;
  owner_id: string | null;
  plugin_names: string;
  skip_required_plugins: boolean;
  skip_core: boolean;
  preload_store: boolean;
  custom_wiki: string | null;
}

export type Recipe = Selectable<RecipeTable>;

export type NewRecipe = Insertable<RecipeTable>;

export type RecipeUpdate = Updateable<RecipeTable>;
