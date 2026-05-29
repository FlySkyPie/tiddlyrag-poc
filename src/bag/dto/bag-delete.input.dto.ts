import { ApiProperty } from '@nestjs/swagger';

/**
 * Input for deleting a bag
 * Corresponds to BagDeleteInput schema in OpenAPI spec
 */
export class BagDeleteInputDto {
  @ApiProperty({ description: 'The name of the bag to delete' })
  bag_name!: string;
}
