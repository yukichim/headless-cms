"""
Domain Layer - Repository Interfaces
"""
import uuid
from abc import ABC, abstractmethod
from typing import List, Optional, Tuple
from .entities import User, Role, Project, ContentType, ContentItem

class UserRepository(ABC):
    @abstractmethod
    def find_by_id(self, user_id: uuid.UUID) -> Optional[User]: pass
    @abstractmethod
    def find_by_email(self, email: str) -> Optional[User]: pass
    @abstractmethod
    def save(self, user: User) -> User: pass
    @abstractmethod
    def delete(self, user_id: uuid.UUID) -> None: pass

class RoleRepository(ABC):
    @abstractmethod
    def find_by_id(self, role_id: uuid.UUID) -> Optional[Role]: pass
    @abstractmethod
    def find_by_name(self, name: str) -> Optional[Role]: pass
    @abstractmethod
    def save(self, role: Role) -> Role: pass

class ProjectRepository(ABC):
    @abstractmethod
    def find_by_id(self, project_id: uuid.UUID) -> Optional[Project]: pass
    @abstractmethod
    def find_by_api_key(self, api_key: str) -> Optional[Project]: pass
    @abstractmethod
    def save(self, project: Project) -> Project: pass

class ContentTypeRepository(ABC):
    @abstractmethod
    def find_by_id(self, content_type_id: uuid.UUID) -> Optional[ContentType]: pass
    @abstractmethod
    def find_by_project(self, project_id: uuid.UUID) -> List[ContentType]: pass
    @abstractmethod
    def find_by_slug(self, project_id: uuid.UUID, slug: str) -> Optional[ContentType]: pass
    @abstractmethod
    def save(self, content_type: ContentType) -> ContentType: pass
    @abstractmethod
    def delete(self, content_type_id: uuid.UUID) -> None: pass

class ContentItemRepository(ABC):
    @abstractmethod
    def find_by_id(self, content_id: uuid.UUID) -> Optional[ContentItem]: pass
    @abstractmethod
    def find_by_content_type(self, content_type_id: uuid.UUID, page: int = 1, per_page: int = 20) -> Tuple[List[ContentItem], int]: pass
    @abstractmethod
    def save(self, content: ContentItem) -> ContentItem: pass
    @abstractmethod
    def delete(self, content_id: uuid.UUID) -> None: pass
