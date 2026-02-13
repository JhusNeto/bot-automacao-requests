# -*- coding: utf-8 -*-
"""Gerenciamento de sessão com persistência de cookies."""

import json
from pathlib import Path
from typing import Optional

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry


class SessionManager:
    """
    Mantém sessão HTTP com cookies persistidos.
    Reconexão automática via retry.
    """

    def __init__(self, cookies_path: Path):
        self.cookies_path = Path(cookies_path)
        self.session = requests.Session()
        self._setup_retry()
        self._load_cookies()

    def _setup_retry(self) -> None:
        """Configura retry para reconexão automática."""
        retry = Retry(total=3, backoff_factor=1, status_forcelist=[500, 502, 503])
        adapter = HTTPAdapter(max_retries=retry)
        self.session.mount("https://", adapter)
        self.session.mount("http://", adapter)

    def _load_cookies(self) -> None:
        """Carrega cookies do disco."""
        if self.cookies_path.exists():
            try:
                data = json.loads(self.cookies_path.read_text())
                for cookie in data:
                    self.session.cookies.set(
                        cookie["name"],
                        cookie["value"],
                        domain=cookie.get("domain", ""),
                    )
            except Exception:
                pass

    def save_cookies(self) -> None:
        """Persiste cookies no disco."""
        cookies = [
            {
                "name": c.name,
                "value": c.value,
                "domain": c.domain or "",
            }
            for c in self.session.cookies
        ]
        self.cookies_path.write_text(json.dumps(cookies))

    def get(self, url: str, **kwargs) -> requests.Response:
        return self.session.get(url, timeout=30, **kwargs)

    def post(self, url: str, **kwargs) -> requests.Response:
        return self.session.post(url, timeout=30, **kwargs)
