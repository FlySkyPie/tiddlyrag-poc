import { Injectable } from '@nestjs/common';

import { BagRepository } from './bag.repository';

@Injectable()
export class BagService {
  constructor(private readonly bagRepository: BagRepository) {}
}
