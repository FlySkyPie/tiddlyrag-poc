import {
  Selectable,
  Insertable,
  Updateable,
  Generated,
  ColumnType,
} from 'kysely';

export interface SessionTable {
  uid: Generated<number>;

  /**
   * MWS's original design, this would treat as "business id".
   */
  session_id: string;

  created_at: ColumnType<Date, string, never>;
  last_accessed: ColumnType<Date, string, string>;
  session_key: string | null;
  user_uid: number;

  /**
   * MWS's original design, remember "correct" this in API level.
   */
  // user_id: string;
}

export type Session = Selectable<SessionTable>;

export type NewSession = Insertable<SessionTable>;

export type SessionUpdate = Updateable<SessionTable>;
