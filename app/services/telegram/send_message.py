import logging

from aiogram import Bot
from app.core import settings

logger = logging.getLogger(__name__)

bot = Bot(token=settings.BOT_TOKEN)


async def send_to_group(text: str):
    try:
        await bot.send_message(chat_id=settings.TARGET_GROUP_ID, text=text)
    except Exception as e:
        logging.error(f"Ошибка при отправке: {e}")
