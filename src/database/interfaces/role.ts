import { Selectable, Insertable, Updateable, Generated } from 'kysely';

export interface RoleTable {
  uid: Generated<number>;

  /**
   * MWS's original design, this would treat as "business id".
   */
  role_id: string;

  role_name: string;
  description: string | null;
}

export type Role = Selectable<RoleTable>;

export type NewRole = Insertable<RoleTable>;

export type RoleUpdate = Updateable<RoleTable>;
