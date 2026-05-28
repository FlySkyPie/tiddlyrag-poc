import { Module } from '@nestjs/common';

import { BagController } from './bag.controller';

@Module({
  controllers: [BagController],
})
export class BagModule {}
