import { Selectable, Insertable, Updateable } from 'kysely';

export interface SettingTable {
  /**
   * @todo implement it
   */
}

export type Setting = Selectable<SettingTable>;

export type NewSetting = Insertable<SettingTable>;

export type SettingUpdate = Updateable<SettingTable>;
