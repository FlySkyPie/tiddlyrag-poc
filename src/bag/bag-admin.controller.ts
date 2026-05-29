import { Controller, Post, Body, HttpCode } from '@nestjs/common';
import { ApiTags } from '@nestjs/swagger';

@ApiTags('Bags', 'Admin')
@Controller('admin')
export class BagAdminController {
  @Post('bag_create_or_update')
  @HttpCode(200)
  async createOrUpdateBag(@Body() body: any): Promise<{ success: boolean }> {
    throw new Error('Not implement yet');
  }

  @Post('bag_delete')
  @HttpCode(200)
  async deleteBag(@Body() body: any): Promise<{ success: boolean }> {
    throw new Error('Not implement yet');
  }

  @Post('bag_acl_update')
  @HttpCode(200)
  async updateBagAcl(@Body() body: any): Promise<{ success: boolean }> {
    throw new Error('Not implement yet');
  }
}
