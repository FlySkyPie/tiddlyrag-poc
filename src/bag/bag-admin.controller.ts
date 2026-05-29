import { Controller, Post, Body, HttpCode } from '@nestjs/common';
import { ApiTags } from '@nestjs/swagger';
import {
  BagCreateOrUpdateInputDto,
  BagDeleteInputDto,
  BagAclUpdateInputDto,
} from './dto';

@ApiTags('Bags', 'Admin')
@Controller('admin')
export class BagAdminController {
  @Post('bag_create_or_update')
  @HttpCode(200)
  async createOrUpdateBag(
    @Body() body: BagCreateOrUpdateInputDto,
  ): Promise<{ success: boolean }> {
    throw new Error('Not implement yet');
  }

  @Post('bag_delete')
  @HttpCode(200)
  async deleteBag(
    @Body() body: BagDeleteInputDto,
  ): Promise<{ success: boolean }> {
    throw new Error('Not implement yet');
  }

  @Post('bag_acl_update')
  @HttpCode(200)
  async updateBagAcl(
    @Body() body: BagAclUpdateInputDto,
  ): Promise<{ success: boolean }> {
    throw new Error('Not implement yet');
  }
}
