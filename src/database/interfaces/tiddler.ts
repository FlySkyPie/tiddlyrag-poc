import { Selectable, Insertable, Updateable, Generated } from 'kysely';

export interface TiddlerTable {
  uid: Generated<number>;

  bag_uid: number;

  revision_id: string;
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
