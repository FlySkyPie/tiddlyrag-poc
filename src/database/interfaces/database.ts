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
  setting: SettingTable;
  user: UserTable;
  role: RoleTable;
  session: SessionTable;
  recipe: RecipeTable;
  recipe_acl: RecipeAclTable;
  recipe_bag: RecipeBagTable;
  bag: BagTable;
  bag_acl: BagAclTable;
  tiddler: TiddlerTable;
  field: FieldTable;
}
