import { Injectable, Inject } from '@nestjs/common';
import { ContentItemRepository, ContentTypeRepository } from '../domain';
@Injectable()
export class GetContentListUseCase {
  constructor(@Inject('ContentItemRepository') private readonly contentRepo: ContentItemRepository, @Inject('ContentTypeRepository') private readonly contentTypeRepo: ContentTypeRepository) {}
  async execute(projectId: string, slug: string, options?: any) {
    const ct = await this.contentTypeRepo.findBySlug(projectId, slug);
    if (!ct) throw new Error('Not found');
    const { items, total } = await this.contentRepo.findByContentTypeSlug(projectId, slug, { status: 'Published', ...options });
    return { items: items.map(i => ({ id: i.id, slug: ct.slug, status: i.status, data: i.publishedRevision?.data || {}, language: i.publishedRevision?.languageCode || 'ja', version: i.publishedRevision?.version || 0, createdAt: i.createdAt, updatedAt: i.updatedAt })), total, page: options?.page || 1, perPage: options?.perPage || 20, hasMore: false };
  }
}
@Injectable() export class GetContentByIdUseCase { constructor(@Inject('ContentItemRepository') private readonly contentRepo: ContentItemRepository) {} async execute(id: string) { return this.contentRepo.findById(id); } }
@Injectable() export class GetSingletonContentUseCase { constructor(@Inject('ContentItemRepository') private readonly contentRepo: ContentItemRepository, @Inject('ContentTypeRepository') private readonly contentTypeRepo: ContentTypeRepository) {} async execute(projectId: string, slug: string) { return this.contentRepo.findSingletonByContentTypeSlug(projectId, slug); } }
