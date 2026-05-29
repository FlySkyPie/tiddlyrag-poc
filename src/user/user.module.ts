import { Module } from '@nestjs/common';

import { UserController } from './user.controller';
import { UserAdminController } from './user-admin.controller';

@Module({
  controllers: [UserController, UserAdminController],
})
export class UserModule {}
