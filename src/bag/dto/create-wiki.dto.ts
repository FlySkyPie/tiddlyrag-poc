import { ApiProperty } from '@nestjs/swagger';

/**
 * This just a sample, not related on the project.
 */
export class CreateWikiDto {
  @ApiProperty({
    description: 'Specify uniq id for the wiki in Kebab case',
    format: 'string',
  })
  id!: string;
}
