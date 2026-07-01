"""Tests for user-related data models."""

import pytest

from bankweb.models.user import (
    AccountBalanceResp,
    AdminUserInfoResp,
    NewImageModel,
    UserModel,
)


class TestUserModel:
    def test_default_values(self):
        user = UserModel()
        assert user.id == 0
        assert user.user_name is None
        assert user.password is None
        assert user.name is None
        assert user.surname is None
        assert user.user_right == 0
        assert user.account_number is None
        assert user.cookie is None
        assert user.status is None
        assert user.site_action is None
        assert user.token is None

    def test_creation_with_values(self):
        user = UserModel(
            id=1,
            user_name="john_doe",
            password="secret",
            name="John",
            surname="Doe",
            user_right=1,
            account_number="123456789012",
        )
        assert user.id == 1
        assert user.user_name == "john_doe"
        assert user.name == "John"
        assert user.surname == "Doe"
        assert user.user_right == 1

    def test_to_dict(self):
        user = UserModel(id=1, user_name="alice", name="Alice", surname="Smith")
        d = user.to_dict()
        assert d["id"] == 1
        assert d["userName"] == "alice"
        assert d["name"] == "Alice"
        assert d["surname"] == "Smith"
        assert d["userRight"] == 0
        assert d["password"] is None

    def test_from_dict(self):
        data = {
            "id": 5,
            "userName": "bob",
            "password": "pass123",
            "name": "Bob",
            "surname": "Jones",
            "userRight": 1,
            "accountNumber": "999888777666",
            "token": "abc123",
        }
        user = UserModel.from_dict(data)
        assert user.id == 5
        assert user.user_name == "bob"
        assert user.password == "pass123"
        assert user.name == "Bob"
        assert user.surname == "Jones"
        assert user.user_right == 1
        assert user.account_number == "999888777666"
        assert user.token == "abc123"

    def test_from_dict_missing_keys(self):
        user = UserModel.from_dict({})
        assert user.id == 0
        assert user.user_name is None
        assert user.user_right == 0

    def test_roundtrip(self):
        original = UserModel(
            id=10, user_name="test", name="Test", surname="User", user_right=0
        )
        restored = UserModel.from_dict(original.to_dict())
        assert restored.id == original.id
        assert restored.user_name == original.user_name
        assert restored.name == original.name
        assert restored.surname == original.surname

    def test_full_name_both_parts(self):
        user = UserModel(name="John", surname="Doe")
        assert user.full_name == "John Doe"

    def test_full_name_name_only(self):
        user = UserModel(name="John")
        assert user.full_name == "John"

    def test_full_name_surname_only(self):
        user = UserModel(surname="Doe")
        assert user.full_name == "Doe"

    def test_full_name_empty(self):
        user = UserModel()
        assert user.full_name == ""

    def test_is_admin_true(self):
        user = UserModel(user_right=1)
        assert user.is_admin is True

    def test_is_admin_false(self):
        user = UserModel(user_right=0)
        assert user.is_admin is False

    def test_is_admin_other_value(self):
        user = UserModel(user_right=2)
        assert user.is_admin is False


class TestNewImageModel:
    def test_default_values(self):
        img = NewImageModel()
        assert img.username is None
        assert img.image_url is None

    def test_creation_with_values(self):
        img = NewImageModel(username="alice", image_url="https://example.com/pic.jpg")
        assert img.username == "alice"
        assert img.image_url == "https://example.com/pic.jpg"

    def test_to_dict(self):
        img = NewImageModel(username="bob", image_url="https://img.com/a.png")
        d = img.to_dict()
        assert d["username"] == "bob"
        assert d["imageUrl"] == "https://img.com/a.png"

    def test_from_dict(self):
        data = {"username": "charlie", "imageUrl": "https://img.com/b.gif"}
        img = NewImageModel.from_dict(data)
        assert img.username == "charlie"
        assert img.image_url == "https://img.com/b.gif"

    def test_roundtrip(self):
        original = NewImageModel(username="test", image_url="https://x.com/y.jpg")
        restored = NewImageModel.from_dict(original.to_dict())
        assert restored.username == original.username
        assert restored.image_url == original.image_url


class TestAccountBalanceResp:
    def test_default_balance(self):
        resp = AccountBalanceResp()
        assert resp.balance == 0.0

    def test_custom_balance(self):
        resp = AccountBalanceResp(balance=1234.56)
        assert resp.balance == 1234.56

    def test_to_dict(self):
        resp = AccountBalanceResp(balance=500.0)
        assert resp.to_dict() == {"balance": 500.0}

    def test_from_dict(self):
        resp = AccountBalanceResp.from_dict({"balance": 99.99})
        assert resp.balance == 99.99

    def test_from_dict_missing(self):
        resp = AccountBalanceResp.from_dict({})
        assert resp.balance == 0.0

    def test_roundtrip(self):
        original = AccountBalanceResp(balance=777.77)
        restored = AccountBalanceResp.from_dict(original.to_dict())
        assert restored.balance == original.balance


class TestAdminUserInfoResp:
    def test_default_values(self):
        info = AdminUserInfoResp()
        assert info.name is None
        assert info.surname is None
        assert info.username is None
        assert info.role == 0

    def test_creation_with_values(self):
        info = AdminUserInfoResp(
            name="Admin", surname="User", username="admin", role=1
        )
        assert info.name == "Admin"
        assert info.role == 1

    def test_to_dict(self):
        info = AdminUserInfoResp(name="A", surname="B", username="ab", role=0)
        d = info.to_dict()
        assert d["name"] == "A"
        assert d["surname"] == "B"
        assert d["username"] == "ab"
        assert d["role"] == 0

    def test_from_dict(self):
        data = {"name": "X", "surname": "Y", "username": "xy", "role": 1}
        info = AdminUserInfoResp.from_dict(data)
        assert info.name == "X"
        assert info.username == "xy"
        assert info.role == 1

    def test_is_admin_true(self):
        info = AdminUserInfoResp(role=1)
        assert info.is_admin is True

    def test_is_admin_false(self):
        info = AdminUserInfoResp(role=0)
        assert info.is_admin is False

    def test_roundtrip(self):
        original = AdminUserInfoResp(name="T", surname="U", username="tu", role=1)
        restored = AdminUserInfoResp.from_dict(original.to_dict())
        assert restored.name == original.name
        assert restored.role == original.role
