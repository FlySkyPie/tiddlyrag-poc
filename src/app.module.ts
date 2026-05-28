import { Module } from '@nestjs/common';
import { ConfigModule } from '@nestjs/config';

import databaseConfig from './config/database';
import { DatabaseModule } from './database/database.module';
import { UserModule } from './user/user.module';
import { AdminModule } from './admin/admin.module';
import { AuthnModule } from './authn/authn.module';
import { BagModule } from './bag/bag.module';
import { RecipeModule } from './recipe/recipe.module';

@Module({
  imports: [
    DatabaseModule,
    ConfigModule.forRoot({
      load: [databaseConfig],
      isGlobal: true,
    }),
    AdminModule,
    AuthnModule,
    BagModule,
    RecipeModule,
    UserModule,
  ],
  controllers: [],
  providers: [],
})
export class AppModule {}
