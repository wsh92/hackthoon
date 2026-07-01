"""Tests for authentication service."""

import pytest

from bankweb.models.user import UserModel
from bankweb.services.auth_service import AuthService


@pytest.fixture
def auth():
    return AuthService()


@pytest.fixture
def registered_auth(auth):
    user = UserModel(
        user_name="alice",
        password="Password1",
        name="Alice",
        surname="Smith",
    )
    auth.register(user)
    return auth


class TestRegister:
    def test_successful_registration(self, auth):
        user = UserModel(
            user_name="bob", password="Password1", name="Bob", surname="Jones"
        )
        success, errors = auth.register(user)
        assert success is True
        assert errors == []

    def test_assigns_id(self, auth):
        user = UserModel(
            user_name="bob", password="Password1", name="Bob", surname="Jones"
        )
        auth.register(user)
        stored = auth.get_user_by_username("bob")
        assert stored.id == 1

    def test_assigns_account_number(self, auth):
        user = UserModel(
            user_name="bob", password="Password1", name="Bob", surname="Jones"
        )
        auth.register(user)
        stored = auth.get_user_by_username("bob")
        assert stored.account_number is not None
        assert len(stored.account_number) == 12

    def test_hashes_password(self, auth):
        user = UserModel(
            user_name="bob", password="Password1", name="Bob", surname="Jones"
        )
        auth.register(user)
        stored = auth.get_user_by_username("bob")
        assert stored.password != "Password1"

    def test_duplicate_username(self, registered_auth):
        user = UserModel(
            user_name="alice", password="Password1", name="A", surname="B"
        )
        success, errors = registered_auth.register(user)
        assert success is False
        assert "Username already exists." in errors

    def test_invalid_data(self, auth):
        user = UserModel(user_name="ab", password="short", name="", surname="")
        success, errors = auth.register(user)
        assert success is False
        assert len(errors) > 0

    def test_multiple_users(self, auth):
        for i in range(3):
            user = UserModel(
                user_name=f"user{i}",
                password="Password1",
                name=f"Name{i}",
                surname=f"Surname{i}",
            )
            success, _ = auth.register(user)
            assert success is True


class TestLogin:
    def test_successful_login(self, registered_auth):
        user = UserModel(user_name="alice", password="Password1")
        result, errors = registered_auth.login(user)
        assert result is not None
        assert errors == []
        assert result.user_name == "alice"
        assert result.token is not None

    def test_wrong_password(self, registered_auth):
        user = UserModel(user_name="alice", password="WrongPass1")
        result, errors = registered_auth.login(user)
        assert result is None
        assert "Invalid username or password." in errors

    def test_nonexistent_user(self, registered_auth):
        user = UserModel(user_name="nobody", password="Password1")
        result, errors = registered_auth.login(user)
        assert result is None
        assert "Invalid username or password." in errors

    def test_missing_username(self, registered_auth):
        user = UserModel(password="Password1")
        result, errors = registered_auth.login(user)
        assert result is None
        assert any("Username" in e for e in errors)

    def test_missing_password(self, registered_auth):
        user = UserModel(user_name="alice")
        result, errors = registered_auth.login(user)
        assert result is None
        assert any("Password" in e for e in errors)

    def test_login_returns_no_password(self, registered_auth):
        user = UserModel(user_name="alice", password="Password1")
        result, _ = registered_auth.login(user)
        assert result.password is None

    def test_login_returns_user_info(self, registered_auth):
        user = UserModel(user_name="alice", password="Password1")
        result, _ = registered_auth.login(user)
        assert result.name == "Alice"
        assert result.surname == "Smith"


class TestLogout:
    def test_successful_logout(self, registered_auth):
        user = UserModel(user_name="alice", password="Password1")
        result, _ = registered_auth.login(user)
        assert registered_auth.logout(result.token) is True

    def test_invalid_token(self, auth):
        assert auth.logout("invalid_token") is False

    def test_double_logout(self, registered_auth):
        user = UserModel(user_name="alice", password="Password1")
        result, _ = registered_auth.login(user)
        registered_auth.logout(result.token)
        assert registered_auth.logout(result.token) is False


