import { ApiProperty } from '@nestjs/swagger';
import { AclRuleInputDto } from './acl-rule.input.dto';

/**
 * Input for updating bag ACL
 * Corresponds to BagAclUpdateInput schema in OpenAPI spec
 */
export class BagAclUpdateInputDto {
  @ApiProperty({ description: 'The name of the bag' })
  bag_name!: string;

  @ApiProperty({
    description: 'Access control list',
    type: [AclRuleInputDto],
  })
  acl!: AclRuleInputDto[];
}
