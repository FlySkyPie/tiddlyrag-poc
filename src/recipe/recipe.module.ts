import { Module } from '@nestjs/common';

import { RecipeController } from './recipe.controller';
import { RecipeAdminController } from './recipe-admin.controller';

@Module({
  controllers: [RecipeController, RecipeAdminController],
})
export class RecipeModule {}
