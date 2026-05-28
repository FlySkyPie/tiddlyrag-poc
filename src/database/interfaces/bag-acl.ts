import { Selectable, Insertable, Updateable } from 'kysely';

export type Permission = 'READ' | 'WRITE' | 'ADMIN';

export interface BagAclTable {
  uid: number;

  bag_uid: number;
  role_uid: number;

  permission: Permission;

  /**
   * MWS's original design, remember "correct" this in API level.
   */
  // bag_id: string;
  // role_id: string;
  // acl_id: number;
}

export type BagAcl = Selectable<BagAclTable>;

export type NewBagAcl = Insertable<BagAclTable>;

export type BagAclUpdate = Updateable<BagAclTable>;
