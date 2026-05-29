import {
  Controller,
  Get,
  Post,
  Put,
  Delete,
  Head,
  Param,
  Body,
  UseInterceptors,
  UploadedFiles,
} from '@nestjs/common';
import { FileFieldsInterceptor } from '@nestjs/platform-express';
import {
  ApiTags,
  ApiOperation,
  ApiResponse,
  ApiParam,
  ApiConsumes,
} from '@nestjs/swagger';
import {
  TiddlerFieldsDto,
  TiddlerSaveResultDto,
  TiddlerDeleteResultDto,
} from './dto';

@ApiTags('Bags')
@Controller('bags')
export class BagController {
  @Post(':bag_name/tiddlers')
  @ApiOperation({
    summary: 'Create or update a tiddler in a bag via multi-part form upload',
  })
  @ApiParam({ name: 'bag_name', description: 'The name of the bag' })
  @ApiConsumes('multipart/form-data')
  @ApiResponse({
    status: 200,
    description: 'Success',
    type: TiddlerSaveResultDto,
  })
  @ApiResponse({ status: 404, description: 'Bag not found' })
  @UseInterceptors(
    FileFieldsInterceptor([
      { name: 'title', maxCount: 1 },
      { name: 'text', maxCount: 1 },
    ]),
  )
  async postFormMultipartBagTiddler(
    @Param('bag_name') bagName: string,
    @UploadedFiles() files: Express.Multer.File[],
  ): Promise<TiddlerSaveResultDto> {
    throw new Error('Not implement yet');
  }

  @Get(':bag_name/tiddlers/:title')
  @ApiOperation({ summary: 'Load a tiddler from a bag' })
  @ApiParam({ name: 'bag_name', description: 'The name of the bag' })
  @ApiParam({ name: 'title', description: 'The title of the tiddler' })
  @ApiResponse({
    status: 200,
    description: 'Tiddler content returned',
    type: TiddlerFieldsDto,
  })
  @ApiResponse({ status: 404, description: 'Tiddler not found' })
  async getBagTiddler(
    @Param('bag_name') bagName: string,
    @Param('title') title: string,
  ): Promise<TiddlerFieldsDto> {
    throw new Error('Not implement yet');
  }

  @Head(':bag_name/tiddlers/:title')
  @ApiOperation({ summary: 'Check if a tiddler exists in a bag' })
  @ApiParam({ name: 'bag_name', description: 'The name of the bag' })
  @ApiParam({ name: 'title', description: 'The title of the tiddler' })
  @ApiResponse({ status: 200, description: 'Tiddler exists' })
  @ApiResponse({ status: 404, description: 'Tiddler not found' })
  async headBagTiddler(
    @Param('bag_name') bagName: string,
    @Param('title') title: string,
  ): Promise<void> {
    throw new Error('Not implement yet');
  }

  @Put(':bag_name/tiddlers/:title')
  @ApiOperation({ summary: 'Save a tiddler into a specific bag' })
  @ApiParam({ name: 'bag_name', description: 'The name of the bag' })
  @ApiParam({ name: 'title', description: 'The title of the tiddler' })
  @ApiConsumes('application/json', 'text/x-mws-tiddler')
  @ApiResponse({
    status: 200,
    description: 'Successfully saved',
    type: TiddlerSaveResultDto,
  })
  async putBagTiddler(
    @Param('bag_name') bagName: string,
    @Param('title') title: string,
    @Body() body: TiddlerFieldsDto,
  ): Promise<TiddlerSaveResultDto> {
    throw new Error('Not implement yet');
  }

  @Delete(':bag_name/tiddlers/:title')
  @ApiOperation({ summary: 'Delete a tiddler from a bag' })
  @ApiParam({ name: 'bag_name', description: 'The name of the bag' })
  @ApiParam({ name: 'title', description: 'The title of the tiddler' })
  @ApiResponse({
    status: 200,
    description: 'Successfully deleted',
    type: TiddlerDeleteResultDto,
  })
  async deleteBagTiddler(
    @Param('bag_name') bagName: string,
    @Param('title') title: string,
  ): Promise<TiddlerDeleteResultDto> {
    throw new Error('Not implement yet');
  }
}
