"""
Domain Layer - Domain Services
"""
import uuid
import secrets
from typing import Dict, Any, List
from slugify import slugify
from .entities import ContentType, FieldType

class SlugService:
    def __init__(self, content_type_repo): self.content_type_repo = content_type_repo
    def generate_unique_slug(self, project_id: uuid.UUID, name: str) -> str:
        base_slug = slugify(name)
        slug = base_slug
        counter = 1
        while self.content_type_repo.find_by_slug(project_id, slug):
            slug = f"{base_slug}-{counter}"
            counter += 1
        return slug
    def is_slug_available(self, project_id: uuid.UUID, slug: str, exclude_id: uuid.UUID = None) -> bool:
        existing = self.content_type_repo.find_by_slug(project_id, slug)
        return not existing or (exclude_id and existing.id == exclude_id)

class ApiKeyService:
    @staticmethod
    def generate_api_key() -> str: return secrets.token_urlsafe(32)

class ContentValidationService:
    def validate_content_data(self, content_type: ContentType, data: Dict[str, Any]) -> List[str]:
        errors = []
        for field in content_type.fields:
            value = data.get(field.key)
            if field.validation_rules.get('required') and value in [None, '', []]:
                errors.append(f"Field '{field.name}' is required")
        return errors
