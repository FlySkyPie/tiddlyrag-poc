import { SettingTable } from './setting';
import { UserTable } from './user';
import { RoleTable } from './role';
import { SessionTable } from './session';
import { RecipeTable } from './recipe';
import { RecipeAclTable } from './recipe-acl';
import { RecipeBagTable } from './recipe-bags';
import { BagTable } from './bag';
import { BagAclTable } from './bag-acl';
import { TiddlerTable } from './tiddler';
import { FieldTable } from './field';

export interface Database {
  settings: SettingTable;
  users: UserTable;
  roles: RoleTable;
  sessions: SessionTable;
  recipes: RecipeTable;
  recipe_acl: RecipeAclTable;
  recipe_bags: RecipeBagTable;
  bags: BagTable;
  bag_acl: BagAclTable;
  tiddlers: TiddlerTable;
  fields: FieldTable;
}
