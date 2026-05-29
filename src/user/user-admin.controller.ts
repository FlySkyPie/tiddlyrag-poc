import { Controller, Post, Body, HttpCode } from '@nestjs/common';
import { ApiTags } from '@nestjs/swagger';

@ApiTags('User', 'Admin')
@Controller('admin')
export class UserAdminController {
  @Post('user_edit_data')
  @HttpCode(200)
  async editUserData(@Body() body: any): Promise<{ success: boolean }> {
    throw new Error('Not implement yet');
  }

  @Post('user_create')
  @HttpCode(200)
  async createUser(@Body() body: any): Promise<{ success: boolean }> {
    throw new Error('Not implement yet');
  }

  @Post('user_delete')
  @HttpCode(200)
  async deleteUser(@Body() body: any): Promise<{ success: boolean }> {
    throw new Error('Not implement yet');
  }

  @Post('user_list')
  @HttpCode(200)
  async listUsers(@Body() body: any): Promise<{ success: boolean }> {
    throw new Error('Not implement yet');
  }

  @Post('user_update')
  @HttpCode(200)
  async updateUser(@Body() body: any): Promise<{ success: boolean }> {
    throw new Error('Not implement yet');
  }

  @Post('user_update_password')
  @HttpCode(200)
  async updateUserPassword(@Body() body: any): Promise<{ success: boolean }> {
    throw new Error('Not implement yet');
  }

  @Post('role_create')
  @HttpCode(200)
  async createRole(@Body() body: any): Promise<{ success: boolean }> {
    throw new Error('Not implement yet');
  }

  @Post('role_update')
  @HttpCode(200)
  async updateRole(@Body() body: any): Promise<{ success: boolean }> {
    throw new Error('Not implement yet');
  }
}
