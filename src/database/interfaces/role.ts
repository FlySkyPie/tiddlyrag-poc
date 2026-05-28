import { Selectable, Insertable, Updateable } from 'kysely';

export interface RoleTable {
  /**
   * @todo implement it
   */
}

export type Role = Selectable<RoleTable>;

export type NewRole = Insertable<RoleTable>;

export type RoleUpdate = Updateable<RoleTable>;
