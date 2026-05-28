import { Selectable, Insertable, Updateable } from 'kysely';

export interface BagTable {
  bag_id: string;
  bag_name: string;
  description: string;
  owner_id: string | null;
}

export type Bag = Selectable<BagTable>;

export type NewBag = Insertable<BagTable>;

export type BagUpdate = Updateable<BagTable>;
