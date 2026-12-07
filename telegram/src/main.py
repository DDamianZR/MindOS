"""
Canal de Telegram de MindOS.

    python -m telegram.src.main

Lee los mensajes del bot con long polling y los contesta con el asistente de MindOS a través del
Gateway. `scripts/dev_stack.py` lo arranca junto con el resto si hay `TELEGRAM_BOT_TOKEN`.
"""
import asyncio
import logging
import sys

import httpx
from mindos_common.logging import configure_logging, get_logger

from telegram.src.application.services.conversation_service import TelegramConversationService
from telegram.src.config import Settings, settings
from telegram.src.infrastructure.adapters.gateway_assistant import GatewayAssistant
from telegram.src.infrastructure.adapters.gateway_transcriber import GatewayTranscriber
from telegram.src.infrastructure.adapters.telegram_bot_api import TelegramApiError, TelegramBotApi

configure_logging("TelegramChannel")
# httpx registra cada petición con su URL, y la URL de la Bot API lleva el token.
logging.getLogger("httpx").setLevel(logging.WARNING)
logger = get_logger("telegram_main")

RETRY_SECONDS = (2, 5, 10, 30)


async def run(config: Settings) -> int:
    if not config.TELEGRAM_BOT_TOKEN:
        logger.error("Falta TELEGRAM_BOT_TOKEN en el .env; el canal de Telegram no arranca.")
        return 1
    if not config.MINDOS_API_KEY:
        logger.error("Falta MINDOS_API_KEY: el canal la necesita para hablar con el Gateway.")
        return 1

    allowed = config.allowed_user_ids()
    assistant_timeout = httpx.Timeout(10.0, read=config.ASSISTANT_TIMEOUT_SECONDS)
    async with httpx.AsyncClient() as telegram_http, httpx.AsyncClient(timeout=assistant_timeout) as gateway_http:
        channel = TelegramBotApi(telegram_http, config.TELEGRAM_BOT_TOKEN, config.TELEGRAM_API_URL)
        try:
            username = await channel.get_bot_username()
        except TelegramApiError as e:
            logger.error("Telegram rechazó el token o no responde", reason=str(e))
            return 1

        service = TelegramConversationService(
            channel, GatewayAssistant(gateway_http, config.GATEWAY_URL, config.MINDOS_API_KEY), allowed,
            transcriber=GatewayTranscriber(gateway_http, config.GATEWAY_URL, config.MINDOS_API_KEY),
        )
        logger.info("Canal de Telegram en marcha", bot=f"@{username}", authorized_users=len(allowed))
        if not allowed:
            logger.warning("TELEGRAM_ALLOWED_USER_IDS está vacío: el bot solo responderá con el ID "
                           "de quien le escriba. Agrega el tuyo al .env y reinicia.")
        await _poll(channel, service, config.TELEGRAM_POLL_TIMEOUT_SECONDS)
    return 0


async def _poll(channel: TelegramBotApi, service: TelegramConversationService, timeout: int) -> None:
    offset: int | None = None
    failures = 0
    pending: set[asyncio.Task] = set()
    while True:
        try:
            batch = await channel.receive(offset, timeout)
        except TelegramApiError as e:
            delay = RETRY_SECONDS[min(failures, len(RETRY_SECONDS) - 1)]
            failures += 1
            logger.warning("No se pudieron leer mensajes de Telegram", reason=str(e), retry_in=delay)
            await asyncio.sleep(delay)
            continue
        failures = 0
        offset = batch.next_offset
        for message in batch.messages:
            # Cada mensaje en su tarea: una respuesta larga no detiene la lectura de los demás chats.
            task = asyncio.create_task(service.handle(message))
            pending.add(task)
            task.add_done_callback(pending.discard)


def main() -> int:
    try:
        return asyncio.run(run(settings))
    except KeyboardInterrupt:
        return 0


if __name__ == "__main__":
    sys.exit(main())
