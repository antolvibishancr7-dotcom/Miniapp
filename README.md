# Ꮇᴀɢɪᴄ ᎰᎷ — Telegram Mini App Starter

This package contains a complete Telegram Mini App (FastAPI backend + Telegram WebApp frontend) paired with a Pyrogram bot configured with your credentials.

## Included Files
- `config.py` — Loads your `API_ID`, `API_HASH`, `BOT_TOKEN`, and `OWNER_ID` (with environment variable override support).
- `bot.py` — Pyrogram bot that replies to `/start` with a `WebAppInfo` button to launch your Mini App and includes `/admin` for `OWNER_ID`.
- `server.py` — FastAPI web server serving the Mini App UI, `/api/stories`, and `/api/auth` (`initData` HMAC-SHA256 verification).
- `templates/index.html` — Mini App interface using `telegram-web-app.js`.
- `static/style.css` — Dark-themed responsive styles for **Ꮇᴀɢɪᴄ ᎰᎷ**.
- `static/app.js` — Connects to `Telegram.WebApp`, verifies `initData`, and renders story cards.
- `requirements.txt` — Python dependencies.

## Setup & Run
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Expose your local server over HTTPS (required by Telegram Mini Apps), e.g., via ngrok or cloud hosting, and set `WEBAPP_URL`:
   ```bash
   export WEBAPP_URL="https://your-https-url"
   ```
3. Start the Mini App web server:
   ```bash
   uvicorn server:app --host 0.0.0.0 --port 8080
   ```
4. In a second terminal/session, start the Telegram bot:
   ```bash
   python bot.py
   ```
5. In `@BotFather`, set your Menu Button / Mini App URL to the same HTTPS `WEBAPP_URL`.
