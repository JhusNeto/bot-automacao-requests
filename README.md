# Bot de Automação por Requests (Zero Navegador)

Robô que acessa sites via HTTP direto (sem Selenium), mantém sessão e executa ações periodicamente.

## Arquitetura

```
login → loop → ação → parse → salvar resultados
```

## Configuração de Sessão

1. Copie `.env.example` para `.env`
2. Defina credenciais: `BOT_USER`, `BOT_PASS`
3. Configure URLs: `BOT_BASE_URL`, `BOT_LOGIN_URL`, `BOT_ACTION_URL`
4. Ajuste `src/auth.py` para o formato de login do seu site
5. Ajuste `src/actions.py` para o parse da resposta

Cookies são persistidos em `cookies.json` para reutilizar sessão.

## Uso

```bash
pip install -r requirements.txt

# Uma execução
python main.py --once

# Loop contínuo (a cada 5 min)
python main.py
```

## Saídas

- `output/resultados_*.json`
- `output/resultados_*.csv`
