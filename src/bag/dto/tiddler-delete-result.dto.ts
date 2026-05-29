import { ApiProperty } from '@nestjs/swagger';

/**
 * Result of deleting a tiddler
 * Corresponds to TiddlerDeleteResult schema in OpenAPI spec
 */
export class TiddlerDeleteResultDto {
  @ApiProperty({
    description: 'The revision ID after deletion',
  })
  revision_id!: string;
}
