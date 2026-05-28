import { Controller, Post, HttpCode } from '@nestjs/common';

@Controller('login')
export class LoginController {
  @Post('1')
  @HttpCode(200)
  async authLoginStep1(): Promise<any> {
    throw new Error('Not implement yet');
  }

  @Post('2')
  @HttpCode(200)
  async authLoginStep2(): Promise<any> {
    throw new Error('Not implement yet');
  }
}
