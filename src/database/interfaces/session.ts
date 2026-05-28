import { Selectable, Insertable, Updateable } from 'kysely';

export interface SessionTable {
  session_id: string;
  created_at: Date;
  last_accessed: Date;
  session_key: string | null;
  user_id: string;
}

export type Session = Selectable<SessionTable>;

export type NewSession = Insertable<SessionTable>;

export type SessionUpdate = Updateable<SessionTable>;
