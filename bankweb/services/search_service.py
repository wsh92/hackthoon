"""Search service for finding users and portal content."""

from __future__ import annotations

from typing import Dict, List, Optional

from bankweb.models.user import UserModel


class SearchService:
    """Handles search operations."""

    def __init__(self) -> None:
        self._users: Dict[str, UserModel] = {}
        self._portal_content: Dict[str, str] = {}

    def add_user(self, user: UserModel) -> None:
        if user.user_name:
            self._users[user.user_name] = user

    def add_portal_content(self, key: str, content: str) -> None:
        self._portal_content[key] = content

    def find_user(self, term: str) -> List[str]:
        if not term:
            return []

        term_lower = term.lower()
        results: List[str] = []
        for username, user in self._users.items():
            if (
                term_lower in username.lower()
                or (user.name and term_lower in user.name.lower())
                or (user.surname and term_lower in user.surname.lower())
            ):
                results.append(username)
        return results

    def portal_search(self, search_string: Optional[str]) -> List[str]:
        if not search_string:
            return list(self._portal_content.keys())

        search_lower = search_string.lower()
        return [
            key
            for key, content in self._portal_content.items()
            if search_lower in key.lower() or search_lower in content.lower()
        ]
