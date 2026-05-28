import { Selectable, Insertable, Updateable } from 'kysely';

export type Permission = 'READ' | 'WRITE' | 'ADMIN';

export interface BagAclTable {
  acl_id: number;
  bag_id: string;
  role_id: string;
  permission: Permission;
}

export type BagAcl = Selectable<BagAclTable>;

export type NewBagAcl = Insertable<BagAclTable>;

export type BagAclUpdate = Updateable<BagAclTable>;
