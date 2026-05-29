import { Injectable, NotFoundException } from '@nestjs/common';

import { BagRepository, TiddlerWithFields } from './bag.repository';
import { TiddlerFieldsDto } from './dto';
import { TiddlerSaveResultDto } from './dto/tiddler-save-result.dto';
import { TiddlerDeleteResultDto } from './dto/tiddler-delete-result.dto';

@Injectable()
export class BagService {
  constructor(private readonly bagRepository: BagRepository) {}

  /**
   * Get a tiddler from a bag with all its fields
   */
  public async getTiddler(
    bagName: string,
    title: string,
  ): Promise<TiddlerFieldsDto> {
    const result = await this.bagRepository.getTiddlerWithFields(
      bagName,
      title,
    );

    if (!result) {
      throw new NotFoundException(
        `Tiddler "${title}" not found in bag "${bagName}"`,
      );
    }

    return this.convertToTiddlerFieldsDto(result);
  }

  /**
   * Check if a tiddler exists in a bag
   */
  public async tiddlerExists(bagName: string, title: string): Promise<boolean> {
    return this.bagRepository.tiddlerExists(bagName, title);
  }

  /**
   * Save a tiddler to a bag
   */
  public async saveTiddler(
    bagName: string,
    title: string,
    fields: TiddlerFieldsDto,
  ): Promise<TiddlerSaveResultDto> {
    const revisionId = await this.bagRepository.saveTiddler(
      bagName,
      title,
      fields,
    );
    return { revision_id: revisionId };
  }

  /**
   * Save a tiddler from multipart form data
   */
  public async saveTiddlerFromMultipart(
    bagName: string,
    title: string,
    text: string,
  ): Promise<TiddlerSaveResultDto> {
    const fields: Record<string, unknown> = {
      title,
      text,
    };

    const revisionId = await this.bagRepository.saveTiddler(
      bagName,
      title,
      fields,
    );
    return { revision_id: revisionId };
  }

  /**
   * Delete a tiddler from a bag
   */
  public async deleteTiddler(
    bagName: string,
    title: string,
  ): Promise<TiddlerDeleteResultDto> {
    const revisionId = await this.bagRepository.deleteTiddler(bagName, title);
    return { revision_id: revisionId };
  }

  /**
   * Convert TiddlerWithFields to TiddlerFieldsDto
   */
  private convertToTiddlerFieldsDto(
    result: TiddlerWithFields,
  ): TiddlerFieldsDto {
    const { tiddler, fields } = result;

    const dto = new TiddlerFieldsDto();
    dto.title = tiddler.title;

    // Map fields to DTO
    if (fields.text !== undefined) {
      dto.text = fields.text;
    }
    if (fields.type !== undefined) {
      dto.type = fields.type;
    }
    if (fields.created !== undefined) {
      dto.created = fields.created;
    }
    if (fields.modified !== undefined) {
      dto.modified = fields.modified;
    }
    if (fields.tags !== undefined) {
      dto.tags = fields.tags.split(' ');
    }

    // Add any other custom fields
    for (const [key, value] of Object.entries(fields)) {
      if (!['text', 'type', 'created', 'modified', 'tags'].includes(key)) {
        (dto as Record<string, unknown>)[key] = value;
      }
    }

    return dto;
  }
}
