"""Validation logic for user-related operations."""

from __future__ import annotations

import re
from typing import List, Optional

from bankweb.models.user import NewImageModel, UserModel


class UserValidator:
    """Validates user model data."""

    MIN_USERNAME_LENGTH = 3
    MAX_USERNAME_LENGTH = 50
    MIN_PASSWORD_LENGTH = 8
    MAX_PASSWORD_LENGTH = 128
    ALLOWED_IMAGE_EXTENSIONS = (".jpg", ".jpeg", ".png", ".gif", ".webp")

    @classmethod
    def validate_login(cls, user: UserModel) -> List[str]:
        errors: List[str] = []
        if not user.user_name or not user.user_name.strip():
            errors.append("Username is required.")
        if not user.password or not user.password.strip():
            errors.append("Password is required.")
        return errors

    @classmethod
    def validate_registration(cls, user: UserModel) -> List[str]:
        errors: List[str] = []

        if not user.user_name or not user.user_name.strip():
            errors.append("Username is required.")
        elif len(user.user_name) < cls.MIN_USERNAME_LENGTH:
            errors.append(
                f"Username must be at least {cls.MIN_USERNAME_LENGTH} characters."
            )
        elif len(user.user_name) > cls.MAX_USERNAME_LENGTH:
            errors.append(
                f"Username must be at most {cls.MAX_USERNAME_LENGTH} characters."
            )
        elif not re.match(r"^[a-zA-Z0-9_]+$", user.user_name):
            errors.append(
                "Username may only contain letters, digits, and underscores."
            )

        errors.extend(cls._validate_password(user.password))

        if not user.name or not user.name.strip():
            errors.append("Name is required.")

        if not user.surname or not user.surname.strip():
            errors.append("Surname is required.")

        return errors

    @classmethod
    def validate_password_recovery(cls, user: UserModel) -> List[str]:
        errors: List[str] = []
        if not user.user_name or not user.user_name.strip():
            errors.append("Username is required for password recovery.")
        return errors

    @classmethod
    def validate_recover(cls, user: UserModel) -> List[str]:
        errors: List[str] = []
        if not user.token or not user.token.strip():
            errors.append("Recovery token is required.")
        errors.extend(cls._validate_password(user.password))
        return errors

    @classmethod
    def validate_contact_us(cls, user: UserModel) -> List[str]:
        errors: List[str] = []
        if not user.name or not user.name.strip():
            errors.append("Name is required.")
        if not user.user_name or not user.user_name.strip():
            errors.append("Email/username is required.")
        if not user.site_action or not user.site_action.strip():
            errors.append("Message is required.")
        return errors

    @classmethod
    def validate_profile_image(cls, image: NewImageModel) -> List[str]:
        errors: List[str] = []
        if not image.username or not image.username.strip():
            errors.append("Username is required.")
        if not image.image_url or not image.image_url.strip():
            errors.append("Image URL is required.")
        elif not any(
            image.image_url.lower().endswith(ext)
            for ext in cls.ALLOWED_IMAGE_EXTENSIONS
        ):
            errors.append(
                f"Image must be one of: {', '.join(cls.ALLOWED_IMAGE_EXTENSIONS)}."
            )
        return errors

    @classmethod
    def _validate_password(cls, password: Optional[str]) -> List[str]:
        errors: List[str] = []
        if not password or not password.strip():
            errors.append("Password is required.")
        elif len(password) < cls.MIN_PASSWORD_LENGTH:
            errors.append(
                f"Password must be at least {cls.MIN_PASSWORD_LENGTH} characters."
            )
        elif len(password) > cls.MAX_PASSWORD_LENGTH:
            errors.append(
                f"Password must be at most {cls.MAX_PASSWORD_LENGTH} characters."
            )
        elif not re.search(r"[A-Z]", password):
            errors.append("Password must contain at least one uppercase letter.")
        elif not re.search(r"[a-z]", password):
            errors.append("Password must contain at least one lowercase letter.")
        elif not re.search(r"[0-9]", password):
            errors.append("Password must contain at least one digit.")
        return errors
