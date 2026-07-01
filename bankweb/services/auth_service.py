"""Authentication service for user login, registration, and recovery."""

from __future__ import annotations

import hashlib
import secrets
import uuid
from typing import Dict, List, Optional, Tuple

from bankweb.models.user import UserModel
from bankweb.validators.user_validator import UserValidator


class AuthService:
    """Handles authentication operations."""

    def __init__(self) -> None:
        self._users: Dict[str, UserModel] = {}
        self._tokens: Dict[str, str] = {}
        self._recovery_tokens: Dict[str, str] = {}

    def register(self, user: UserModel) -> Tuple[bool, List[str]]:
        errors = UserValidator.validate_registration(user)
        if errors:
            return False, errors

        if user.user_name in self._users:
            return False, ["Username already exists."]

        user.password = self._hash_password(user.password)
        user.account_number = self._generate_account_number()
        user.id = len(self._users) + 1
        self._users[user.user_name] = user
        return True, []

    def login(self, user: UserModel) -> Tuple[Optional[UserModel], List[str]]:
        errors = UserValidator.validate_login(user)
        if errors:
            return None, errors

        stored = self._users.get(user.user_name)
        if not stored:
            return None, ["Invalid username or password."]

        if stored.password != self._hash_password(user.password):
            return None, ["Invalid username or password."]

        token = secrets.token_hex(32)
        self._tokens[token] = stored.user_name
        result = UserModel(
            id=stored.id,
            user_name=stored.user_name,
            name=stored.name,
            surname=stored.surname,
            user_right=stored.user_right,
            account_number=stored.account_number,
            token=token,
        )
        return result, []

    def logout(self, token: str) -> bool:
        if token in self._tokens:
            del self._tokens[token]
            return True
        return False

    def password_recovery(self, user: UserModel) -> Tuple[bool, List[str]]:
        errors = UserValidator.validate_password_recovery(user)
        if errors:
            return False, errors

        if user.user_name not in self._users:
            return True, []

        recovery_token = secrets.token_hex(16)
        self._recovery_tokens[recovery_token] = user.user_name
        return True, []

    def recover(self, user: UserModel) -> Tuple[bool, List[str]]:
        errors = UserValidator.validate_recover(user)
        if errors:
            return False, errors

        username = self._recovery_tokens.get(user.token)
        if not username:
            return False, ["Invalid or expired recovery token."]

        stored = self._users.get(username)
        if not stored:
            return False, ["User not found."]

        stored.password = self._hash_password(user.password)
        del self._recovery_tokens[user.token]
        return True, []

    def get_user_by_token(self, token: str) -> Optional[UserModel]:
        username = self._tokens.get(token)
        if username:
            return self._users.get(username)
        return None

    def get_user_by_username(self, username: str) -> Optional[UserModel]:
        return self._users.get(username)

    @staticmethod
    def _hash_password(password: str) -> str:
        return hashlib.sha256(password.encode()).hexdigest()

    @staticmethod
    def _generate_account_number() -> str:
        return str(uuid.uuid4().int)[:12]
