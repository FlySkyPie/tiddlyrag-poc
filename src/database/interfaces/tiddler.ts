import { Selectable, Insertable, Updateable, Generated } from 'kysely';

export interface TiddlerTable {
  uid: Generated<number>;

  /**
   * MWS's original design, this would treat as "business id".
   */
  revision_id: string;

  bag_uid: number;
  title: string;
  is_deleted: boolean;
  attachment_hash: string | null;

  /**
   * MWS's original design, remember "correct" this in API level.
   */
  // bag_id: string;
}

export type Tiddler = Selectable<TiddlerTable>;

export type NewTiddler = Insertable<TiddlerTable>;

export type TiddlerUpdate = Updateable<TiddlerTable>;
