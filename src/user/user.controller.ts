import { Controller, Get, Head } from '@nestjs/common';

@Controller('user')
export class UserController {
  @Get('status')
  async getUserStatus(): Promise<any> {
    throw new Error('Not implement yet');
  }

  @Head('status')
  async headUserStatus(): Promise<void> {
    throw new Error('Not implement yet');
  }
}
