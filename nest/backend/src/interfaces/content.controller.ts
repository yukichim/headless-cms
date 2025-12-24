import { Controller, Get, Param, Query, Headers, Inject, UnauthorizedException } from '@nestjs/common';
import { GetContentListUseCase, GetContentByIdUseCase, GetSingletonContentUseCase } from '../application';
import { ProjectRepository } from '../domain';
@Controller('delivery')
export class ContentController {
  constructor(private readonly listUc: GetContentListUseCase, private readonly idUc: GetContentByIdUseCase, private readonly singletonUc: GetSingletonContentUseCase, @Inject('ProjectRepository') private readonly projectRepo: ProjectRepository) {}
  @Get(':contentType') async list(@Param('contentType') slug: string, @Query('page') page: string, @Headers('x-api-key') key: string) {
    const p = await this.validate(key);
    return this.listUc.execute(p.id, slug, { page: parseInt(page) || 1 });
  }
  private async validate(key: string) {
    const p = await this.projectRepo.findByApiKey(key);
    if (!p) throw new UnauthorizedException();
    return p;
  }
}
