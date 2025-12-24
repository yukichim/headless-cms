import { Controller, Get, Headers, Inject, UnauthorizedException } from '@nestjs/common';
import { ContentTypeRepository, ProjectRepository } from '../domain';
@Controller('delivery/schemas')
export class SchemaController {
  constructor(@Inject('ContentTypeRepository') private readonly ctRepo: ContentTypeRepository, @Inject('ProjectRepository') private readonly projectRepo: ProjectRepository) {}
  @Get() async list(@Headers('x-api-key') key: string) {
    const p = await this.validate(key);
    return this.ctRepo.findByProject(p.id);
  }
  private async validate(key: string) {
    const p = await this.projectRepo.findByApiKey(key);
    if (!p) throw new UnauthorizedException();
    return p;
  }
}
