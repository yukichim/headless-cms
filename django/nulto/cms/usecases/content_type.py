"""
Use Case Layer - Content Type
"""
import uuid
from dataclasses import dataclass, field
from typing import List, Optional, Dict, Any
from ..domain import ContentType, FieldDefinition, FieldType, ContentTypeRepository, SlugService

@dataclass
class FieldDefinitionInput: name: str; key: str; field_type: str; validation_rules: Dict[str, Any] = field(default_factory=dict); order: int = 0
@dataclass
class CreateContentTypeInput: project_id: str; name: str; slug: Optional[str] = None; is_singleton: bool = False; fields: List[FieldDefinitionInput] = field(default_factory=list)

class ContentTypeUseCase:
    def __init__(self, content_type_repo: ContentTypeRepository, slug_service: SlugService):
        self.content_type_repo = content_type_repo
        self.slug_service = slug_service
    def create(self, input_data: CreateContentTypeInput) -> ContentType:
        project_id = uuid.UUID(input_data.project_id)
        slug = input_data.slug or self.slug_service.generate_unique_slug(project_id, input_data.name)
        fields = [FieldDefinition(id=uuid.uuid4(), name=f.name, key=f.key, field_type=FieldType(f.field_type), validation_rules=f.validation_rules, order=f.order) for f in input_data.fields]
        ct = ContentType(id=uuid.uuid4(), project_id=project_id, name=input_data.name, slug=slug, is_singleton=input_data.is_singleton, fields=fields)
        return self.content_type_repo.save(ct)
    def get_by_project(self, project_id: str) -> List[ContentType]: return self.content_type_repo.find_by_project(uuid.UUID(project_id))
    def get_by_id(self, ct_id: str) -> Optional[ContentType]: return self.content_type_repo.find_by_id(uuid.UUID(ct_id))
