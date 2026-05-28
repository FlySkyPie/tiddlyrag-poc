import { Selectable, Insertable, Updateable } from 'kysely';

export interface FieldTable {
  /**
   * @todo implement it
   */
}

export type Field = Selectable<FieldTable>;

export type NewField = Insertable<FieldTable>;

export type FieldUpdate = Updateable<FieldTable>;
