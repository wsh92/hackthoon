"""Tests for store validation logic."""

import pytest

from bankweb.models.store import BuyProductReq, StoreItem
from bankweb.validators.store_validator import StoreValidator


class TestValidateStoreItem:
    def test_valid_item(self):
        item = StoreItem(name="Widget", price=10.0, installments=3)
        errors = StoreValidator.validate_store_item(item)
        assert errors == []

    def test_missing_name(self):
        item = StoreItem(price=10.0)
        errors = StoreValidator.validate_store_item(item)
        assert "Item name is required." in errors

    def test_empty_name(self):
        item = StoreItem(name="  ", price=10.0)
        errors = StoreValidator.validate_store_item(item)
        assert "Item name is required." in errors

    def test_long_name(self):
        item = StoreItem(name="x" * 201, price=10.0)
        errors = StoreValidator.validate_store_item(item)
        assert any("at most 200" in e for e in errors)

    def test_valid_name_boundary(self):
        item = StoreItem(name="x" * 200, price=10.0)
        errors = StoreValidator.validate_store_item(item)
        assert errors == []

    def test_long_description(self):
        item = StoreItem(name="Widget", description="x" * 2001, price=10.0)
        errors = StoreValidator.validate_store_item(item)
        assert any("Description" in e for e in errors)

    def test_valid_description_boundary(self):
        item = StoreItem(name="Widget", description="x" * 2000, price=10.0)
        errors = StoreValidator.validate_store_item(item)
        assert errors == []

    def test_negative_price(self):
        item = StoreItem(name="Widget", price=-1.0)
        errors = StoreValidator.validate_store_item(item)
        assert "Price cannot be negative." in errors

    def test_zero_price(self):
        item = StoreItem(name="Widget", price=0.0)
        errors = StoreValidator.validate_store_item(item)
        assert errors == []

    def test_negative_installments(self):
        item = StoreItem(name="Widget", price=10.0, installments=-1)
        errors = StoreValidator.validate_store_item(item)
        assert "Installments cannot be negative." in errors

    def test_exceed_max_installments(self):
        item = StoreItem(name="Widget", price=10.0, installments=61)
        errors = StoreValidator.validate_store_item(item)
        assert any("cannot exceed 60" in e for e in errors)

    def test_boundary_installments(self):
        item = StoreItem(name="Widget", price=10.0, installments=60)
        errors = StoreValidator.validate_store_item(item)
        assert errors == []


class TestValidateBuyProduct:
    def test_valid_request(self):
        req = BuyProductReq(id=1, quantity=2, price=25.0)
        errors = StoreValidator.validate_buy_product(req)
        assert errors == []

    def test_zero_product_id(self):
        req = BuyProductReq(id=0, quantity=2, price=25.0)
        errors = StoreValidator.validate_buy_product(req)
        assert "Product ID must be a positive integer." in errors

    def test_negative_product_id(self):
        req = BuyProductReq(id=-1, quantity=2, price=25.0)
        errors = StoreValidator.validate_buy_product(req)
        assert "Product ID must be a positive integer." in errors

    def test_zero_quantity(self):
        req = BuyProductReq(id=1, quantity=0, price=25.0)
        errors = StoreValidator.validate_buy_product(req)
        assert "Quantity must be a positive integer." in errors

    def test_negative_quantity(self):
        req = BuyProductReq(id=1, quantity=-1, price=25.0)
        errors = StoreValidator.validate_buy_product(req)
        assert "Quantity must be a positive integer." in errors

    def test_exceed_max_quantity(self):
        req = BuyProductReq(id=1, quantity=1000, price=25.0)
        errors = StoreValidator.validate_buy_product(req)
        assert "Quantity cannot exceed 999." in errors

    def test_boundary_quantity(self):
        req = BuyProductReq(id=1, quantity=999, price=25.0)
        errors = StoreValidator.validate_buy_product(req)
        assert errors == []

    def test_negative_price(self):
        req = BuyProductReq(id=1, quantity=1, price=-10.0)
        errors = StoreValidator.validate_buy_product(req)
        assert "Price cannot be negative." in errors

    def test_zero_price(self):
        req = BuyProductReq(id=1, quantity=1, price=0.0)
        errors = StoreValidator.validate_buy_product(req)
        assert errors == []


class TestValidateItemId:
    def test_valid_id(self):
        errors = StoreValidator.validate_item_id(1)
        assert errors == []

    def test_zero_id(self):
        errors = StoreValidator.validate_item_id(0)
        assert "Item ID must be a positive integer." in errors

    def test_negative_id(self):
        errors = StoreValidator.validate_item_id(-1)
        assert "Item ID must be a positive integer." in errors
