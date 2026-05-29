import { ApiProperty, ApiPropertyOptional } from '@nestjs/swagger';

/**
 * Input for creating or updating a bag
 * Corresponds to BagCreateOrUpdateInput schema in OpenAPI spec
 */
export class BagCreateOrUpdateInputDto {
  @ApiProperty({ description: 'The name of the bag' })
  bag_name!: string;

  @ApiPropertyOptional({ description: 'Description of the bag' })
  description?: string;

  @ApiPropertyOptional({ description: 'Owner user ID' })
  owner_id?: string;

  @ApiProperty({
    description:
      'If true, only creates a new bag; if false, updates existing bag',
  })
  create_only!: boolean;
}
