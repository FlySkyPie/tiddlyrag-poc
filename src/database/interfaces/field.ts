import { Selectable, Insertable, Updateable } from 'kysely';

export interface FieldTable {
  revision_id: string;
  field_name: string;
  field_value: string;
}

export type Field = Selectable<FieldTable>;

export type NewField = Insertable<FieldTable>;

export type FieldUpdate = Updateable<FieldTable>;
