import { Selectable, Insertable, Updateable } from 'kysely';

export interface RecipeBagTable {
  recipe_id: string;
  bag_id: string;
  position: number;
  with_acl: boolean;
  load_modules: boolean;
}

export type RecipeBag = Selectable<RecipeBagTable>;

export type NewRecipeBag = Insertable<RecipeBagTable>;

export type RecipeBagUpdate = Updateable<RecipeBagTable>;
