import { Module } from '@nestjs/common';
import { AppController } from './app.controller';
import { AppService } from './app.service';
import { ContentController, SchemaController } from './interfaces';
import {
  GetContentListUseCase,
  GetContentByIdUseCase,
  GetSingletonContentUseCase,
} from './application';
import {
  MockContentItemRepository,
  MockContentTypeRepository,
  MockProjectRepository,
} from './infrastructure';

@Module({
  imports: [],
  controllers: [AppController, ContentController, SchemaController],
  providers: [
    AppService,
    // Use Cases
    GetContentListUseCase,
    GetContentByIdUseCase,
    GetSingletonContentUseCase,
    // Repositories (Mock implementations for demo)
    {
      provide: 'ContentItemRepository',
      useClass: MockContentItemRepository,
    },
    {
      provide: 'ContentTypeRepository',
      useClass: MockContentTypeRepository,
    },
    {
      provide: 'ProjectRepository',
      useClass: MockProjectRepository,
    },
  ],
})
export class AppModule {}
