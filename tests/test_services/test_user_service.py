"""Tests for user service."""

import pytest

from bankweb.models.user import NewImageModel, UserModel
from bankweb.services.user_service import UserService


@pytest.fixture
def svc():
    service = UserService()
    service.add_user(UserModel(user_name="alice", name="Alice", surname="Smith", user_right=0))
    service.add_user(UserModel(user_name="admin", name="Admin", surname="User", user_right=1))
    return service


class TestGetProfileImage:
    def test_no_image(self, svc):
        assert svc.get_profile_image("alice") is None

    def test_after_setting_image(self, svc):
        svc.set_profile_image(
            NewImageModel(username="alice", image_url="https://example.com/pic.jpg")
        )
        assert svc.get_profile_image("alice") == "https://example.com/pic.jpg"

    def test_nonexistent_user(self, svc):
        assert svc.get_profile_image("nobody") is None


class TestSetProfileImage:
    def test_valid_image(self, svc):
        img = NewImageModel(username="alice", image_url="https://example.com/pic.png")
        success, errors = svc.set_profile_image(img)
        assert success is True
        assert errors == []

    def test_invalid_extension(self, svc):
        img = NewImageModel(username="alice", image_url="https://example.com/file.pdf")
        success, errors = svc.set_profile_image(img)
        assert success is False
        assert len(errors) > 0

    def test_missing_username(self, svc):
        img = NewImageModel(image_url="https://example.com/pic.jpg")
        success, errors = svc.set_profile_image(img)
        assert success is False

    def test_missing_url(self, svc):
        img = NewImageModel(username="alice")
        success, errors = svc.set_profile_image(img)
        assert success is False

    def test_overwrite_image(self, svc):
        svc.set_profile_image(
            NewImageModel(username="alice", image_url="https://example.com/old.jpg")
        )
        svc.set_profile_image(
            NewImageModel(username="alice", image_url="https://example.com/new.png")
        )
        assert svc.get_profile_image("alice") == "https://example.com/new.png"


class TestGetAvailableFunds:
    def test_default_balance(self, svc):
        resp = svc.get_available_funds("alice")
        assert resp.balance == 0.0

    def test_after_setting_balance(self, svc):
        svc.set_balance("alice", 500.0)
        resp = svc.get_available_funds("alice")
        assert resp.balance == 500.0

    def test_unknown_user(self, svc):
        resp = svc.get_available_funds("unknown")
        assert resp.balance == 0.0


class TestSetBalance:
    def test_set_balance(self, svc):
        svc.set_balance("alice", 1234.56)
        assert svc.get_available_funds("alice").balance == 1234.56

    def test_update_balance(self, svc):
        svc.set_balance("alice", 100.0)
        svc.set_balance("alice", 200.0)
        assert svc.get_available_funds("alice").balance == 200.0


class TestGetAllUsers:
    def test_returns_all(self, svc):
        users = svc.get_all_users()
        assert len(users) == 2

    def test_contains_admin_info(self, svc):
        users = svc.get_all_users()
        admin_users = [u for u in users if u.role == 1]
        assert len(admin_users) == 1
        assert admin_users[0].username == "admin"

    def test_empty_service(self):
        svc = UserService()
        assert svc.get_all_users() == []


class TestAddUser:
    def test_add_user(self):
        svc = UserService()
        svc.add_user(UserModel(user_name="test", name="Test"))
        users = svc.get_all_users()
        assert len(users) == 1

    def test_add_user_without_username(self):
        svc = UserService()
        svc.add_user(UserModel(name="NoUsername"))
        users = svc.get_all_users()
        assert len(users) == 0
