import { ApiProperty } from '@nestjs/swagger';

/**
 * Result of saving a tiddler
 * Corresponds to TiddlerSaveResult schema in OpenAPI spec
 */
export class TiddlerSaveResultDto {
  @ApiProperty({
    description: 'The revision ID of the saved tiddler',
  })
  revision_id!: string;
}
