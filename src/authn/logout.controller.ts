import { Controller, Post, HttpCode } from '@nestjs/common';

@Controller('logout')
export class LogoutController {
  @Post()
  @HttpCode(200)
  async authLogout(): Promise<any> {
    throw new Error('Not implement yet');
  }
}
