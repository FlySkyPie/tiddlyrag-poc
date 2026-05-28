import {
  Controller,
  Get,
  Post,
  Put,
  Delete,
  Head,
  Param,
  Body,
  Query,
} from '@nestjs/common';

@Controller('recipes')
export class RecipeController {
  @Post(':recipe_name/tiddlers')
  async postFormMultipartRecipeTiddler(
    @Param('recipe_name') recipeName: string,
  ): Promise<any> {
    throw new Error('Not implement yet');
  }

  @Get(':recipe_name/tiddlers/:title')
  async getRecipeTiddler(
    @Param('recipe_name') recipeName: string,
    @Param('title') title: string,
  ): Promise<any> {
    throw new Error('Not implement yet');
  }

  @Head(':recipe_name/tiddlers/:title')
  async headRecipeTiddler(
    @Param('recipe_name') recipeName: string,
    @Param('title') title: string,
  ): Promise<void> {
    throw new Error('Not implement yet');
  }

  @Put(':recipe_name/tiddlers/:title')
  async putRecipeTiddler(
    @Param('recipe_name') recipeName: string,
    @Param('title') title: string,
    @Body() body: any,
  ): Promise<any> {
    throw new Error('Not implement yet');
  }

  @Delete(':recipe_name/tiddlers/:title')
  async deleteRecipeTiddler(
    @Param('recipe_name') recipeName: string,
    @Param('title') title: string,
  ): Promise<any> {
    throw new Error('Not implement yet');
  }

  @Put(':recipe_name/rpc/:key')
  async rpcRecipeAction(
    @Param('recipe_name') recipeName: string,
    @Param('key') key: string,
    @Body() body: any,
  ): Promise<any[]> {
    throw new Error('Not implement yet');
  }

  @Get(':recipe_name/status')
  async getRecipeStatus(
    @Param('recipe_name') recipeName: string,
  ): Promise<any> {
    throw new Error('Not implement yet');
  }

  @Head(':recipe_name/status')
  async headRecipeStatus(
    @Param('recipe_name') recipeName: string,
  ): Promise<void> {
    throw new Error('Not implement yet');
  }

  @Get(':recipe_name/events')
  async getRecipeEvents(
    @Param('recipe_name') recipeName: string,
  ): Promise<any> {
    throw new Error('Not implement yet');
  }

  @Head(':recipe_name/events')
  async headRecipeEvents(
    @Param('recipe_name') recipeName: string,
  ): Promise<void> {
    throw new Error('Not implement yet');
  }

  @Get(':recipe_name/bags')
  async getRecipeBags(
    @Param('recipe_name') recipeName: string,
  ): Promise<any[]> {
    throw new Error('Not implement yet');
  }

  @Head(':recipe_name/bags')
  async headRecipeBags(
    @Param('recipe_name') recipeName: string,
  ): Promise<void> {
    throw new Error('Not implement yet');
  }

  @Get(':recipe_name/bags/:bag_name/state')
  async getRecipeBagState(
    @Param('recipe_name') recipeName: string,
    @Param('bag_name') bagName: string,
    @Query('last_known_revision_id') lastKnownRevisionId?: string,
    @Query('include_deleted') includeDeleted?: string,
  ): Promise<any> {
    throw new Error('Not implement yet');
  }

  @Head(':recipe_name/bags/:bag_name/state')
  async headRecipeBagState(
    @Param('recipe_name') recipeName: string,
    @Param('bag_name') bagName: string,
  ): Promise<void> {
    throw new Error('Not implement yet');
  }

  @Get(':recipe_name/all-bags-state')
  async getAllBagStates(
    @Param('recipe_name') recipeName: string,
    @Query('last_known_revision_id') lastKnownRevisionId?: string[],
    @Query('include_deleted') includeDeleted?: string[],
    @Query('gzip_stream') gzipStream?: string[],
  ): Promise<any[]> {
    throw new Error('Not implement yet');
  }

  @Head(':recipe_name/all-bags-state')
  async headAllBagStates(
    @Param('recipe_name') recipeName: string,
  ): Promise<void> {
    throw new Error('Not implement yet');
  }
}
