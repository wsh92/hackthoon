"""Tests for user validation logic."""

import pytest

from bankweb.models.user import NewImageModel, UserModel
from bankweb.validators.user_validator import UserValidator


class TestValidateLogin:
    def test_valid_login(self):
        user = UserModel(user_name="alice", password="Password1")
        errors = UserValidator.validate_login(user)
        assert errors == []

    def test_missing_username(self):
        user = UserModel(password="Password1")
        errors = UserValidator.validate_login(user)
        assert "Username is required." in errors

    def test_empty_username(self):
        user = UserModel(user_name="  ", password="Password1")
        errors = UserValidator.validate_login(user)
        assert "Username is required." in errors

    def test_missing_password(self):
        user = UserModel(user_name="alice")
        errors = UserValidator.validate_login(user)
        assert "Password is required." in errors

    def test_empty_password(self):
        user = UserModel(user_name="alice", password="  ")
        errors = UserValidator.validate_login(user)
        assert "Password is required." in errors

    def test_both_missing(self):
        user = UserModel()
        errors = UserValidator.validate_login(user)
        assert len(errors) == 2


class TestValidateRegistration:
    def test_valid_registration(self):
        user = UserModel(
            user_name="john_doe",
            password="Password1",
            name="John",
            surname="Doe",
        )
        errors = UserValidator.validate_registration(user)
        assert errors == []

    def test_missing_username(self):
        user = UserModel(password="Password1", name="J", surname="D")
        errors = UserValidator.validate_registration(user)
        assert "Username is required." in errors

    def test_short_username(self):
        user = UserModel(user_name="ab", password="Password1", name="J", surname="D")
        errors = UserValidator.validate_registration(user)
        assert any("at least 3" in e for e in errors)

    def test_long_username(self):
        user = UserModel(
            user_name="a" * 51, password="Password1", name="J", surname="D"
        )
        errors = UserValidator.validate_registration(user)
        assert any("at most 50" in e for e in errors)

    def test_invalid_username_chars(self):
        user = UserModel(
            user_name="john doe!", password="Password1", name="J", surname="D"
        )
        errors = UserValidator.validate_registration(user)
        assert any("letters, digits, and underscores" in e for e in errors)

    def test_missing_password(self):
        user = UserModel(user_name="john_doe", name="J", surname="D")
        errors = UserValidator.validate_registration(user)
        assert "Password is required." in errors

    def test_short_password(self):
        user = UserModel(user_name="john_doe", password="Abc1", name="J", surname="D")
        errors = UserValidator.validate_registration(user)
        assert any("at least 8" in e for e in errors)

    def test_long_password(self):
        user = UserModel(
            user_name="john_doe", password="A" * 129, name="J", surname="D"
        )
        errors = UserValidator.validate_registration(user)
        assert any("at most 128" in e for e in errors)

    def test_password_no_uppercase(self):
        user = UserModel(
            user_name="john_doe", password="password1", name="J", surname="D"
        )
        errors = UserValidator.validate_registration(user)
        assert any("uppercase" in e for e in errors)

    def test_password_no_lowercase(self):
        user = UserModel(
            user_name="john_doe", password="PASSWORD1", name="J", surname="D"
        )
        errors = UserValidator.validate_registration(user)
        assert any("lowercase" in e for e in errors)

    def test_password_no_digit(self):
        user = UserModel(
            user_name="john_doe", password="Passwordx", name="J", surname="D"
        )
        errors = UserValidator.validate_registration(user)
        assert any("digit" in e for e in errors)

    def test_missing_name(self):
        user = UserModel(
            user_name="john_doe", password="Password1", surname="D"
        )
        errors = UserValidator.validate_registration(user)
        assert "Name is required." in errors

    def test_missing_surname(self):
        user = UserModel(
            user_name="john_doe", password="Password1", name="J"
        )
        errors = UserValidator.validate_registration(user)
        assert "Surname is required." in errors


class TestValidatePasswordRecovery:
    def test_valid(self):
        user = UserModel(user_name="alice")
        errors = UserValidator.validate_password_recovery(user)
        assert errors == []

    def test_missing_username(self):
        user = UserModel()
        errors = UserValidator.validate_password_recovery(user)
        assert any("required" in e.lower() for e in errors)


class TestValidateRecover:
    def test_valid(self):
        user = UserModel(token="abc123", password="NewPass1x")
        errors = UserValidator.validate_recover(user)
        assert errors == []

    def test_missing_token(self):
        user = UserModel(password="NewPass1x")
        errors = UserValidator.validate_recover(user)
        assert any("token" in e.lower() for e in errors)

    def test_missing_password(self):
        user = UserModel(token="abc123")
        errors = UserValidator.validate_recover(user)
        assert "Password is required." in errors


class TestValidateContactUs:
    def test_valid(self):
        user = UserModel(name="John", user_name="john@example.com", site_action="Hello")
        errors = UserValidator.validate_contact_us(user)
        assert errors == []

    def test_missing_name(self):
        user = UserModel(user_name="john@example.com", site_action="Hello")
        errors = UserValidator.validate_contact_us(user)
        assert "Name is required." in errors

    def test_missing_email(self):
        user = UserModel(name="John", site_action="Hello")
        errors = UserValidator.validate_contact_us(user)
        assert any("Email" in e or "username" in e.lower() for e in errors)

    def test_missing_message(self):
        user = UserModel(name="John", user_name="john@example.com")
        errors = UserValidator.validate_contact_us(user)
        assert "Message is required." in errors


class TestValidateProfileImage:
    def test_valid_jpg(self):
        img = NewImageModel(username="alice", image_url="https://example.com/pic.jpg")
        errors = UserValidator.validate_profile_image(img)
        assert errors == []

    def test_valid_png(self):
        img = NewImageModel(username="alice", image_url="https://example.com/pic.png")
        errors = UserValidator.validate_profile_image(img)
        assert errors == []

    def test_valid_gif(self):
        img = NewImageModel(username="alice", image_url="https://example.com/pic.gif")
        errors = UserValidator.validate_profile_image(img)
        assert errors == []

    def test_valid_webp(self):
        img = NewImageModel(username="alice", image_url="https://example.com/pic.webp")
        errors = UserValidator.validate_profile_image(img)
        assert errors == []

    def test_valid_jpeg(self):
        img = NewImageModel(username="alice", image_url="https://example.com/pic.jpeg")
        errors = UserValidator.validate_profile_image(img)
        assert errors == []

    def test_missing_username(self):
        img = NewImageModel(image_url="https://example.com/pic.jpg")
        errors = UserValidator.validate_profile_image(img)
        assert "Username is required." in errors

    def test_missing_url(self):
        img = NewImageModel(username="alice")
        errors = UserValidator.validate_profile_image(img)
        assert "Image URL is required." in errors

    def test_invalid_extension(self):
        img = NewImageModel(username="alice", image_url="https://example.com/file.pdf")
        errors = UserValidator.validate_profile_image(img)
        assert any("must be one of" in e for e in errors)
