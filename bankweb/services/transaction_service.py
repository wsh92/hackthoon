"""Transaction service for creating and querying transactions."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Dict, List, Optional, Tuple

from bankweb.models.transaction import (
    TransactionDBModel,
    TransactionResp,
    TransactionRespDataTableResp,
)
from bankweb.models.user import UserModel
from bankweb.validators.transaction_validator import TransactionValidator


class TransactionService:
    """Handles transaction operations."""

    def __init__(self) -> None:
        self._transactions: Dict[int, TransactionDBModel] = {}
        self._next_id: int = 1
        self._balances: Dict[str, float] = {}

    def set_balance(self, user_id: str, balance: float) -> None:
        self._balances[user_id] = balance

    def get_balance(self, user_id: str) -> float:
        return self._balances.get(user_id, 0.0)

    def create(
        self, txn: TransactionDBModel
    ) -> Tuple[bool, List[str]]:
        errors = TransactionValidator.validate_create(txn)
        if errors:
            return False, errors

        sender_balance = self.get_balance(txn.sender_id)
        if sender_balance < txn.amount:
            return False, ["Insufficient funds."]

        txn.id = self._next_id
        self._next_id += 1
        txn.transaction_date_time = txn.transaction_date_time or datetime.now(timezone.utc)

        self._balances[txn.sender_id] = sender_balance - txn.amount
        receiver_balance = self.get_balance(txn.receiver_id)
        self._balances[txn.receiver_id] = receiver_balance + txn.amount

        self._transactions[txn.id] = txn
        return True, []

    def get(self, transaction_id: int) -> Optional[TransactionDBModel]:
        errors = TransactionValidator.validate_get(transaction_id)
        if errors:
            return None
        return self._transactions.get(transaction_id)

    def get_transactions(
        self,
        start: int = 0,
        length: int = 10,
        search_value: Optional[str] = None,
    ) -> TransactionRespDataTableResp:
        all_txns = list(self._transactions.values())

        if search_value:
            search_lower = search_value.lower()
            all_txns = [
                t
                for t in all_txns
                if (t.reason and search_lower in t.reason.lower())
                or (t.reference and search_lower in t.reference.lower())
                or (t.sender_id and search_lower in t.sender_id.lower())
                or (t.receiver_id and search_lower in t.receiver_id.lower())
            ]

        total = len(all_txns)
        page = all_txns[start : start + length]

        resp_items = [
            TransactionResp(
                id=t.id,
                sender_id=t.sender_id,
                receiver_id=t.receiver_id,
                date_time=(
                    t.transaction_date_time.isoformat()
                    if t.transaction_date_time
                    else None
                ),
                reason=t.reason,
                amount=t.amount,
                reference=t.reference,
            )
            for t in page
        ]

        return TransactionRespDataTableResp(
            records_total=len(self._transactions),
            records_filtered=total,
            data=resp_items,
        )

    def get_transaction_history(
        self, user_name: str
    ) -> List[TransactionResp]:
        return [
            TransactionResp(
                id=t.id,
                sender_id=t.sender_id,
                receiver_id=t.receiver_id,
                date_time=(
                    t.transaction_date_time.isoformat()
                    if t.transaction_date_time
                    else None
                ),
                reason=t.reason,
                amount=t.amount,
                reference=t.reference,
            )
            for t in self._transactions.values()
            if t.sender_id == user_name or t.receiver_id == user_name
        ]
