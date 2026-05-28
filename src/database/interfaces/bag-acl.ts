import { Selectable, Insertable, Updateable } from 'kysely';

export interface BagAclTable {
  /**
   * @todo implement it
   */
}

export type BagAcl = Selectable<BagAclTable>;

export type NewBagAcl = Insertable<BagAclTable>;

export type BagAclUpdate = Updateable<BagAclTable>;
