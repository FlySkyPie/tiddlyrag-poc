import { Controller, Post, Body, HttpCode } from '@nestjs/common';
import { ApiTags } from '@nestjs/swagger';
import {
  BagCreateOrUpdateInputDto,
  BagDeleteInputDto,
  BagAclUpdateInputDto,
} from './dto';
import { BagService } from './bag.service';

@ApiTags('Bags', 'Admin')
@Controller('admin')
export class BagAdminController {
  constructor(private readonly bagService: BagService) {}

  @Post('bag_create_or_update')
  @HttpCode(200)
  async createOrUpdateBag(
    @Body() body: BagCreateOrUpdateInputDto,
  ): Promise<{ success: boolean }> {
    // Skip AuthN/AuthZ logic for now - pass default values
    // TODO: Get actual userId and isAdmin from request
    return this.bagService.createOrUpdateBag(body, 'anonymous', false);
  }

  @Post('bag_delete')
  @HttpCode(200)
  async deleteBag(
    @Body() body: BagDeleteInputDto,
  ): Promise<{ success: boolean }> {
    // Skip AuthN/AuthZ logic for now - pass default values
    // TODO: Get actual userId and isAdmin from request
    return this.bagService.deleteBag(body, 'anonymous', false);
  }

  @Post('bag_acl_update')
  @HttpCode(200)
  async updateBagAcl(
    @Body() body: BagAclUpdateInputDto,
  ): Promise<{ success: boolean }> {
    throw new Error('Not implement yet');
  }
}
