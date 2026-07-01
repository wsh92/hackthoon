"""User service for managing user profiles and balances."""

from __future__ import annotations

from typing import Dict, List, Optional, Tuple

from bankweb.models.user import (
    AccountBalanceResp,
    AdminUserInfoResp,
    NewImageModel,
    UserModel,
)
from bankweb.validators.user_validator import UserValidator


class UserService:
    """Handles user profile operations."""

    def __init__(self) -> None:
        self._profile_images: Dict[str, str] = {}
        self._balances: Dict[str, float] = {}
        self._users: Dict[str, UserModel] = {}

    def add_user(self, user: UserModel) -> None:
        if user.user_name:
            self._users[user.user_name] = user

    def get_profile_image(self, username: str) -> Optional[str]:
        return self._profile_images.get(username)

    def set_profile_image(
        self, image: NewImageModel
    ) -> Tuple[bool, List[str]]:
        errors = UserValidator.validate_profile_image(image)
        if errors:
            return False, errors

        self._profile_images[image.username] = image.image_url
        return True, []

    def get_available_funds(self, username: str) -> AccountBalanceResp:
        balance = self._balances.get(username, 0.0)
        return AccountBalanceResp(balance=balance)

    def set_balance(self, username: str, balance: float) -> None:
        self._balances[username] = balance

    def get_all_users(self) -> List[AdminUserInfoResp]:
        return [
            AdminUserInfoResp(
                name=u.name,
                surname=u.surname,
                username=u.user_name,
                role=u.user_right,
            )
            for u in self._users.values()
        ]
