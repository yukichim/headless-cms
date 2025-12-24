export enum ContentStatus { Draft = 'Draft', Published = 'Published', Archived = 'Archived' }
export enum FieldType { Text = 'text', RichText = 'rich_text', Number = 'number', Boolean = 'boolean', Date = 'date', DateTime = 'datetime', Image = 'image', File = 'file', Relation = 'relation', Json = 'json' }
export interface FieldDefinition { id: string; name: string; key: string; fieldType: FieldType; validationRules: Record<string, any>; order: number; }
export interface ContentType { id: string; projectId: string; name: string; slug: string; isSingleton: boolean; fields: FieldDefinition[]; createdAt: Date; updatedAt: Date; }
export interface ContentRevision { id: string; version: number; data: Record<string, any>; languageCode: string; createdAt: Date; }
export interface ContentItem { id: string; contentTypeId: string; status: ContentStatus; revisions: ContentRevision[]; publishedRevision?: ContentRevision; createdBy?: string; createdAt: Date; updatedAt: Date; }
export interface Project { id: string; name: string; slug: string; apiKey: string; createdAt: Date; updatedAt: Date; }
