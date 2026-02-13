#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Bot de Automação por Requests (Zero Navegador).
Login → loop → ação → parse → salvar resultados.
Uso: python main.py [--once]
  --once: executa uma vez e sai (sem schedule)
"""

import argparse
import logging
import sys
from pathlib import Path

import schedule

from src.config import COOKIES_FILE, OUTPUT_DIR, INTERVALO_MINUTOS, MAX_RETRIES
from src.session import SessionManager
from src.auth import ensure_session
from src.actions import executar_acao
from src.saver import salvar_json, salvar_csv

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger("bot")
resultados: list = []


def rodar_ciclo() -> None:
    """Um ciclo: garantir sessão → executar ação → acumular resultado."""
    global resultados
    session = SessionManager(COOKIES_FILE)
    for tentativa in range(MAX_RETRIES):
        try:
            if not ensure_session(session):
                logger.warning("Falha no login, tentativa %d/%d", tentativa + 1, MAX_RETRIES)
                continue
            resultado = executar_acao(session)
            resultados.append(resultado)
            if resultado.get("status") == "ok":
                logger.info("Ação executada: %s", resultado.get("url", ""))
            else:
                logger.warning("Ação com erro: %s", resultado.get("erro", ""))
            return
        except Exception as e:
            logger.exception("Erro no ciclo: %s", e)
    logger.error("Ciclo falhou após %d tentativas", MAX_RETRIES)


def salvar_e_limpar() -> None:
    """Salva resultados em JSON e CSV, limpa a lista."""
    global resultados
    if resultados:
        j = salvar_json(resultados, OUTPUT_DIR)
        c = salvar_csv(resultados, OUTPUT_DIR)
        logger.info("Salvo: %s e %s", j.name, c.name)
    resultados = []


def job() -> None:
    """Job agendado: ciclo + salvamento periódico."""
    rodar_ciclo()
    salvar_e_limpar()


def main() -> int:
    parser = argparse.ArgumentParser(description="Bot de automação por HTTP")
    parser.add_argument("--once", action="store_true", help="Executa uma vez e sai")
    args = parser.parse_args()

    if args.once:
        job()
        return 0

    logger.info("Bot iniciado. Intervalo: %d min. Ctrl+C para parar.", INTERVALO_MINUTOS)
    schedule.every(INTERVALO_MINUTOS).minutes.do(job)
    job()
    import time
    while True:
        try:
            schedule.run_pending()
            time.sleep(30)
        except KeyboardInterrupt:
            logger.info("Interrompido pelo usuário.")
            break
    return 0


if __name__ == "__main__":
    sys.exit(main())
