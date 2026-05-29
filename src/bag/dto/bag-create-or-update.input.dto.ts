import { ApiProperty, ApiPropertyOptional } from '@nestjs/swagger';
import { AclRuleInputDto } from './acl-rule.input.dto';

/**
 * Input for creating or updating a bag
 * Corresponds to BagCreateOrUpdateInput schema in OpenAPI spec
 */
export class BagCreateOrUpdateInputDto {
  @ApiProperty({ description: 'The name of the bag' })
  bag_name!: string;

  @ApiProperty({ description: 'Description of the bag' })
  description!: string;

  @ApiProperty({ description: 'Owner user ID' })
  owner_id!: string;

  @ApiPropertyOptional({
    description: 'Read access control list',
    type: [AclRuleInputDto],
  })
  read_acl?: AclRuleInputDto[];

  @ApiPropertyOptional({
    description: 'Write access control list',
    type: [AclRuleInputDto],
  })
  write_acl?: AclRuleInputDto[];
}
