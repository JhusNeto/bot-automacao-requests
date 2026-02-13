# -*- coding: utf-8 -*-
"""Ações do bot: fetch, parse e resultados."""

from datetime import datetime
from typing import Any

from .config import ACTION_URL
from .session import SessionManager


def executar_acao(session: SessionManager) -> dict[str, Any]:
    """
    Executa ação principal: GET na URL configurada, parse da resposta.
    Para sites reais: ajuste o parse conforme o HTML/JSON retornado.
    """
    try:
        r = session.get(ACTION_URL)
        r.raise_for_status()
        data = r.json()
        return {
            "timestamp": datetime.utcnow().isoformat(),
            "status": "ok",
            "url": str(r.url),
            "origin": data.get("origin", ""),
            "headers": dict(list(data.get("headers", {}).items())[:5]),
            "raw": data,
        }
    except Exception as e:
        return {
            "timestamp": datetime.utcnow().isoformat(),
            "status": "erro",
            "erro": str(e),
        }
