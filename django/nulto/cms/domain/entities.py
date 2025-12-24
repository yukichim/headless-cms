"""
Domain Layer - Entities
"""
import uuid
from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import List, Optional, Dict, Any

class ContentStatus(Enum):
    Draft = "Draft"
    Published = "Published"
    Archived = "Archived"

class FieldType(Enum):
    Text = "text"
    RichText = "rich_text"
    Number = "number"
    Boolean = "boolean"
    Date = "date"
    DateTime = "datetime"
    Image = "image"
    File = "file"
    Relation = "relation"
    Json = "json"

@dataclass
class Permission:
    id: uuid.UUID
    name: str
    code: str

@dataclass
class Role:
    id: uuid.UUID
    name: str
    description: str
    permissions: List[Permission] = field(default_factory=list)

@dataclass
class User:
    id: uuid.UUID
    email: str
    password_hash: str
    role: Optional[Role] = None

@dataclass
class Project:
    id: uuid.UUID
    name: str
    slug: str
    api_key: str
    owner: Optional[User] = None

@dataclass
class FieldDefinition:
    id: uuid.UUID
    name: str
    key: str
    field_type: FieldType
    validation_rules: Dict[str, Any] = field(default_factory=dict)
    order: int = 0

@dataclass
class ContentType:
    id: uuid.UUID
    project_id: uuid.UUID
    name: str
    slug: str
    is_singleton: bool = False
    fields: List[FieldDefinition] = field(default_factory=list)

@dataclass
class ContentRevision:
    id: uuid.UUID
    version: int
    data: Dict[str, Any]
    language_code: str = "ja"
    created_at: datetime = field(default_factory=datetime.utcnow)

@dataclass
class ContentItem:
    id: uuid.UUID
    content_type_id: uuid.UUID
    status: ContentStatus = ContentStatus.Draft
    revisions: List[ContentRevision] = field(default_factory=list)
    published_revision: Optional[ContentRevision] = None
    created_by: Optional[uuid.UUID] = None
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)

    @property
    def latest_revision(self) -> Optional[ContentRevision]:
        if not self.revisions: return None
        return max(self.revisions, key=lambda r: r.version)

    def create_revision(self, data: Dict[str, Any], language_code: str = "ja") -> ContentRevision:
        next_version = (self.latest_revision.version + 1) if self.latest_revision else 1
        revision = ContentRevision(id=uuid.uuid4(), version=next_version, data=data, language_code=language_code)
        self.revisions.append(revision)
        self.updated_at = datetime.utcnow()
        return revision

    def publish(self, revision_id: uuid.UUID):
        revision = next((r for r in self.revisions if r.id == revision_id), None)
        if not revision: raise ValueError("Revision not found")
        self.published_revision = revision
        self.status = ContentStatus.Published
        self.updated_at = datetime.utcnow()
