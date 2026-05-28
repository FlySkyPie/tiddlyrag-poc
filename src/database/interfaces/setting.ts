import { Selectable, Insertable, Updateable } from 'kysely';

export interface SettingTable {
  key: string;
  value: string;
}

export type Setting = Selectable<SettingTable>;

export type NewSetting = Insertable<SettingTable>;

export type SettingUpdate = Updateable<SettingTable>;
