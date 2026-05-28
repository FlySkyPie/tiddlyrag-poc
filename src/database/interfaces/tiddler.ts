import { Selectable, Insertable, Updateable, Generated } from 'kysely';

export interface TiddlerTable {
  pk: Generated<number>;
  revision_id: string;
  bag_id: string;
  title: string;
  is_deleted: boolean;
  attachment_hash: string | null;
}

export type Tiddler = Selectable<TiddlerTable>;

export type NewTiddler = Insertable<TiddlerTable>;

export type TiddlerUpdate = Updateable<TiddlerTable>;
