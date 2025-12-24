"""
Infrastructure Layer - Repositories
"""
import uuid
from typing import List, Optional, Tuple
from ..domain import User, Role, Project, ContentType, FieldDefinition, FieldType, ContentItem, ContentRevision, ContentStatus, UserRepository, RoleRepository, ProjectRepository, ContentTypeRepository, ContentItemRepository
from .models import UserModel, RoleModel, ProjectModel, ContentTypeModel, FieldDefinitionModel, ContentItemModel, ContentRevisionModel

class DjangoUserRepository(UserRepository):
    def find_by_id(self, user_id: uuid.UUID) -> Optional[User]:
        try:
            m = UserModel.objects.get(id=user_id)
            return User(id=m.id, email=m.email, password_hash=m.password)
        except UserModel.DoesNotExist: return None
    def find_by_email(self, email: str) -> Optional[User]:
        try:
            m = UserModel.objects.get(email=email)
            return User(id=m.id, email=m.email, password_hash=m.password)
        except UserModel.DoesNotExist: return None
    def save(self, user: User) -> User:
        m, _ = UserModel.objects.update_or_create(id=user.id, defaults={'email': user.email, 'password': user.password_hash})
        return user
    def delete(self, user_id: uuid.UUID): UserModel.objects.filter(id=user_id).delete()

class DjangoRoleRepository(RoleRepository):
    def find_by_id(self, role_id: uuid.UUID) -> Optional[Role]: return None
    def find_by_name(self, name: str) -> Optional[Role]: return None
    def save(self, role: Role) -> Role: return role

class DjangoContentTypeRepository(ContentTypeRepository):
    def find_by_id(self, ct_id: uuid.UUID) -> Optional[ContentType]:
        try: return self._to_domain(ContentTypeModel.objects.get(id=ct_id))
        except ContentTypeModel.DoesNotExist: return None
    def find_by_project(self, project_id: uuid.UUID) -> List[ContentType]: return [self._to_domain(m) for m in ContentTypeModel.objects.filter(project_id=project_id)]
    def find_by_slug(self, project_id: uuid.UUID, slug: str) -> Optional[ContentType]:
        try: return self._to_domain(ContentTypeModel.objects.get(project_id=project_id, slug=slug))
        except ContentTypeModel.DoesNotExist: return None
    def save(self, ct: ContentType) -> ContentType:
        m, _ = ContentTypeModel.objects.update_or_create(id=ct.id, defaults={'project_id': ct.project_id, 'name': ct.name, 'slug': ct.slug, 'is_singleton': ct.is_singleton})
        for f in ct.fields: FieldDefinitionModel.objects.update_or_create(id=f.id, defaults={'content_type': m, 'name': f.name, 'key': f.key, 'field_type': f.field_type.value, 'validation_rules': f.validation_rules, 'order': f.order})
        return ct
    def delete(self, ct_id: uuid.UUID): ContentTypeModel.objects.filter(id=ct_id).delete()
    def _to_domain(self, m):
        fields = [FieldDefinition(id=f.id, name=f.name, key=f.key, field_type=FieldType(f.field_type), validation_rules=f.validation_rules, order=f.order) for f in m.fields.all()]
        return ContentType(id=m.id, project_id=m.project_id, name=m.name, slug=m.slug, is_singleton=m.is_singleton, fields=fields)

class DjangoContentItemRepository(ContentItemRepository):
    def find_by_id(self, content_id: uuid.UUID) -> Optional[ContentItem]:
        try: return self._to_domain(ContentItemModel.objects.get(id=content_id))
        except ContentItemModel.DoesNotExist: return None
    def find_by_content_type(self, ct_id: uuid.UUID, page: int = 1, per_page: int = 20) -> Tuple[List[ContentItem], int]:
        qs = ContentItemModel.objects.filter(content_type_id=ct_id)
        return [self._to_domain(m) for m in qs[(page-1)*per_page:page*per_page]], qs.count()
    def save(self, content: ContentItem) -> ContentItem:
        m, _ = ContentItemModel.objects.update_or_create(id=content.id, defaults={'content_type_id': content.content_type_id, 'status': content.status.value.lower(), 'created_by_id': content.created_by})
        for r in content.revisions: ContentRevisionModel.objects.update_or_create(id=r.id, defaults={'content_item': m, 'version': r.version, 'data': r.data, 'language_code': r.language_code})
        if content.published_revision: m.published_revision_id = content.published_revision.id; m.save()
        return content
    def delete(self, content_id: uuid.UUID): ContentItemModel.objects.filter(id=content_id).delete()
    def _to_domain(self, m):
        revisions = [ContentRevision(id=r.id, version=r.version, data=r.data, language_code=r.language_code, created_at=r.created_at) for r in m.revisions.all()]
        pub_rev = next((r for r in revisions if r.id == m.published_revision_id), None)
        return ContentItem(id=m.id, content_type_id=m.content_type_id, status=ContentStatus(m.status.capitalize()), revisions=revisions, published_revision=pub_rev, created_by=m.created_by_id, created_at=m.created_at, updated_at=m.updated_at)
