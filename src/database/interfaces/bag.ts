import { Selectable, Insertable, Updateable, Generated } from 'kysely';

export interface BagTable {
  uid: Generated<number>;

  /**
   * MWS's original design, this would treat as "business id".
   */
  bag_id: string;

  owner_uid: number | null;

  bag_name: string;
  description: string;

  /**
   * MWS's original design, remember "correct" this in API level.
   */
  // owner_id: string | null;
}

export type Bag = Selectable<BagTable>;

export type NewBag = Insertable<BagTable>;

export type BagUpdate = Updateable<BagTable>;