class TestPasswordRecovery:
    def test_existing_user(self, registered_auth):
        user = UserModel(user_name="alice")
        success, errors = registered_auth.password_recovery(user)
        assert success is True
        assert errors == []

    def test_nonexistent_user(self, registered_auth):
        user = UserModel(user_name="nobody")
        success, errors = registered_auth.password_recovery(user)
        assert success is True
        assert errors == []

    def test_missing_username(self, auth):
        user = UserModel()
        success, errors = auth.password_recovery(user)
        assert success is False
        assert len(errors) > 0


class TestRecover:
    def test_successful_recovery(self, registered_auth):
        registered_auth.password_recovery(UserModel(user_name="alice"))
        token = list(registered_auth._recovery_tokens.keys())[0]
        user = UserModel(token=token, password="NewPass1x")
        success, errors = registered_auth.recover(user)
        assert success is True
        assert errors == []

    def test_can_login_with_new_password(self, registered_auth):
        registered_auth.password_recovery(UserModel(user_name="alice"))
        token = list(registered_auth._recovery_tokens.keys())[0]
        registered_auth.recover(UserModel(token=token, password="NewPass1x"))
        result, errors = registered_auth.login(
            UserModel(user_name="alice", password="NewPass1x")
        )
        assert result is not None

    def test_old_password_no_longer_works(self, registered_auth):
        registered_auth.password_recovery(UserModel(user_name="alice"))
        token = list(registered_auth._recovery_tokens.keys())[0]
        registered_auth.recover(UserModel(token=token, password="NewPass1x"))
        result, errors = registered_auth.login(
            UserModel(user_name="alice", password="Password1")
        )
        assert result is None

    def test_invalid_token(self, auth):
        user = UserModel(token="bad_token", password="NewPass1x")
        success, errors = auth.recover(user)
        assert success is False
        assert "Invalid or expired recovery token." in errors

    def test_recover_validation_error(self, auth):
        user = UserModel(token="", password="")
        success, errors = auth.recover(user)
        assert success is False
        assert len(errors) > 0

    def test_recover_user_deleted_after_token_issued(self, registered_auth):
        registered_auth.password_recovery(UserModel(user_name="alice"))
        token = list(registered_auth._recovery_tokens.keys())[0]
        del registered_auth._users["alice"]
        user = UserModel(token=token, password="NewPass1x")
        success, errors = registered_auth.recover(user)
        assert success is False
        assert "User not found." in errors

    def test_token_consumed_after_use(self, registered_auth):
        registered_auth.password_recovery(UserModel(user_name="alice"))
        token = list(registered_auth._recovery_tokens.keys())[0]
        registered_auth.recover(UserModel(token=token, password="NewPass1x"))
        success, errors = registered_auth.recover(
            UserModel(token=token, password="AnotherP1")
        )
        assert success is False


class TestGetUserByToken:
    def test_valid_token(self, registered_auth):
        result, _ = registered_auth.login(
            UserModel(user_name="alice", password="Password1")
        )
        user = registered_auth.get_user_by_token(result.token)
        assert user is not None
        assert user.user_name == "alice"

    def test_invalid_token(self, auth):
        assert auth.get_user_by_token("nonexistent") is None

    def test_after_logout(self, registered_auth):
        result, _ = registered_auth.login(
            UserModel(user_name="alice", password="Password1")
        )
        registered_auth.logout(result.token)
        assert registered_auth.get_user_by_token(result.token) is None


class TestGetUserByUsername:
    def test_existing_user(self, registered_auth):
        user = registered_auth.get_user_by_username("alice")
        assert user is not None
        assert user.name == "Alice"

    def test_nonexistent_user(self, auth):
        assert auth.get_user_by_username("nobody") is None
