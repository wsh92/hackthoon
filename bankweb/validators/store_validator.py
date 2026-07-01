"""Validation logic for store-related operations."""

from __future__ import annotations

from typing import List

from bankweb.models.store import BuyProductReq, StoreItem


class StoreValidator:
    """Validates store item and purchase data."""

    MAX_NAME_LENGTH = 200
    MAX_DESCRIPTION_LENGTH = 2000
    MAX_INSTALLMENTS = 60

    @classmethod
    def validate_store_item(cls, item: StoreItem) -> List[str]:
        errors: List[str] = []

        if not item.name or not item.name.strip():
            errors.append("Item name is required.")
        elif len(item.name) > cls.MAX_NAME_LENGTH:
            errors.append(
                f"Item name must be at most {cls.MAX_NAME_LENGTH} characters."
            )

        if item.description and len(item.description) > cls.MAX_DESCRIPTION_LENGTH:
            errors.append(
                f"Description must be at most {cls.MAX_DESCRIPTION_LENGTH} characters."
            )

        if item.price < 0:
            errors.append("Price cannot be negative.")

        if item.installments < 0:
            errors.append("Installments cannot be negative.")
        elif item.installments > cls.MAX_INSTALLMENTS:
            errors.append(
                f"Installments cannot exceed {cls.MAX_INSTALLMENTS}."
            )

        return errors

    @classmethod
    def validate_buy_product(cls, req: BuyProductReq) -> List[str]:
        errors: List[str] = []

        if req.id <= 0:
            errors.append("Product ID must be a positive integer.")

        if req.quantity <= 0:
            errors.append("Quantity must be a positive integer.")
        elif req.quantity > 999:
            errors.append("Quantity cannot exceed 999.")

        if req.price < 0:
            errors.append("Price cannot be negative.")

        return errors

    @classmethod
    def validate_item_id(cls, item_id: int) -> List[str]:
        errors: List[str] = []
        if item_id <= 0:
            errors.append("Item ID must be a positive integer.")
        return errors
