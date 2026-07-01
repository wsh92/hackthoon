"""Tests for search service."""

import pytest

from bankweb.models.user import UserModel
from bankweb.services.search_service import SearchService


@pytest.fixture
def svc():
    service = SearchService()
    service.add_user(UserModel(user_name="alice", name="Alice", surname="Smith"))
    service.add_user(UserModel(user_name="bob_jones", name="Bob", surname="Jones"))
    service.add_user(UserModel(user_name="charlie", name="Charlie", surname="Brown"))
    service.add_portal_content("faq", "Frequently asked questions about banking.")
    service.add_portal_content("about", "About our banking services.")
    service.add_portal_content("contact", "Contact us for support.")
    return service


class TestFindUser:
    def test_search_by_username(self, svc):
        results = svc.find_user("alice")
        assert "alice" in results

    def test_search_by_partial_username(self, svc):
        results = svc.find_user("bob")
        assert "bob_jones" in results

    def test_search_by_name(self, svc):
        results = svc.find_user("Charlie")
        assert "charlie" in results

    def test_search_by_surname(self, svc):
        results = svc.find_user("smith")
        assert "alice" in results

    def test_case_insensitive(self, svc):
        results = svc.find_user("ALICE")
        assert "alice" in results

    def test_no_results(self, svc):
        results = svc.find_user("zzzzz")
        assert results == []

    def test_empty_term(self, svc):
        results = svc.find_user("")
        assert results == []

    def test_multiple_matches(self, svc):
        results = svc.find_user("o")
        assert len(results) >= 2

    def test_add_user_then_search(self, svc):
        svc.add_user(UserModel(user_name="diana", name="Diana", surname="Prince"))
        results = svc.find_user("diana")
        assert "diana" in results

    def test_user_without_username_skipped(self):
        svc = SearchService()
        svc.add_user(UserModel(name="NoUsername"))
        results = svc.find_user("NoUsername")
        assert results == []


class TestPortalSearch:
    def test_search_by_key(self, svc):
        results = svc.portal_search("faq")
        assert "faq" in results

    def test_search_by_content(self, svc):
        results = svc.portal_search("banking")
        assert "faq" in results
        assert "about" in results

    def test_case_insensitive(self, svc):
        results = svc.portal_search("BANKING")
        assert len(results) >= 1

    def test_no_results(self, svc):
        results = svc.portal_search("zzzzz")
        assert results == []

    def test_none_returns_all(self, svc):
        results = svc.portal_search(None)
        assert len(results) == 3

    def test_empty_returns_all(self, svc):
        results = svc.portal_search("")
        assert len(results) == 3

    def test_partial_match(self, svc):
        results = svc.portal_search("support")
        assert "contact" in results

    def test_add_content_then_search(self, svc):
        svc.add_portal_content("terms", "Terms and conditions of service.")
        results = svc.portal_search("terms")
        assert "terms" in results
