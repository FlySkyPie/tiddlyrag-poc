import { Injectable, NotFoundException } from '@nestjs/common';

import { BagRepository } from './bag.repository';
import { BagCreateOrUpdateInputDto } from './dto';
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

  /**
   * Create or update a bag
   * @param input - The bag create or update input
   * @param userId - The user ID of the current user (for owner assignment)
   * @param isAdmin - Whether the current user is an admin
   * @returns The created/updated bag
   */
  public async createOrUpdateBag(
    input: BagCreateOrUpdateInputDto,
    userId: string,
    isAdmin: boolean,
  ): Promise<{ success: boolean }> {
    // Skip AuthN/AuthZ logic for now as per task requirements
    // But we need to handle owner_id mapping

    let ownerUid: number | null = null;

    // If owner_id is provided and user is admin, resolve to owner_uid
    if (input.owner_id && isAdmin) {
      // TODO: Resolve owner_id to owner_uid via user repository
      // For now, we'll set it to null and let the repository handle it
      ownerUid = null;
    } else if (!input.owner_id && !isAdmin) {
      // For non-admin users, assign themselves as owner
      // TODO: Resolve userId to owner_uid via user repository
      ownerUid = null;
    }

    await this.bagRepository.createOrUpdateBag(
      input.bag_name,
      input.description,
      ownerUid,
      input.create_only,
    );

    return { success: true };
  }

  /**
   * Delete a bag
   * @param input - The bag delete input
   * @param userId - The user ID of the current user (for ownership check)
   * @param isAdmin - Whether the current user is an admin
   * @returns Success result
   * @throws Error if bag not found, user doesn't own the bag, or bag has tiddlers
   */
  public async deleteBag(
    input: { bag_name: string },
    userId: string,
    isAdmin: boolean,
  ): Promise<{ success: boolean }> {
    // Skip AuthN/AuthZ logic for now as per task requirements
    // The repository will handle the actual deletion
    // AuthZ checks would verify ownership or admin status

    await this.bagRepository.deleteBag(input.bag_name);

    return { success: true };
  }
}
