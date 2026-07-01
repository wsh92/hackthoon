"""Store service for managing store items and purchases."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Dict, List, Optional, Tuple

from bankweb.models.store import BuyProductReq, PurchaseHistoryItemResp, StoreItem
from bankweb.validators.store_validator import StoreValidator


class StoreService:
    """Handles store operations."""

    def __init__(self) -> None:
        self._items: Dict[int, StoreItem] = {}
        self._next_id: int = 1
        self._purchases: List[PurchaseHistoryItemResp] = []
        self._balances: Dict[str, float] = {}

    def set_balance(self, user_id: str, balance: float) -> None:
        self._balances[user_id] = balance

    def get_balance(self, user_id: str) -> float:
        return self._balances.get(user_id, 0.0)

    def create_item(self, item: StoreItem) -> Tuple[bool, List[str]]:
        errors = StoreValidator.validate_store_item(item)
        if errors:
            return False, errors

        item.id = self._next_id
        self._next_id += 1
        self._items[item.id] = item
        return True, []

    def get_item(self, item_id: int) -> Optional[StoreItem]:
        errors = StoreValidator.validate_item_id(item_id)
        if errors:
            return None
        return self._items.get(item_id)

    def get_all_items(self) -> List[StoreItem]:
        return list(self._items.values())

    def edit_item(
        self, item_id: int, item: StoreItem
    ) -> Tuple[bool, List[str]]:
        errors = StoreValidator.validate_item_id(item_id)
        if errors:
            return False, errors

        if item_id not in self._items:
            return False, ["Item not found."]

        errors = StoreValidator.validate_store_item(item)
        if errors:
            return False, errors

        item.id = item_id
        self._items[item_id] = item
        return True, []

    def delete_item(self, item: StoreItem) -> Tuple[bool, List[str]]:
        if item.id not in self._items:
            return False, ["Item not found."]
        del self._items[item.id]
        return True, []

    def buy_product(
        self, req: BuyProductReq, user_name: str
    ) -> Tuple[bool, List[str]]:
        errors = StoreValidator.validate_buy_product(req)
        if errors:
            return False, errors

        item = self._items.get(req.id)
        if not item:
            return False, ["Product not found."]

        total_cost = req.price * req.quantity
        balance = self.get_balance(user_name)
        if balance < total_cost:
            return False, ["Insufficient funds."]

        self._balances[user_name] = balance - total_cost

        purchase = PurchaseHistoryItemResp(
            purchase_time=datetime.now(timezone.utc),
            name=item.name,
            description=item.description,
            quantity=req.quantity,
            price=req.price,
            user_name=user_name,
        )
        self._purchases.append(purchase)
        return True, []

    def get_purchase_history(
        self, user_name: Optional[str] = None
    ) -> List[PurchaseHistoryItemResp]:
        if user_name:
            return [p for p in self._purchases if p.user_name == user_name]
        return list(self._purchases)

    def get_all_purchases(self) -> List[List[PurchaseHistoryItemResp]]:
        grouped: Dict[str, List[PurchaseHistoryItemResp]] = {}
        for p in self._purchases:
            key = p.user_name or ""
            grouped.setdefault(key, []).append(p)
        return list(grouped.values())
