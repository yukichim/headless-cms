"""
Use Case Layer - Content
"""
import uuid
from dataclasses import dataclass
from typing import List, Optional, Dict, Any
from ..domain import ContentItem, ContentTypeRepository, ContentItemRepository, ContentValidationService, User

@dataclass
class CreateContentInput: content_type_id: str; data: Dict[str, Any]; language_code: str = "ja"; status: str = "Draft"

class ContentManagementUseCase:
    def __init__(self, content_repo: ContentItemRepository, content_type_repo: ContentTypeRepository, validation_service: ContentValidationService):
        self.content_repo = content_repo
        self.content_type_repo = content_type_repo
        self.validation_service = validation_service
    def create(self, input_data: CreateContentInput, user: User) -> ContentItem:
        ct_id = uuid.UUID(input_data.content_type_id)
        ct = self.content_type_repo.find_by_id(ct_id)
        if not ct: raise ValueError("Content type not found")
        errors = self.validation_service.validate_content_data(ct, input_data.data)
        if errors: raise ValueError(f"Validation failed: {errors}")
        content = ContentItem(id=uuid.uuid4(), content_type_id=ct_id, created_by=user.id)
        rev = content.create_revision(input_data.data, input_data.language_code)
        if input_data.status == "Published": content.publish(rev.id)
        return self.content_repo.save(content)
    def list_by_content_type(self, ct_id: str, page: int = 1, per_page: int = 20): return self.content_repo.find_by_content_type(uuid.UUID(ct_id), page, per_page)
    def get_by_id(self, content_id: str) -> Optional[ContentItem]: return self.content_repo.find_by_id(uuid.UUID(content_id))
