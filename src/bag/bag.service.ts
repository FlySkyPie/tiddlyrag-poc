import { Injectable, NotFoundException } from '@nestjs/common';

import { BagRepository } from './bag.repository';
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

    const { tiddler, fields } = result;
    const fieldObj = Object.fromEntries(
      fields.map(({ field_name, field_value }) => [field_name, field_value]),
    );
    const dto = {
      title: tiddler.title,
      ...fieldObj,
    };

    if (typeof fieldObj.tags === 'string') {
      Object.assign(dto, {
        tags: fieldObj.tags.split(' '),
      });
    }

    return dto;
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
}
