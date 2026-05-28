import { Selectable, Insertable, Updateable } from 'kysely';

export interface BagTable {
  /**
   * @todo implement it
   */
}

export type Bag = Selectable<BagTable>;

export type NewBag = Insertable<BagTable>;

export type BagUpdate = Updateable<BagTable>;
