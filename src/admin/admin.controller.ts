import { Controller, Post, Param, Body, HttpCode } from '@nestjs/common';

@Controller('admin')
export class AdminController {
  @Post(':key')
  @HttpCode(200)
  async adminCommand(
    @Param('key') key: string,
    @Body() body: any,
  ): Promise<{ success: boolean }> {
    throw new Error('Not implement yet');
  }
}
