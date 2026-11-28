import hashlib
import hmac
import json
from urllib.parse import parse_qsl
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from config import BOT_TOKEN, OWNER_ID

app = FastAPI(title="Ꮇᴀɢɪᴄ ᎰᎷ Mini App")
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

STORIES = [
    {
        "id": "alpha-devathai",
        "title": "Alpha Devathai",
        "category": "Pocket FM • Tamil Audio Series",
        "episodes": "Episodes 01 – 120",
        "description": "High-voltage serialized Tamil audio drama with intense twists and characters.",
        "badge": "Trending",
    },
    {
        "id": "king-tamil",
        "title": "King",
        "category": "Audio Drama • Serialized",
        "episodes": "Episodes 01 – 95",
        "description": "A gripping rise-to-power story crafted for uninterrupted audio listening.",
        "badge": "Popular",
    },
    {
        "id": "midnight-mystery",
        "title": "Midnight Vault",
        "category": "Kuku FM / Storytel Style",
        "episodes": "Episodes 01 – 50",
        "description": "Suspense and thriller audio episodes ready for quick discovery inside Telegram.",
        "badge": "New",
    },
]


def verify_init_data(init_data: str, bot_token: str) -> dict | None:
    if not init_data:
        return None
    parsed = dict(parse_qsl(init_data, keep_blank_values=True))
    received_hash = parsed.pop("hash", None)
    if not received_hash:
        return None

    data_check_string = "\n".join(
        f"{k}={v}" for k, v in sorted(parsed.items())
    )
    secret_key = hmac.new(
        key=b"WebAppData",
        msg=bot_token.encode("utf-8"),
        digestmod=hashlib.sha256,
    ).digest()
    computed_hash = hmac.new(
        key=secret_key,
        msg=data_check_string.encode("utf-8"),
        digestmod=hashlib.sha256,
    ).hexdigest()

    if not hmac.compare_digest(computed_hash, received_hash):
        return None

    user_raw = parsed.get("user")
    user_data = json.loads(user_raw) if user_raw else {}
    return user_data


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "brand_name": "Ꮇᴀɢɪᴄ ᎰᎷ",
            "support_handle": "@SilentKingKiller",
            "owner_id": OWNER_ID,
        },
    )


@app.get("/api/stories")
async def get_stories():
    return {"stories": STORIES}


@app.post("/api/auth")
async def auth_webapp(request: Request):
    payload = await request.json()
    init_data = payload.get("initData", "")
    user = verify_init_data(init_data, BOT_TOKEN)
    if user is None:
        return JSONResponse(
            status_code=401,
            content={"ok": False, "error": "Invalid or missing Telegram initData"},
        )
    user_id = user.get("id")
    return {
        "ok": True,
        "user": user,
        "is_owner": user_id == OWNER_ID,
}
    
