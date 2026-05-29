import { Module } from '@nestjs/common';

import { DatabaseModule } from '../database/database.module';

import { BagController } from './bag.controller';
import { BagRepository } from './bag.repository';
import { BagService } from './bag.service';
import { BagAdminController } from './bag-admin.controller';

@Module({
  imports: [DatabaseModule],
  controllers: [BagController, BagAdminController],
  providers: [BagRepository, BagService],
})
export class BagModule {}
