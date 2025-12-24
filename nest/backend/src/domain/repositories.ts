import { ContentItem, ContentType, Project } from './entities';
export interface ContentItemRepository {
  findById(id: string): Promise<ContentItem | null>;
  findByContentTypeSlug(projectId: string, slug: string, options?: any): Promise<{ items: ContentItem[]; total: number }>;
  findSingletonByContentTypeSlug(projectId: string, slug: string, language?: string): Promise<ContentItem | null>;
}
export interface ContentTypeRepository {
  findById(id: string): Promise<ContentType | null>;
  findBySlug(projectId: string, slug: string): Promise<ContentType | null>;
  findByProject(projectId: string): Promise<ContentType[]>;
}
export interface ProjectRepository {
  findByApiKey(apiKey: string): Promise<Project | null>;
  findById(id: string): Promise<Project | null>;
}
