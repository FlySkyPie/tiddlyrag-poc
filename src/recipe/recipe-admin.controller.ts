import { Controller, Post, Body, HttpCode } from '@nestjs/common';

@Controller('admin')
export class RecipeAdminController {
  @Post('recipe_create_or_update')
  @HttpCode(200)
  async createOrUpdateRecipe(@Body() body: any): Promise<{ success: boolean }> {
    throw new Error('Not implement yet');
  }

  @Post('recipe_delete')
  @HttpCode(200)
  async deleteRecipe(@Body() body: any): Promise<{ success: boolean }> {
    throw new Error('Not implement yet');
  }

  @Post('recipe_acl_update')
  @HttpCode(200)
  async updateRecipeAcl(@Body() body: any): Promise<{ success: boolean }> {
    throw new Error('Not implement yet');
  }
}
