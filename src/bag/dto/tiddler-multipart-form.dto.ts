import { ApiProperty } from '@nestjs/swagger';

/**
 * Multipart form for uploading a tiddler
 * Corresponds to TiddlerMultipartForm schema in OpenAPI spec
 */
export class TiddlerMultipartFormDto {
  // Custom tiddler fields can be added using the tiddler-field- prefix
  // (e.g., tiddler-field-tags, tiddler-field-created)
  // These are handled dynamically and not explicitly defined
  [key: string]: any;

  @ApiProperty({
    description:
      'The file to upload (required). Filename becomes title, Content-Type becomes type.',
    type: 'string',
    format: 'binary',
  })
  'file-to-upload': Express.Multer.File;
}
