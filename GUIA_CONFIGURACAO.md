# Guia de Configuração de Sessão

## 1. Credenciais

Crie o arquivo `.env` a partir do `.env.example`:

```bash
cp .env.example .env
```

Edite `.env` e defina:
- `BOT_USER` – usuário de login
- `BOT_PASS` – senha

## 2. Endpoints

Configure as URLs do site:

```env
BOT_BASE_URL=https://seu-site.com
BOT_LOGIN_URL=https://seu-site.com/login
BOT_ACTION_URL=https://seu-site.com/api/dados
```

## 3. Adaptar o login

Edite `src/auth.py` e ajuste o payload do login conforme o formulário do site:

```python
payload = {
    "username": USERNAME,  # nome do campo
    "password": PASSWORD,
    # outros campos (CSRF, etc.)
}
r = session.post(LOGIN_URL, data=payload)  # ou json=payload
```

## 4. Adaptar a ação e parse

Edite `src/actions.py` para:
- Fazer GET/POST na URL correta
- Parsear HTML (BeautifulSoup) ou JSON conforme a resposta

## 5. Persistência de cookies

Os cookies são salvos em `cookies.json` automaticamente após o login. O bot recarrega a sessão na próxima execução.
