import { Selectable, Insertable, Updateable, Generated } from 'kysely';

export interface BagTable {
  pk: Generated<number>;
  bag_id: string;
  bag_name: string;
  description: string;
  owner_id: string | null;
}

export type Bag = Selectable<BagTable>;

export type NewBag = Insertable<BagTable>;

export type BagUpdate = Updateable<BagTable>;
