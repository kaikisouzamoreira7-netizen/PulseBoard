from datetime import datetime

import httpx

from ..settings import settings


class GitHubError(Exception):
    pass


class GitHubService:
    base_url = "https://api.github.com"

    def __init__(self):
        headers = {
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "PulseBoard/1.0",
        }
        if settings.github_token:
            headers["Authorization"] = f"Bearer {settings.github_token}"
        self.client = httpx.Client(base_url=self.base_url, timeout=15.0, headers=headers)

    def close(self):
        self.client.close()

    def _get(self, path: str, params: dict | None = None):
        response = self.client.get(path, params=params)
        if response.status_code == 404:
            raise GitHubError("Usuário ou recurso do GitHub não encontrado.")
        if response.status_code == 403:
            raise GitHubError("Limite da API do GitHub atingido. Tente novamente mais tarde.")
        if response.is_error:
            raise GitHubError(f"GitHub respondeu com HTTP {response.status_code}.")
        return response.json()

    def get_user(self, username: str) -> dict:
        return self._get(f"/users/{username}")

    def get_repositories(self, username: str) -> list[dict]:
        return self._get(f"/users/{username}/repos", {"per_page": 100, "sort": "pushed"})

    def get_profile_and_repositories(self, username: str) -> tuple[dict, list[dict]]:
        return self.get_user(username), self.get_repositories(username)


def parse_github_datetime(value: str | None):
    if not value:
        return None
    return datetime.fromisoformat(value.replace("Z", "+00:00")).replace(tzinfo=None)
