"""
Interface Layer - Views
"""
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.conf import settings
from .serializers import *
from ..usecases import *
from ..infrastructure import *
from ..domain import SlugService, ContentValidationService

def get_auth_usecase(): return AuthenticationUseCase(DjangoUserRepository(), DjangoRoleRepository(), settings.SECRET_KEY)
def get_ct_usecase(): return ContentTypeUseCase(DjangoContentTypeRepository(), SlugService(DjangoContentTypeRepository()))
def get_content_usecase(): return ContentManagementUseCase(DjangoContentItemRepository(), DjangoContentTypeRepository(), ContentValidationService())

class LoginView(APIView):
    permission_classes = [AllowAny]
    def post(self, request):
        try:
            res = get_auth_usecase().login(LoginInput(email=request.data['email'], password=request.data['password']))
            return Response({'token': res.token, 'user': {'id': str(res.user.id), 'email': res.user.email}})
        except Exception as e: return Response({'error': str(e)}, status=401)

class ContentTypeListView(APIView):
    def get(self, request):
        res = get_ct_usecase().get_by_project(request.query_params['project_id'])
        return Response(ContentTypeSerializer(res, many=True).data)
    def post(self, request):
        fields = [FieldDefinitionInput(**f) for f in request.data.get('fields', [])]
        res = get_ct_usecase().create(CreateContentTypeInput(project_id=request.data['project_id'], name=request.data['name'], slug=request.data.get('slug'), is_singleton=request.data.get('is_singleton', False), fields=fields))
        return Response(ContentTypeSerializer(res).data, status=201)

class ContentItemListView(APIView):
    def get(self, request):
        items, total = get_content_usecase().list_by_content_type(request.query_params['content_type_id'])
        return Response({'items': ContentItemSerializer(items, many=True).data, 'total': total})
    def post(self, request):
        res = get_content_usecase().create(CreateContentInput(content_type_id=request.data['content_type_id'], data=request.data['data']), user=request.user)
        return Response(ContentItemSerializer(res).data, status=201)
