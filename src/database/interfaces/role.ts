import { Selectable, Insertable, Updateable } from 'kysely';

export interface RoleTable {
  role_id: string;
  role_name: string;
  description: string | null;
}

export type Role = Selectable<RoleTable>;

export type NewRole = Insertable<RoleTable>;

export type RoleUpdate = Updateable<RoleTable>;
