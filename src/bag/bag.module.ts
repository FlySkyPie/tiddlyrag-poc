import { Module } from '@nestjs/common';

import { DatabaseModule } from '../database/database.module';

import { BagController } from './bag.controller';
import { BagRepository } from './bag.repository';
import { BagService } from './bag.service';

@Module({
  imports: [DatabaseModule],
  controllers: [BagController],
  providers: [BagRepository, BagService],
})
export class BagModule {}
