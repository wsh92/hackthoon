"""User-related data models."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Optional


@dataclass
class UserModel:
    """Represents a user in the banking system."""

    id: int = 0
    user_name: Optional[str] = None
    password: Optional[str] = None
    name: Optional[str] = None
    surname: Optional[str] = None
    user_right: int = 0
    account_number: Optional[str] = None
    cookie: Optional[str] = None
    status: Optional[str] = None
    site_action: Optional[str] = None
    token: Optional[str] = None

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "userName": self.user_name,
            "password": self.password,
            "name": self.name,
            "surname": self.surname,
            "userRight": self.user_right,
            "accountNumber": self.account_number,
            "cookie": self.cookie,
            "status": self.status,
            "siteAction": self.site_action,
            "token": self.token,
        }

    @classmethod
    def from_dict(cls, data: dict) -> UserModel:
        return cls(
            id=data.get("id", 0),
            user_name=data.get("userName"),
            password=data.get("password"),
            name=data.get("name"),
            surname=data.get("surname"),
            user_right=data.get("userRight", 0),
            account_number=data.get("accountNumber"),
            cookie=data.get("cookie"),
            status=data.get("status"),
            site_action=data.get("siteAction"),
            token=data.get("token"),
        )

    @property
    def full_name(self) -> str:
        parts = [p for p in (self.name, self.surname) if p]
        return " ".join(parts)

    @property
    def is_admin(self) -> bool:
        return self.user_right == 1


@dataclass
class NewImageModel:
    """Model for updating a user's profile image."""

    username: Optional[str] = None
    image_url: Optional[str] = None

    def to_dict(self) -> dict:
        return {
            "username": self.username,
            "imageUrl": self.image_url,
        }

    @classmethod
    def from_dict(cls, data: dict) -> NewImageModel:
        return cls(
            username=data.get("username"),
            image_url=data.get("imageUrl"),
        )


@dataclass
class AccountBalanceResp:
    """Response model for account balance queries."""

    balance: float = 0.0

    def to_dict(self) -> dict:
        return {"balance": self.balance}

    @classmethod
    def from_dict(cls, data: dict) -> AccountBalanceResp:
        return cls(balance=data.get("balance", 0.0))


@dataclass
class AdminUserInfoResp:
    """Response model for admin user info queries."""

    name: Optional[str] = None
    surname: Optional[str] = None
    username: Optional[str] = None
    role: int = 0

    def to_dict(self) -> dict:
        return {
            "name": self.name,
            "surname": self.surname,
            "username": self.username,
            "role": self.role,
        }

    @classmethod
    def from_dict(cls, data: dict) -> AdminUserInfoResp:
        return cls(
            name=data.get("name"),
            surname=data.get("surname"),
            username=data.get("username"),
            role=data.get("role", 0),
        )

    @property
    def is_admin(self) -> bool:
        return self.role == 1
