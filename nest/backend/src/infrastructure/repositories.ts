import { Injectable } from '@nestjs/common';
import { ContentItem, ContentType, Project, ContentStatus, FieldType, ContentItemRepository, ContentTypeRepository, ProjectRepository } from '../domain';
@Injectable() export class MockContentItemRepository implements ContentItemRepository {
  async findById(id: string): Promise<any> { return null; }
  async findByContentTypeSlug(projectId: string, slug: string, options?: any): Promise<any> { return { items: [], total: 0 }; }
  async findSingletonByContentTypeSlug(projectId: string, slug: string): Promise<any> { return null; }
}
@Injectable() export class MockContentTypeRepository implements ContentTypeRepository {
  async findById(id: string): Promise<any> { return null; }
  async findBySlug(projectId: string, slug: string): Promise<any> { return null; }
  async findByProject(projectId: string): Promise<any> { return []; }
}
@Injectable() export class MockProjectRepository implements ProjectRepository {
  async findByApiKey(apiKey: string): Promise<any> { return { id: 'proj-1', name: 'Demo', slug: 'demo', apiKey: 'demo-key' }; }
  async findById(id: string): Promise<any> { return null; }
}
