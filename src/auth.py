# -*- coding: utf-8 -*-
"""Login e manutenção de sessão."""

from .config import BASE_URL, LOGIN_URL, USERNAME, PASSWORD
from .session import SessionManager


def login(session: SessionManager) -> bool:
    """
    Executa login. Para demo com httpbin: POST + set cookie.
    Para sites reais: ajuste o payload e URL conforme o formulário.
    """
    try:
        payload = {"user": USERNAME, "password": PASSWORD}
        r = session.post(LOGIN_URL, json=payload)
        if r.status_code != 200:
            return False
        session.save_cookies()
        return True
    except Exception:
        return False


def ensure_session(session: SessionManager) -> bool:
    """Garante que a sessão está ativa. Refaz login se necessário."""
    try:
        r = session.get(f"{BASE_URL}/cookies")
        if r.status_code == 200:
            return True
    except Exception:
        pass
    return login(session)
