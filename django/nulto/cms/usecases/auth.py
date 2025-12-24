"""
Use Case Layer - Auth
"""
import uuid
import jwt
from dataclasses import dataclass
from datetime import datetime, timedelta
from typing import Optional
from ..domain import User, UserRepository, RoleRepository

@dataclass
class LoginInput: email: str; password: str
@dataclass
class LoginOutput: token: str; user: User

class AuthenticationUseCase:
    def __init__(self, user_repo: UserRepository, role_repo: RoleRepository, secret_key: str):
        self.user_repo = user_repo
        self.role_repo = role_repo
        self.secret_key = secret_key
    def login(self, input_data: LoginInput) -> LoginOutput:
        user = self.user_repo.find_by_email(input_data.email)
        if not user or not self._verify_password(input_data.password, user.password_hash):
            raise ValueError("Invalid email or password")
        token = jwt.encode({'user_id': str(user.id), 'email': user.email, 'exp': datetime.utcnow() + timedelta(hours=24)}, self.secret_key, algorithm='HS256')
        return LoginOutput(token=token, user=user)
    def _verify_password(self, password: str, hashed: str) -> bool:
        import hashlib
        return hashlib.sha256(password.encode()).hexdigest() == hashed
