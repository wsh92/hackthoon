"""Transaction-related data models."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import List, Optional


@dataclass
class TransactionDBModel:
    """Database model for a transaction."""

    id: int = 0
    sender_id: Optional[str] = None
    receiver_id: Optional[str] = None
    transaction_date_time: Optional[datetime] = None
    reason: Optional[str] = None
    amount: float = 0.0
    reference: Optional[str] = None

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "senderId": self.sender_id,
            "receiverId": self.receiver_id,
            "transactionDateTime": (
                self.transaction_date_time.isoformat()
                if self.transaction_date_time
                else None
            ),
            "reason": self.reason,
            "amount": self.amount,
            "reference": self.reference,
        }

    @classmethod
    def from_dict(cls, data: dict) -> TransactionDBModel:
        dt = data.get("transactionDateTime")
        if isinstance(dt, str):
            dt = datetime.fromisoformat(dt)
        return cls(
            id=data.get("id", 0),
            sender_id=data.get("senderId"),
            receiver_id=data.get("receiverId"),
            transaction_date_time=dt,
            reason=data.get("reason"),
            amount=data.get("amount", 0.0),
            reference=data.get("reference"),
        )


@dataclass
class TransactionResp:
    """Response model for transaction data."""

    id: int = 0
    sender_id: Optional[str] = None
    receiver_id: Optional[str] = None
    date_time: Optional[str] = None
    reason: Optional[str] = None
    amount: float = 0.0
    reference: Optional[str] = None
    sender_name: Optional[str] = None
    sender_surname: Optional[str] = None
    receiver_name: Optional[str] = None
    receiver_surname: Optional[str] = None

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "senderId": self.sender_id,
            "receiverId": self.receiver_id,
            "dateTime": self.date_time,
            "reason": self.reason,
            "amount": self.amount,
            "reference": self.reference,
            "senderName": self.sender_name,
            "senderSurname": self.sender_surname,
            "receiverName": self.receiver_name,
            "receiverSurname": self.receiver_surname,
        }

    @classmethod
    def from_dict(cls, data: dict) -> TransactionResp:
        return cls(
            id=data.get("id", 0),
            sender_id=data.get("senderId"),
            receiver_id=data.get("receiverId"),
            date_time=data.get("dateTime"),
            reason=data.get("reason"),
            amount=data.get("amount", 0.0),
            reference=data.get("reference"),
            sender_name=data.get("senderName"),
            sender_surname=data.get("senderSurname"),
            receiver_name=data.get("receiverName"),
            receiver_surname=data.get("receiverSurname"),
        )

    @property
    def sender_full_name(self) -> str:
        parts = [p for p in (self.sender_name, self.sender_surname) if p]
        return " ".join(parts)

    @property
    def receiver_full_name(self) -> str:
        parts = [p for p in (self.receiver_name, self.receiver_surname) if p]
        return " ".join(parts)


@dataclass
class TransactionRespDataTableResp:
    """Paginated response for transaction listings."""

    records_total: int = 0
    records_filtered: int = 0
    data: Optional[List[TransactionResp]] = None

    def to_dict(self) -> dict:
        return {
            "recordsTotal": self.records_total,
            "recordsFiltered": self.records_filtered,
            "data": [t.to_dict() for t in self.data] if self.data else None,
        }

    @classmethod
    def from_dict(cls, data: dict) -> TransactionRespDataTableResp:
        items = data.get("data")
        parsed_items = (
            [TransactionResp.from_dict(i) for i in items] if items else None
        )
        return cls(
            records_total=data.get("recordsTotal", 0),
            records_filtered=data.get("recordsFiltered", 0),
            data=parsed_items,
        )


@dataclass
class AdminUserInfoRespDataTableResp:
    """Paginated response for admin user info listings."""

    records_total: int = 0
    records_filtered: int = 0
    data: Optional[list] = None

    def to_dict(self) -> dict:
        from bankweb.models.user import AdminUserInfoResp

        return {
            "recordsTotal": self.records_total,
            "recordsFiltered": self.records_filtered,
            "data": [u.to_dict() for u in self.data] if self.data else None,
        }

    @classmethod
    def from_dict(cls, data: dict) -> AdminUserInfoRespDataTableResp:
        from bankweb.models.user import AdminUserInfoResp

        items = data.get("data")
        parsed_items = (
            [AdminUserInfoResp.from_dict(i) for i in items] if items else None
        )
        return cls(
            records_total=data.get("recordsTotal", 0),
            records_filtered=data.get("recordsFiltered", 0),
            data=parsed_items,
        )
