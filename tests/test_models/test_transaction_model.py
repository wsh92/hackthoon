"""Tests for transaction-related data models."""

import pytest
from datetime import datetime

from bankweb.models.transaction import (
    AdminUserInfoRespDataTableResp,
    TransactionDBModel,
    TransactionResp,
    TransactionRespDataTableResp,
)
from bankweb.models.user import AdminUserInfoResp


class TestTransactionDBModel:
    def test_default_values(self):
        txn = TransactionDBModel()
        assert txn.id == 0
        assert txn.sender_id is None
        assert txn.receiver_id is None
        assert txn.transaction_date_time is None
        assert txn.reason is None
        assert txn.amount == 0.0
        assert txn.reference is None

    def test_creation_with_values(self):
        dt = datetime(2024, 1, 15, 10, 30)
        txn = TransactionDBModel(
            id=1,
            sender_id="user1",
            receiver_id="user2",
            transaction_date_time=dt,
            reason="Payment",
            amount=100.50,
            reference="REF001",
        )
        assert txn.id == 1
        assert txn.sender_id == "user1"
        assert txn.amount == 100.50

    def test_to_dict(self):
        dt = datetime(2024, 6, 15, 12, 0, 0)
        txn = TransactionDBModel(
            id=1,
            sender_id="s1",
            receiver_id="r1",
            transaction_date_time=dt,
            amount=50.0,
        )
        d = txn.to_dict()
        assert d["id"] == 1
        assert d["senderId"] == "s1"
        assert d["receiverId"] == "r1"
        assert d["transactionDateTime"] == "2024-06-15T12:00:00"
        assert d["amount"] == 50.0

    def test_to_dict_none_datetime(self):
        txn = TransactionDBModel(sender_id="s1")
        d = txn.to_dict()
        assert d["transactionDateTime"] is None

    def test_from_dict(self):
        data = {
            "id": 3,
            "senderId": "alice",
            "receiverId": "bob",
            "transactionDateTime": "2024-01-01T00:00:00",
            "reason": "Gift",
            "amount": 25.0,
            "reference": "GIFT001",
        }
        txn = TransactionDBModel.from_dict(data)
        assert txn.id == 3
        assert txn.sender_id == "alice"
        assert txn.receiver_id == "bob"
        assert txn.transaction_date_time == datetime(2024, 1, 1, 0, 0, 0)
        assert txn.reason == "Gift"
        assert txn.amount == 25.0

    def test_from_dict_datetime_object(self):
        dt = datetime(2024, 3, 1, 8, 0)
        data = {"transactionDateTime": dt}
        txn = TransactionDBModel.from_dict(data)
        assert txn.transaction_date_time == dt

    def test_from_dict_missing_keys(self):
        txn = TransactionDBModel.from_dict({})
        assert txn.id == 0
        assert txn.amount == 0.0

    def test_roundtrip(self):
        dt = datetime(2024, 5, 20, 14, 30)
        original = TransactionDBModel(
            id=7, sender_id="a", receiver_id="b",
            transaction_date_time=dt, amount=999.99
        )
        restored = TransactionDBModel.from_dict(original.to_dict())
        assert restored.id == original.id
        assert restored.sender_id == original.sender_id
        assert restored.amount == original.amount


class TestTransactionResp:
    def test_default_values(self):
        resp = TransactionResp()
        assert resp.id == 0
        assert resp.amount == 0.0
        assert resp.sender_name is None

    def test_creation_with_values(self):
        resp = TransactionResp(
            id=1,
            sender_id="u1",
            receiver_id="u2",
            amount=100.0,
            sender_name="Alice",
            sender_surname="Smith",
            receiver_name="Bob",
            receiver_surname="Jones",
        )
        assert resp.sender_name == "Alice"
        assert resp.receiver_name == "Bob"

    def test_to_dict(self):
        resp = TransactionResp(id=1, amount=50.0, sender_name="X", receiver_name="Y")
        d = resp.to_dict()
        assert d["id"] == 1
        assert d["amount"] == 50.0
        assert d["senderName"] == "X"
        assert d["receiverName"] == "Y"

    def test_from_dict(self):
        data = {
            "id": 2,
            "senderId": "s",
            "receiverId": "r",
            "amount": 75.0,
            "senderName": "S",
            "senderSurname": "SS",
            "receiverName": "R",
            "receiverSurname": "RS",
        }
        resp = TransactionResp.from_dict(data)
        assert resp.id == 2
        assert resp.sender_name == "S"
        assert resp.receiver_surname == "RS"

    def test_sender_full_name(self):
        resp = TransactionResp(sender_name="John", sender_surname="Doe")
        assert resp.sender_full_name == "John Doe"

    def test_sender_full_name_partial(self):
        resp = TransactionResp(sender_name="John")
        assert resp.sender_full_name == "John"

    def test_sender_full_name_empty(self):
        resp = TransactionResp()
        assert resp.sender_full_name == ""

    def test_receiver_full_name(self):
        resp = TransactionResp(receiver_name="Jane", receiver_surname="Smith")
        assert resp.receiver_full_name == "Jane Smith"

    def test_receiver_full_name_empty(self):
        resp = TransactionResp()
        assert resp.receiver_full_name == ""

    def test_roundtrip(self):
        original = TransactionResp(id=5, amount=200.0, sender_name="A")
        restored = TransactionResp.from_dict(original.to_dict())
        assert restored.id == original.id
        assert restored.amount == original.amount


