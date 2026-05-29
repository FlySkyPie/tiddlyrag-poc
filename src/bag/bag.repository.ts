import { Injectable } from '@nestjs/common';
import { KyselyService } from '@anchan828/nest-kysely';

import type { Database } from '../database/interfaces/database';

@Injectable()
export class BagRepository {
  constructor(private readonly kysely: KyselyService<Database>) {}
}
