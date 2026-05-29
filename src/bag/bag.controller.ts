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
  HttpCode,
  HttpStatus,
  NotFoundException,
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
import { BagService } from './bag.service';
import { BagRepository } from './bag.repository';

@ApiTags('Bags')
@Controller('bags')
export class BagController {
  constructor(
    private readonly bagService: BagService,
    private readonly bagRepository: BagRepository,
  ) {}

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
    // Extract title and text from uploaded files
    const titleFile = files?.find((f) => f.fieldname === 'title');
    const textFile = files?.find((f) => f.fieldname === 'text');

    const title = titleFile?.buffer?.toString() || '';
    const text = textFile?.buffer?.toString() || '';

    return this.bagService.saveTiddlerFromMultipart(bagName, title, text);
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
    return this.bagService.getTiddler(bagName, title);
  }

  @Head(':bag_name/tiddlers/:title')
  @ApiOperation({ summary: 'Check if a tiddler exists in a bag' })
  @ApiParam({ name: 'bag_name', description: 'The name of the bag' })
  @ApiParam({ name: 'title', description: 'The title of the tiddler' })
  @ApiResponse({ status: 200, description: 'Tiddler exists' })
  @ApiResponse({ status: 404, description: 'Tiddler not found' })
  @HttpCode(HttpStatus.OK)
  async headBagTiddler(
    @Param('bag_name') bagName: string,
    @Param('title') title: string,
  ): Promise<void> {
    const exists = await this.bagRepository.isTiddlerExists(bagName, title);
    if (!exists) {
      throw new NotFoundException(
        `Tiddler "${title}" not found in bag "${bagName}"`,
      );
    }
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
    // Ensure the title from the body matches the URL param
    const fields = { ...body, title: body.title || title };
    return this.bagService.saveTiddler(bagName, title, fields);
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
    return this.bagService.deleteTiddler(bagName, title);
  }
}
