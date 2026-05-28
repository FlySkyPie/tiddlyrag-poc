import { Selectable, Insertable, Updateable } from 'kysely';

export interface RecipeBagTable {
  recipe_uid: number;
  bag_uid: number;

  position: number;
  with_acl: boolean;
  load_modules: boolean;

  /**
   * MWS's original design, remember "correct" this in API level.
   */
  // recipe_id: string;
  // bag_id: string;
}

export type RecipeBag = Selectable<RecipeBagTable>;

export type NewRecipeBag = Insertable<RecipeBagTable>;

export type RecipeBagUpdate = Updateable<RecipeBagTable>;
