from rest_framework.authentication import BaseAuthentication
from rest_framework.exceptions import AuthenticationFailed
import jwt
from django.conf import settings
import uuid
from ..infrastructure import DjangoUserRepository

class JWTAuthentication(BaseAuthentication):
    def authenticate(self, request):
        auth = request.headers.get('Authorization')
        if not auth or not auth.startswith('Bearer '): return None
        try:
            payload = jwt.decode(auth.split(' ')[1], settings.SECRET_KEY, algorithms=['HS256'])
            user = DjangoUserRepository().find_by_id(uuid.UUID(payload['user_id']))
            if not user: raise AuthenticationFailed('User not found')
            return (user, None)
        except: raise AuthenticationFailed('Invalid token')