class TestTransactionRespDataTableResp:
    def test_default_values(self):
        dt = TransactionRespDataTableResp()
        assert dt.records_total == 0
        assert dt.records_filtered == 0
        assert dt.data is None

    def test_with_data(self):
        items = [TransactionResp(id=1, amount=10.0), TransactionResp(id=2, amount=20.0)]
        dt = TransactionRespDataTableResp(
            records_total=2, records_filtered=2, data=items
        )
        assert dt.records_total == 2
        assert len(dt.data) == 2

    def test_to_dict(self):
        items = [TransactionResp(id=1, amount=10.0)]
        dt = TransactionRespDataTableResp(
            records_total=1, records_filtered=1, data=items
        )
        d = dt.to_dict()
        assert d["recordsTotal"] == 1
        assert len(d["data"]) == 1
        assert d["data"][0]["id"] == 1

    def test_to_dict_none_data(self):
        dt = TransactionRespDataTableResp()
        d = dt.to_dict()
        assert d["data"] is None

    def test_from_dict(self):
        data = {
            "recordsTotal": 5,
            "recordsFiltered": 3,
            "data": [{"id": 1, "amount": 100.0}, {"id": 2, "amount": 200.0}],
        }
        dt = TransactionRespDataTableResp.from_dict(data)
        assert dt.records_total == 5
        assert dt.records_filtered == 3
        assert len(dt.data) == 2

    def test_from_dict_none_data(self):
        dt = TransactionRespDataTableResp.from_dict({"recordsTotal": 0})
        assert dt.data is None

    def test_roundtrip(self):
        items = [TransactionResp(id=1, amount=50.0)]
        original = TransactionRespDataTableResp(
            records_total=1, records_filtered=1, data=items
        )
        restored = TransactionRespDataTableResp.from_dict(original.to_dict())
        assert restored.records_total == original.records_total
        assert len(restored.data) == 1


class TestAdminUserInfoRespDataTableResp:
    def test_default_values(self):
        dt = AdminUserInfoRespDataTableResp()
        assert dt.records_total == 0
        assert dt.data is None

    def test_with_data(self):
        users = [AdminUserInfoResp(name="A", username="a")]
        dt = AdminUserInfoRespDataTableResp(
            records_total=1, records_filtered=1, data=users
        )
        assert len(dt.data) == 1

    def test_to_dict(self):
        users = [AdminUserInfoResp(name="X", username="x", role=1)]
        dt = AdminUserInfoRespDataTableResp(
            records_total=1, records_filtered=1, data=users
        )
        d = dt.to_dict()
        assert d["recordsTotal"] == 1
        assert d["data"][0]["name"] == "X"

    def test_to_dict_none_data(self):
        dt = AdminUserInfoRespDataTableResp()
        d = dt.to_dict()
        assert d["data"] is None

    def test_from_dict(self):
        data = {
            "recordsTotal": 2,
            "recordsFiltered": 2,
            "data": [
                {"name": "A", "surname": "B", "username": "ab", "role": 0},
                {"name": "C", "surname": "D", "username": "cd", "role": 1},
            ],
        }
        dt = AdminUserInfoRespDataTableResp.from_dict(data)
        assert dt.records_total == 2
        assert len(dt.data) == 2
        assert dt.data[1].role == 1

    def test_roundtrip(self):
        users = [AdminUserInfoResp(name="T", username="t")]
        original = AdminUserInfoRespDataTableResp(
            records_total=1, records_filtered=1, data=users
        )
        restored = AdminUserInfoRespDataTableResp.from_dict(original.to_dict())
        assert restored.records_total == 1
        assert len(restored.data) == 1
