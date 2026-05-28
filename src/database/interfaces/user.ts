import {
  Selectable,
  Insertable,
  Updateable,
  Generated,
  ColumnType,
} from 'kysely';

export interface UserTable {
  uid: Generated<number>;

  /**
   * MWS's original design, this would treat as "business id".
   */
  user_id: string;

  username: string;
  email: string;
  password: string;
  created_at: ColumnType<Date, string | undefined, never>;
  last_login: ColumnType<Date, string | undefined, string>;
}

export type User = Selectable<UserTable>;

export type NewUser = Insertable<UserTable>;

export type UserUpdate = Updateable<UserTable>;
