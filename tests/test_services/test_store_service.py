"""Tests for store service."""

import pytest

from bankweb.models.store import BuyProductReq, StoreItem
from bankweb.services.store_service import StoreService


@pytest.fixture
def svc():
    service = StoreService()
    service.set_balance("alice", 1000.0)
    return service


@pytest.fixture
def svc_with_items(svc):
    svc.create_item(StoreItem(name="Widget", description="A widget", price=25.0))
    svc.create_item(StoreItem(name="Gadget", description="A gadget", price=50.0))
    return svc


class TestCreateItem:
    def test_successful(self, svc):
        item = StoreItem(name="Test Item", price=10.0)
        success, errors = svc.create_item(item)
        assert success is True
        assert errors == []
        assert item.id == 1

    def test_assigns_incremental_ids(self, svc):
        svc.create_item(StoreItem(name="A", price=1.0))
        svc.create_item(StoreItem(name="B", price=2.0))
        assert svc.get_item(1).name == "A"
        assert svc.get_item(2).name == "B"

    def test_validation_failure(self, svc):
        item = StoreItem(price=10.0)
        success, errors = svc.create_item(item)
        assert success is False
        assert len(errors) > 0

    def test_negative_price(self, svc):
        item = StoreItem(name="Bad", price=-5.0)
        success, errors = svc.create_item(item)
        assert success is False


class TestGetItem:
    def test_existing_item(self, svc_with_items):
        item = svc_with_items.get_item(1)
        assert item is not None
        assert item.name == "Widget"

    def test_nonexistent_item(self, svc_with_items):
        assert svc_with_items.get_item(999) is None

    def test_invalid_id(self, svc_with_items):
        assert svc_with_items.get_item(0) is None

    def test_negative_id(self, svc_with_items):
        assert svc_with_items.get_item(-1) is None


class TestGetAllItems:
    def test_empty(self, svc):
        assert svc.get_all_items() == []

    def test_with_items(self, svc_with_items):
        items = svc_with_items.get_all_items()
        assert len(items) == 2

    def test_returns_copies(self, svc_with_items):
        items1 = svc_with_items.get_all_items()
        items2 = svc_with_items.get_all_items()
        assert items1 is not items2


class TestEditItem:
    def test_successful_edit(self, svc_with_items):
        updated = StoreItem(name="New Widget", price=30.0)
        success, errors = svc_with_items.edit_item(1, updated)
        assert success is True
        assert svc_with_items.get_item(1).name == "New Widget"
        assert svc_with_items.get_item(1).price == 30.0

    def test_preserves_id(self, svc_with_items):
        updated = StoreItem(name="New Widget", price=30.0)
        svc_with_items.edit_item(1, updated)
        assert svc_with_items.get_item(1).id == 1

    def test_nonexistent_item(self, svc_with_items):
        updated = StoreItem(name="Ghost", price=10.0)
        success, errors = svc_with_items.edit_item(999, updated)
        assert success is False
        assert "Item not found." in errors

    def test_invalid_id(self, svc_with_items):
        updated = StoreItem(name="X", price=10.0)
        success, errors = svc_with_items.edit_item(0, updated)
        assert success is False

    def test_validation_failure(self, svc_with_items):
        updated = StoreItem(price=10.0)
        success, errors = svc_with_items.edit_item(1, updated)
        assert success is False


class TestDeleteItem:
    def test_successful_delete(self, svc_with_items):
        item = svc_with_items.get_item(1)
        success, errors = svc_with_items.delete_item(item)
        assert success is True
        assert svc_with_items.get_item(1) is None

    def test_nonexistent_item(self, svc_with_items):
        item = StoreItem(id=999, name="Ghost")
        success, errors = svc_with_items.delete_item(item)
        assert success is False
        assert "Item not found." in errors

    def test_delete_reduces_count(self, svc_with_items):
        item = svc_with_items.get_item(1)
        svc_with_items.delete_item(item)
        assert len(svc_with_items.get_all_items()) == 1


class TestBuyProduct:
    def test_successful_purchase(self, svc_with_items):
        req = BuyProductReq(id=1, quantity=2, price=25.0)
        success, errors = svc_with_items.buy_product(req, "alice")
        assert success is True
        assert errors == []

    def test_deducts_balance(self, svc_with_items):
        req = BuyProductReq(id=1, quantity=2, price=25.0)
        svc_with_items.buy_product(req, "alice")
        assert svc_with_items.get_balance("alice") == 950.0

    def test_insufficient_funds(self, svc_with_items):
        req = BuyProductReq(id=1, quantity=100, price=25.0)
        success, errors = svc_with_items.buy_product(req, "alice")
        assert success is False
        assert "Insufficient funds." in errors

    def test_nonexistent_product(self, svc_with_items):
        req = BuyProductReq(id=999, quantity=1, price=10.0)
        success, errors = svc_with_items.buy_product(req, "alice")
        assert success is False
        assert "Product not found." in errors

    def test_validation_failure(self, svc_with_items):
        req = BuyProductReq(id=0, quantity=0, price=-1.0)
        success, errors = svc_with_items.buy_product(req, "alice")
        assert success is False

    def test_creates_purchase_history(self, svc_with_items):
        req = BuyProductReq(id=1, quantity=1, price=25.0)
        svc_with_items.buy_product(req, "alice")
        history = svc_with_items.get_purchase_history("alice")
        assert len(history) == 1
        assert history[0].name == "Widget"


class TestGetPurchaseHistory:
    def test_empty_history(self, svc):
        assert svc.get_purchase_history("alice") == []

    def test_user_specific(self, svc_with_items):
        svc_with_items.set_balance("bob", 500.0)
        svc_with_items.buy_product(BuyProductReq(id=1, quantity=1, price=25.0), "alice")
        svc_with_items.buy_product(BuyProductReq(id=2, quantity=1, price=50.0), "bob")
        assert len(svc_with_items.get_purchase_history("alice")) == 1
        assert len(svc_with_items.get_purchase_history("bob")) == 1

    def test_all_history(self, svc_with_items):
        svc_with_items.buy_product(BuyProductReq(id=1, quantity=1, price=25.0), "alice")
        all_history = svc_with_items.get_purchase_history()
        assert len(all_history) == 1


class TestGetAllPurchases:
    def test_empty(self, svc):
        assert svc.get_all_purchases() == []

    def test_grouped_by_user(self, svc_with_items):
        svc_with_items.set_balance("bob", 500.0)
        svc_with_items.buy_product(BuyProductReq(id=1, quantity=1, price=25.0), "alice")
        svc_with_items.buy_product(BuyProductReq(id=2, quantity=1, price=50.0), "bob")
        groups = svc_with_items.get_all_purchases()
        assert len(groups) == 2


class TestBalance:
    def test_set_and_get(self, svc):
        svc.set_balance("charlie", 300.0)
        assert svc.get_balance("charlie") == 300.0

    def test_default_balance(self, svc):
        assert svc.get_balance("unknown") == 0.0
