"""Store-related data models."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class StoreItem:
    """Represents an item available in the store."""

    id: int = 0
    name: Optional[str] = None
    description: Optional[str] = None
    price: float = 0.0
    installments: int = 0

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "price": self.price,
            "installments": self.installments,
        }

    @classmethod
    def from_dict(cls, data: dict) -> StoreItem:
        return cls(
            id=data.get("id", 0),
            name=data.get("name"),
            description=data.get("description"),
            price=data.get("price", 0.0),
            installments=data.get("installments", 0),
        )

    @property
    def installment_amount(self) -> float:
        if self.installments <= 0:
            return self.price
        return round(self.price / self.installments, 2)


@dataclass
class BuyProductReq:
    """Request model for purchasing a product."""

    id: int = 0
    quantity: int = 0
    price: float = 0.0

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "quantity": self.quantity,
            "price": self.price,
        }

    @classmethod
    def from_dict(cls, data: dict) -> BuyProductReq:
        return cls(
            id=data.get("id", 0),
            quantity=data.get("quantity", 0),
            price=data.get("price", 0.0),
        )

    @property
    def total_cost(self) -> float:
        return round(self.price * self.quantity, 2)


@dataclass
class PurchaseHistoryItemResp:
    """Response model for purchase history items."""

    purchase_time: Optional[datetime] = None
    name: Optional[str] = None
    description: Optional[str] = None
    quantity: int = 0
    price: float = 0.0
    user_name: Optional[str] = None

    def to_dict(self) -> dict:
        return {
            "purchaseTime": (
                self.purchase_time.isoformat() if self.purchase_time else None
            ),
            "name": self.name,
            "description": self.description,
            "quantity": self.quantity,
            "price": self.price,
            "userName": self.user_name,
        }

    @classmethod
    def from_dict(cls, data: dict) -> PurchaseHistoryItemResp:
        pt = data.get("purchaseTime")
        if isinstance(pt, str):
            pt = datetime.fromisoformat(pt)
        return cls(
            purchase_time=pt,
            name=data.get("name"),
            description=data.get("description"),
            quantity=data.get("quantity", 0),
            price=data.get("price", 0.0),
            user_name=data.get("userName"),
        )

    @property
    def total_cost(self) -> float:
        return round(self.price * self.quantity, 2)
