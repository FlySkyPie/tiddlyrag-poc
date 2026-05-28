import { Selectable, Insertable, Updateable } from 'kysely';

export interface RecipeBagTable {
  /**
   * @todo implement it
   */
}

export type RecipeBag = Selectable<RecipeBagTable>;

export type NewRecipeBag = Insertable<RecipeBagTable>;

export type RecipeBagUpdate = Updateable<RecipeBagTable>;
