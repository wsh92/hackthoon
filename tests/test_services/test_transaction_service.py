"""Tests for transaction service."""

import pytest
from datetime import datetime

from bankweb.models.transaction import TransactionDBModel
from bankweb.services.transaction_service import TransactionService


@pytest.fixture
def svc():
    service = TransactionService()
    service.set_balance("alice", 1000.0)
    service.set_balance("bob", 500.0)
    return service


class TestCreate:
    def test_successful_transaction(self, svc):
        txn = TransactionDBModel(sender_id="alice", receiver_id="bob", amount=100.0)
        success, errors = svc.create(txn)
        assert success is True
        assert errors == []

    def test_assigns_id(self, svc):
        txn = TransactionDBModel(sender_id="alice", receiver_id="bob", amount=50.0)
        svc.create(txn)
        assert txn.id == 1

    def test_assigns_datetime(self, svc):
        txn = TransactionDBModel(sender_id="alice", receiver_id="bob", amount=50.0)
        svc.create(txn)
        assert txn.transaction_date_time is not None

    def test_preserves_custom_datetime(self, svc):
        dt = datetime(2024, 1, 1, 12, 0)
        txn = TransactionDBModel(
            sender_id="alice", receiver_id="bob", amount=50.0,
            transaction_date_time=dt,
        )
        svc.create(txn)
        assert txn.transaction_date_time == dt

    def test_deducts_from_sender(self, svc):
        txn = TransactionDBModel(sender_id="alice", receiver_id="bob", amount=200.0)
        svc.create(txn)
        assert svc.get_balance("alice") == 800.0

    def test_adds_to_receiver(self, svc):
        txn = TransactionDBModel(sender_id="alice", receiver_id="bob", amount=200.0)
        svc.create(txn)
        assert svc.get_balance("bob") == 700.0

    def test_insufficient_funds(self, svc):
        txn = TransactionDBModel(sender_id="alice", receiver_id="bob", amount=2000.0)
        success, errors = svc.create(txn)
        assert success is False
        assert "Insufficient funds." in errors

    def test_balance_unchanged_on_failure(self, svc):
        txn = TransactionDBModel(sender_id="alice", receiver_id="bob", amount=2000.0)
        svc.create(txn)
        assert svc.get_balance("alice") == 1000.0
        assert svc.get_balance("bob") == 500.0

    def test_validation_errors(self, svc):
        txn = TransactionDBModel(sender_id="alice", receiver_id="alice", amount=100.0)
        success, errors = svc.create(txn)
        assert success is False
        assert any("same" in e.lower() for e in errors)

    def test_zero_amount(self, svc):
        txn = TransactionDBModel(sender_id="alice", receiver_id="bob", amount=0.0)
        success, errors = svc.create(txn)
        assert success is False

    def test_incremental_ids(self, svc):
        for i in range(3):
            txn = TransactionDBModel(
                sender_id="alice", receiver_id="bob", amount=10.0
            )
            svc.create(txn)
        assert svc.get(1) is not None
        assert svc.get(2) is not None
        assert svc.get(3) is not None

    def test_unknown_sender_zero_balance(self, svc):
        txn = TransactionDBModel(sender_id="unknown", receiver_id="bob", amount=10.0)
        success, errors = svc.create(txn)
        assert success is False
        assert "Insufficient funds." in errors


class TestGet:
    def test_existing_transaction(self, svc):
        txn = TransactionDBModel(sender_id="alice", receiver_id="bob", amount=50.0)
        svc.create(txn)
        result = svc.get(1)
        assert result is not None
        assert result.sender_id == "alice"

    def test_nonexistent_transaction(self, svc):
        assert svc.get(999) is None

    def test_invalid_id(self, svc):
        assert svc.get(0) is None

    def test_negative_id(self, svc):
        assert svc.get(-1) is None


class TestGetTransactions:
    def test_empty(self, svc):
        result = svc.get_transactions()
        assert result.records_total == 0
        assert result.records_filtered == 0
        assert result.data == []

    def test_pagination(self, svc):
        for i in range(5):
            txn = TransactionDBModel(
                sender_id="alice", receiver_id="bob", amount=10.0,
                reason=f"Payment {i}",
            )
            svc.create(txn)
        result = svc.get_transactions(start=0, length=2)
        assert result.records_total == 5
        assert len(result.data) == 2

    def test_pagination_offset(self, svc):
        for i in range(5):
            txn = TransactionDBModel(
                sender_id="alice", receiver_id="bob", amount=10.0
            )
            svc.create(txn)
        result = svc.get_transactions(start=3, length=10)
        assert len(result.data) == 2

    def test_search_by_reason(self, svc):
        svc.create(TransactionDBModel(
            sender_id="alice", receiver_id="bob", amount=10.0, reason="Groceries"
        ))
        svc.create(TransactionDBModel(
            sender_id="alice", receiver_id="bob", amount=20.0, reason="Rent"
        ))
        result = svc.get_transactions(search_value="grocer")
        assert result.records_filtered == 1
        assert result.data[0].reason == "Groceries"

    def test_search_by_reference(self, svc):
        svc.create(TransactionDBModel(
            sender_id="alice", receiver_id="bob", amount=10.0, reference="REF001"
        ))
        result = svc.get_transactions(search_value="ref001")
        assert result.records_filtered == 1

    def test_search_by_sender(self, svc):
        svc.create(TransactionDBModel(
            sender_id="alice", receiver_id="bob", amount=10.0
        ))
        result = svc.get_transactions(search_value="alice")
        assert result.records_filtered == 1

    def test_search_no_match(self, svc):
        svc.create(TransactionDBModel(
            sender_id="alice", receiver_id="bob", amount=10.0
        ))
        result = svc.get_transactions(search_value="zzzzz")
        assert result.records_filtered == 0


class TestGetTransactionHistory:
    def test_user_history(self, svc):
        svc.create(TransactionDBModel(
            sender_id="alice", receiver_id="bob", amount=50.0
        ))
        svc.create(TransactionDBModel(
            sender_id="bob", receiver_id="alice", amount=30.0
        ))
        history = svc.get_transaction_history("alice")
        assert len(history) == 2

    def test_no_history(self, svc):
        history = svc.get_transaction_history("charlie")
        assert history == []

    def test_only_own_transactions(self, svc):
        svc.set_balance("charlie", 500.0)
        svc.create(TransactionDBModel(
            sender_id="charlie", receiver_id="bob", amount=10.0
        ))
        svc.create(TransactionDBModel(
            sender_id="alice", receiver_id="bob", amount=20.0
        ))
        history = svc.get_transaction_history("charlie")
        assert len(history) == 1


class TestBalance:
    def test_set_and_get(self, svc):
        svc.set_balance("new_user", 750.0)
        assert svc.get_balance("new_user") == 750.0

    def test_default_balance(self, svc):
        assert svc.get_balance("unknown") == 0.0

    def test_update_balance(self, svc):
        svc.set_balance("alice", 2000.0)
        assert svc.get_balance("alice") == 2000.0
