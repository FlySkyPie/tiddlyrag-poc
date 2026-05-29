import { ApiProperty } from '@nestjs/swagger';

/**
 * Multipart form for uploading a tiddler
 * Corresponds to TiddlerMultipartForm schema in OpenAPI spec
 */
export class TiddlerMultipartFormDto {
  @ApiProperty({
    description: 'The title of the tiddler',
  })
  title!: string;

  @ApiProperty({
    description: 'The text/content of the tiddler',
  })
  text!: string;
}
