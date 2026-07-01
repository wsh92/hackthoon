"""Tests for transaction validation logic."""

import pytest

from bankweb.models.transaction import TransactionDBModel
from bankweb.validators.transaction_validator import TransactionValidator


class TestValidateCreate:
    def test_valid_transaction(self):
        txn = TransactionDBModel(
            sender_id="user1", receiver_id="user2", amount=100.0
        )
        errors = TransactionValidator.validate_create(txn)
        assert errors == []

    def test_missing_sender(self):
        txn = TransactionDBModel(receiver_id="user2", amount=100.0)
        errors = TransactionValidator.validate_create(txn)
        assert "Sender ID is required." in errors

    def test_empty_sender(self):
        txn = TransactionDBModel(sender_id="  ", receiver_id="user2", amount=100.0)
        errors = TransactionValidator.validate_create(txn)
        assert "Sender ID is required." in errors

    def test_missing_receiver(self):
        txn = TransactionDBModel(sender_id="user1", amount=100.0)
        errors = TransactionValidator.validate_create(txn)
        assert "Receiver ID is required." in errors

    def test_empty_receiver(self):
        txn = TransactionDBModel(sender_id="user1", receiver_id="  ", amount=100.0)
        errors = TransactionValidator.validate_create(txn)
        assert "Receiver ID is required." in errors

    def test_same_sender_receiver(self):
        txn = TransactionDBModel(
            sender_id="user1", receiver_id="user1", amount=100.0
        )
        errors = TransactionValidator.validate_create(txn)
        assert "Sender and receiver cannot be the same." in errors

    def test_zero_amount(self):
        txn = TransactionDBModel(
            sender_id="user1", receiver_id="user2", amount=0.0
        )
        errors = TransactionValidator.validate_create(txn)
        assert "Amount must be greater than zero." in errors

    def test_negative_amount(self):
        txn = TransactionDBModel(
            sender_id="user1", receiver_id="user2", amount=-50.0
        )
        errors = TransactionValidator.validate_create(txn)
        assert "Amount must be greater than zero." in errors

    def test_exceed_max_amount(self):
        txn = TransactionDBModel(
            sender_id="user1", receiver_id="user2", amount=1_000_001.0
        )
        errors = TransactionValidator.validate_create(txn)
        assert any("cannot exceed" in e for e in errors)

    def test_exact_max_amount(self):
        txn = TransactionDBModel(
            sender_id="user1", receiver_id="user2", amount=1_000_000.0
        )
        errors = TransactionValidator.validate_create(txn)
        assert errors == []

    def test_long_reason(self):
        txn = TransactionDBModel(
            sender_id="user1", receiver_id="user2", amount=10.0,
            reason="x" * 501,
        )
        errors = TransactionValidator.validate_create(txn)
        assert any("Reason" in e for e in errors)

    def test_valid_reason(self):
        txn = TransactionDBModel(
            sender_id="user1", receiver_id="user2", amount=10.0,
            reason="x" * 500,
        )
        errors = TransactionValidator.validate_create(txn)
        assert errors == []

    def test_long_reference(self):
        txn = TransactionDBModel(
            sender_id="user1", receiver_id="user2", amount=10.0,
            reference="R" * 101,
        )
        errors = TransactionValidator.validate_create(txn)
        assert any("Reference" in e for e in errors)

    def test_valid_reference(self):
        txn = TransactionDBModel(
            sender_id="user1", receiver_id="user2", amount=10.0,
            reference="R" * 100,
        )
        errors = TransactionValidator.validate_create(txn)
        assert errors == []


class TestValidateGet:
    def test_valid_id(self):
        errors = TransactionValidator.validate_get(1)
        assert errors == []

    def test_zero_id(self):
        errors = TransactionValidator.validate_get(0)
        assert "Transaction ID must be a positive integer." in errors

    def test_negative_id(self):
        errors = TransactionValidator.validate_get(-1)
        assert "Transaction ID must be a positive integer." in errors


class TestValidateGetTransactions:
    def test_valid_params(self):
        errors = TransactionValidator.validate_get_transactions(0, 10)
        assert errors == []

    def test_negative_start(self):
        errors = TransactionValidator.validate_get_transactions(-1, 10)
        assert "Start must be non-negative." in errors

    def test_zero_length(self):
        errors = TransactionValidator.validate_get_transactions(0, 0)
        assert "Length must be a positive integer." in errors

    def test_negative_length(self):
        errors = TransactionValidator.validate_get_transactions(0, -5)
        assert "Length must be a positive integer." in errors

    def test_exceed_max_length(self):
        errors = TransactionValidator.validate_get_transactions(0, 101)
        assert "Length cannot exceed 100." in errors

    def test_boundary_length(self):
        errors = TransactionValidator.validate_get_transactions(0, 100)
        assert errors == []
