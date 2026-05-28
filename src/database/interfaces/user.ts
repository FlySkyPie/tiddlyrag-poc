import { Selectable, Insertable, Updateable } from 'kysely';

export interface UserTable {
  user_id: string;
  username: string;
  email: string;
  password: string;
  created_at: Date;
  last_login: Date | null;
}

export type User = Selectable<UserTable>;

export type NewUser = Insertable<UserTable>;

export type UserUpdate = Updateable<UserTable>;
