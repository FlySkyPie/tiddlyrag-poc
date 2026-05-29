import { ApiProperty, ApiPropertyOptional } from '@nestjs/swagger';

/**
 * A tiddler with its fields and content
 * Corresponds to TiddlerFields schema in OpenAPI spec
 */
export class TiddlerFieldsDto {
  [key: string]: any;

  @ApiProperty({ description: 'The title of the tiddler' })
  title!: string;

  @ApiPropertyOptional({ description: 'The text/content of the tiddler' })
  text?: string;

  @ApiPropertyOptional({ description: 'The MIME type of the tiddler' })
  type?: string;

  @ApiPropertyOptional({ description: 'Creation timestamp' })
  created?: string;

  @ApiPropertyOptional({ description: 'Last modified timestamp' })
  modified?: string;

  @ApiPropertyOptional({ description: 'Tags associated with the tiddler' })
  tags?: string[];

  // Additional fields are allowed - handled by index signature above
}
