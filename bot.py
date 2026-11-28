import asyncio
import logging
from pyrogram import Client, filters
from pyrogram.types import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    Message,
    WebAppInfo,
)
from config import API_ID, API_HASH, BOT_TOKEN, OWNER_ID, WEBAPP_URL

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)

app = Client(
    name="magic_fm_miniapp_bot",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN,
)


def is_owner(user_id: int) -> bool:
    return user_id == OWNER_ID


@app.on_message(filters.command("start") & filters.private)
async def start_handler(client: Client, message: Message):
    user = message.from_user
    first_name = user.first_name if user and user.first_name else "Listener"
    role_text = "Owner / Admin" if user and is_owner(user.id) else "Member"

    keyboard = InlineKeyboardMarkup(
        [
            [
                InlineKeyboardButton(
                    text="🎧 Open Ꮇᴀɢɪᴄ ᎰᎷ Mini App",
                    web_app=WebAppInfo(url=WEBAPP_URL),
                )
            ],
            [
                InlineKeyboardButton(
                    text="💬 Contact Support (@SilentKingKiller)",
                    url="https://t.me/SilentKingKiller",
                )
            ],
        ]
    )

    text = (
        f"✨ **Ꮇᴀɢɪᴄ ᎰᎷ** ✨\n\n"
        f"Welcome, **{first_name}** ({role_text})!\n"
        f"Tap the button below to open the **Ꮇᴀɢɪᴄ ᎰᎷ** Telegram Mini App and browse serialized audio stories."
    )
    await message.reply_text(text, reply_markup=keyboard)


@app.on_message(filters.command("admin") & filters.private)
async def admin_handler(client: Client, message: Message):
    user = message.from_user
    if not user or not is_owner(user.id):
        await message.reply_text("⛔ Owner/Admin access only.")
        return

    await message.reply_text(
        f"✅ **Admin Verified**\n"
        f"• Owner ID: `{OWNER_ID}`\n"
        f"• Mini App URL: `{WEBAPP_URL}`"
    )


async def main():
    await app.start()
    logging.info("Ꮇᴀɢɪᴄ ᎰᎷ Mini App bot started successfully.")
    try:
        await asyncio.Event().wait()
    finally:
        await app.stop()


if __name__ == "__main__":
    asyncio.run(main())
