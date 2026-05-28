import { Selectable, Insertable, Updateable } from 'kysely';

export interface FieldTable {
  tiddler_uid: number;
  
  field_name: string;
  field_value: string;

  /**
   * MWS's original design, remember "correct" this in API level.
   */
  // revision_id: string;
}

export type Field = Selectable<FieldTable>;

export type NewField = Insertable<FieldTable>;

export type FieldUpdate = Updateable<FieldTable>;
