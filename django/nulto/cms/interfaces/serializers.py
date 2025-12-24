"""
Interface Layer - Serializers
"""
from rest_framework import serializers

class UserSerializer(serializers.Serializer):
    id = serializers.UUIDField(read_only=True)
    email = serializers.EmailField()

class FieldDefinitionSerializer(serializers.Serializer):
    id = serializers.UUIDField(read_only=True)
    name = serializers.CharField()
    key = serializers.CharField()
    field_type = serializers.CharField()
    validation_rules = serializers.DictField(default=dict)
    order = serializers.IntegerField(default=0)

class ContentTypeSerializer(serializers.Serializer):
    id = serializers.UUIDField(read_only=True)
    project_id = serializers.UUIDField()
    name = serializers.CharField()
    slug = serializers.SlugField(required=False)
    is_singleton = serializers.BooleanField(default=False)
    fields = FieldDefinitionSerializer(many=True, default=list)

class ContentRevisionSerializer(serializers.Serializer):
    id = serializers.UUIDField(read_only=True)
    version = serializers.IntegerField(read_only=True)
    data = serializers.DictField()
    language_code = serializers.CharField(default='ja')

class ContentItemSerializer(serializers.Serializer):
    id = serializers.UUIDField(read_only=True)
    content_type_id = serializers.UUIDField()
    status = serializers.CharField(read_only=True)
    revisions = ContentRevisionSerializer(many=True, read_only=True)
    published_revision = ContentRevisionSerializer(read_only=True, allow_null=True)
