# -*- coding: utf-8 -*-
"""Configurações do bot."""

import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "output"
COOKIES_FILE = BASE_DIR / "cookies.json"

# Credenciais (do .env)
USERNAME = os.getenv("BOT_USER", "demo")
PASSWORD = os.getenv("BOT_PASS", "demo")

# Endpoints (configuráveis para sites reais)
# Demo: httpbin.org (não requer auth real)
BASE_URL = os.getenv("BOT_BASE_URL", "https://httpbin.org")
LOGIN_URL = os.getenv("BOT_LOGIN_URL", f"{BASE_URL}/post")
ACTION_URL = os.getenv("BOT_ACTION_URL", f"{BASE_URL}/get")

# Execução
INTERVALO_MINUTOS = int(os.getenv("BOT_INTERVAL", "5"))
MAX_RETRIES = int(os.getenv("BOT_MAX_RETRIES", "3"))

OUTPUT_DIR.mkdir(exist_ok=True)
