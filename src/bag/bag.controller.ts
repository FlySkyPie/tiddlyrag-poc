import { Controller, Get, Post, Put, Delete, Head, Param, Body } from '@nestjs/common';

@Controller('bags')
export class BagController {
  @Post(':bag_name/tiddlers')
  async postFormMultipartBagTiddler(
    @Param('bag_name') bagName: string,
  ): Promise<any> {
    throw new Error('Not implement yet');
  }

  @Get(':bag_name/tiddlers/:title')
  async getBagTiddler(
    @Param('bag_name') bagName: string,
    @Param('title') title: string,
  ): Promise<any> {
    throw new Error('Not implement yet');
  }

  @Head(':bag_name/tiddlers/:title')
  async headBagTiddler(
    @Param('bag_name') bagName: string,
    @Param('title') title: string,
  ): Promise<void> {
    throw new Error('Not implement yet');
  }

  @Put(':bag_name/tiddlers/:title')
  async putBagTiddler(
    @Param('bag_name') bagName: string,
    @Param('title') title: string,
    @Body() body: any,
  ): Promise<any> {
    throw new Error('Not implement yet');
  }

  @Delete(':bag_name/tiddlers/:title')
  async deleteBagTiddler(
    @Param('bag_name') bagName: string,
    @Param('title') title: string,
  ): Promise<any> {
    throw new Error('Not implement yet');
  }
}
