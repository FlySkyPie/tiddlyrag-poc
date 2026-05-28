import { Selectable, Insertable, Updateable } from 'kysely';

export interface SessionTable {
  /**
   * @todo implement it
   */
}

export type Session = Selectable<SessionTable>;

export type NewSession = Insertable<SessionTable>;

export type SessionUpdate = Updateable<SessionTable>;
