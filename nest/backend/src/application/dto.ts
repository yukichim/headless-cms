export interface ContentResponseDto { id: string; slug: string; status: string; data: Record<string, any>; language: string; version: number; publishedAt?: Date; createdAt: Date; updatedAt: Date; }
export interface ContentListResponseDto { items: ContentResponseDto[]; total: number; page: number; perPage: number; hasMore: boolean; }
export interface ContentTypeResponseDto { id: string; name: string; slug: string; isSingleton: boolean; fields: any[]; }
