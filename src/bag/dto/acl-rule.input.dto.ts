import { ApiProperty } from '@nestjs/swagger';

/**
 * ACL rule input for bag and recipe ACL updates
 * Corresponds to AclRuleInput schema in OpenAPI spec
 */
export class AclRuleInputDto {
  @ApiProperty({ description: 'The role ID' })
  role_id!: string;

  @ApiProperty({
    description: 'Permission level',
    enum: ['READ', 'WRITE', 'ADMIN'],
  })
  permission!: 'READ' | 'WRITE' | 'ADMIN';
}
