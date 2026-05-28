import { Selectable, Insertable, Updateable } from 'kysely';

export interface UserTable {
  /**
   * @todo implement it
   */
}

export type User = Selectable<UserTable>;

export type NewUser = Insertable<UserTable>;

export type UserUpdate = Updateable<UserTable>;
