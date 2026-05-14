import logging

from fastapi import APIRouter, HTTPException, Request
from app.schemas import MessageRequest

from app.services.telegram import send_to_group
from app.core import limiter

router = APIRouter()

logger = logging.getLogger(__name__)


@router.post("/send-message")
@limiter.limit("2/minute")
async def send_message_handler(
    request: Request,
    data: MessageRequest
):
    """
    Принимает JSON с полем text и отправляет его в Telegram.
    """
    text_preview = data.text[20:] if len(data.text) > 20 else data.text

    logger.info(f"Получен запрос на отправку (срез): {text_preview}")

    try:
        await send_to_group(data.text)

        logger.info(f"Успешно отправлено: {text_preview}")
        return {"status": "success", "message": "Sent to Telegram"}

    except Exception as e:
        logger.error(f"Ошибка при отправке сообщения: {e}")
        raise HTTPException(status_code=500, detail=str(e))
