"""Tests for store-related data models."""

import pytest
from datetime import datetime

from bankweb.models.store import BuyProductReq, PurchaseHistoryItemResp, StoreItem


class TestStoreItem:
    def test_default_values(self):
        item = StoreItem()
        assert item.id == 0
        assert item.name is None
        assert item.description is None
        assert item.price == 0.0
        assert item.installments == 0

    def test_creation_with_values(self):
        item = StoreItem(id=1, name="Laptop", price=999.99, installments=12)
        assert item.name == "Laptop"
        assert item.price == 999.99
        assert item.installments == 12

    def test_to_dict(self):
        item = StoreItem(id=1, name="Phone", description="Smart phone", price=500.0)
        d = item.to_dict()
        assert d["id"] == 1
        assert d["name"] == "Phone"
        assert d["description"] == "Smart phone"
        assert d["price"] == 500.0

    def test_from_dict(self):
        data = {
            "id": 2,
            "name": "Tablet",
            "description": "10-inch tablet",
            "price": 350.0,
            "installments": 6,
        }
        item = StoreItem.from_dict(data)
        assert item.id == 2
        assert item.name == "Tablet"
        assert item.installments == 6

    def test_from_dict_missing_keys(self):
        item = StoreItem.from_dict({})
        assert item.id == 0
        assert item.name is None
        assert item.price == 0.0

    def test_installment_amount_with_installments(self):
        item = StoreItem(price=1200.0, installments=12)
        assert item.installment_amount == 100.0

    def test_installment_amount_no_installments(self):
        item = StoreItem(price=500.0, installments=0)
        assert item.installment_amount == 500.0

    def test_installment_amount_negative_installments(self):
        item = StoreItem(price=500.0, installments=-1)
        assert item.installment_amount == 500.0

    def test_installment_amount_rounding(self):
        item = StoreItem(price=100.0, installments=3)
        assert item.installment_amount == 33.33

    def test_roundtrip(self):
        original = StoreItem(id=5, name="Widget", price=19.99, installments=3)
        restored = StoreItem.from_dict(original.to_dict())
        assert restored.id == original.id
        assert restored.name == original.name
        assert restored.price == original.price


class TestBuyProductReq:
    def test_default_values(self):
        req = BuyProductReq()
        assert req.id == 0
        assert req.quantity == 0
        assert req.price == 0.0

    def test_creation_with_values(self):
        req = BuyProductReq(id=1, quantity=3, price=25.0)
        assert req.id == 1
        assert req.quantity == 3
        assert req.price == 25.0

    def test_to_dict(self):
        req = BuyProductReq(id=5, quantity=2, price=10.0)
        d = req.to_dict()
        assert d["id"] == 5
        assert d["quantity"] == 2
        assert d["price"] == 10.0

    def test_from_dict(self):
        data = {"id": 3, "quantity": 5, "price": 15.0}
        req = BuyProductReq.from_dict(data)
        assert req.id == 3
        assert req.quantity == 5

    def test_total_cost(self):
        req = BuyProductReq(price=25.50, quantity=4)
        assert req.total_cost == 102.0

    def test_total_cost_zero_quantity(self):
        req = BuyProductReq(price=100.0, quantity=0)
        assert req.total_cost == 0.0

    def test_roundtrip(self):
        original = BuyProductReq(id=1, quantity=10, price=5.99)
        restored = BuyProductReq.from_dict(original.to_dict())
        assert restored.id == original.id
        assert restored.quantity == original.quantity


class TestPurchaseHistoryItemResp:
    def test_default_values(self):
        item = PurchaseHistoryItemResp()
        assert item.purchase_time is None
        assert item.name is None
        assert item.quantity == 0
        assert item.price == 0.0

    def test_creation_with_values(self):
        dt = datetime(2024, 6, 1, 10, 0)
        item = PurchaseHistoryItemResp(
            purchase_time=dt,
            name="Widget",
            quantity=2,
            price=9.99,
            user_name="alice",
        )
        assert item.purchase_time == dt
        assert item.name == "Widget"
        assert item.user_name == "alice"

    def test_to_dict(self):
        dt = datetime(2024, 1, 1, 12, 0)
        item = PurchaseHistoryItemResp(
            purchase_time=dt, name="Item", quantity=1, price=5.0
        )
        d = item.to_dict()
        assert d["purchaseTime"] == "2024-01-01T12:00:00"
        assert d["name"] == "Item"
        assert d["quantity"] == 1

    def test_to_dict_none_datetime(self):
        item = PurchaseHistoryItemResp(name="X")
        d = item.to_dict()
        assert d["purchaseTime"] is None

    def test_from_dict(self):
        data = {
            "purchaseTime": "2024-03-15T09:30:00",
            "name": "Gadget",
            "description": "A cool gadget",
            "quantity": 3,
            "price": 29.99,
            "userName": "bob",
        }
        item = PurchaseHistoryItemResp.from_dict(data)
        assert item.purchase_time == datetime(2024, 3, 15, 9, 30)
        assert item.name == "Gadget"
        assert item.user_name == "bob"

    def test_from_dict_datetime_object(self):
        dt = datetime(2024, 5, 1)
        data = {"purchaseTime": dt}
        item = PurchaseHistoryItemResp.from_dict(data)
        assert item.purchase_time == dt

    def test_total_cost(self):
        item = PurchaseHistoryItemResp(price=15.0, quantity=3)
        assert item.total_cost == 45.0

    def test_total_cost_zero(self):
        item = PurchaseHistoryItemResp(price=10.0, quantity=0)
        assert item.total_cost == 0.0

    def test_roundtrip(self):
        dt = datetime(2024, 7, 1, 8, 0)
        original = PurchaseHistoryItemResp(
            purchase_time=dt, name="Test", quantity=5, price=2.50, user_name="test"
        )
        restored = PurchaseHistoryItemResp.from_dict(original.to_dict())
        assert restored.name == original.name
        assert restored.quantity == original.quantity
        assert restored.price == original.price
