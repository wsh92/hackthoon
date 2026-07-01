"""Validation logic for transaction-related operations."""

from __future__ import annotations

from typing import List

from bankweb.models.transaction import TransactionDBModel


class TransactionValidator:
    """Validates transaction data."""

    MAX_REASON_LENGTH = 500
    MAX_REFERENCE_LENGTH = 100
    MAX_TRANSACTION_AMOUNT = 1_000_000.0

    @classmethod
    def validate_create(cls, txn: TransactionDBModel) -> List[str]:
        errors: List[str] = []

        if not txn.sender_id or not txn.sender_id.strip():
            errors.append("Sender ID is required.")

        if not txn.receiver_id or not txn.receiver_id.strip():
            errors.append("Receiver ID is required.")

        if txn.sender_id and txn.receiver_id and txn.sender_id == txn.receiver_id:
            errors.append("Sender and receiver cannot be the same.")

        if txn.amount <= 0:
            errors.append("Amount must be greater than zero.")
        elif txn.amount > cls.MAX_TRANSACTION_AMOUNT:
            errors.append(
                f"Amount cannot exceed {cls.MAX_TRANSACTION_AMOUNT:,.2f}."
            )

        if txn.reason and len(txn.reason) > cls.MAX_REASON_LENGTH:
            errors.append(
                f"Reason must be at most {cls.MAX_REASON_LENGTH} characters."
            )

        if txn.reference and len(txn.reference) > cls.MAX_REFERENCE_LENGTH:
            errors.append(
                f"Reference must be at most {cls.MAX_REFERENCE_LENGTH} characters."
            )

        return errors

    @classmethod
    def validate_get(cls, transaction_id: int) -> List[str]:
        errors: List[str] = []
        if transaction_id <= 0:
            errors.append("Transaction ID must be a positive integer.")
        return errors

    @classmethod
    def validate_get_transactions(
        cls, start: int, length: int
    ) -> List[str]:
        errors: List[str] = []
        if start < 0:
            errors.append("Start must be non-negative.")
        if length <= 0:
            errors.append("Length must be a positive integer.")
        elif length > 100:
            errors.append("Length cannot exceed 100.")
        return errors
