import { Module } from '@nestjs/common';

import { LoginController } from './login.controller';
import { LogoutController } from './logout.controller';

@Module({
  controllers: [LoginController, LogoutController],
})
export class AuthnModule {}
