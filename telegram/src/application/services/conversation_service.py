"""
Conversación con MindOS desde un chat de Telegram.

Cada chat autorizado lleva su propia conversación con el asistente; `/nueva` la cierra y la
siguiente pregunta abre otra. Los mensajes de un mismo chat se atienden en orden, uno a la vez,
porque el historial del asistente es solo-anexar.
"""
import asyncio
import contextlib
from collections import defaultdict

from mindos_common.logging import get_logger

from telegram.src.application.ports.assistant import (
    AssistantPort,
    AssistantReply,
    AssistantUnavailableError,
    ConversationBusyError,
    ConversationNotFoundError,
)
from telegram.src.application.ports.chat_channel import ChatChannelPort, IncomingMessage
from telegram.src.application.services.formatting import (
    markdown_to_telegram_html,
    sources_markdown,
    split_message,
)

logger = get_logger("telegram_conversation")

WELCOME = (
    "Hola. Soy MindOS: escríbeme y te respondo con lo que hay en tu memoria.\n\n"
    "Puedes preguntarme por tus notas, pedirme que guarde algo («guarda que…») o que "
    "investigue un tema en la web.\n\n"
    "/nueva empieza una conversación desde cero.\n"
    "/ayuda muestra este mensaje."
)
NEW_CONVERSATION = "Listo, empezamos una conversación nueva."
UNKNOWN_COMMAND = "No conozco ese comando. Usa /nueva o /ayuda, o escríbeme sin barra."
ONLY_TEXT = "Por ahora solo leo mensajes de texto."
BUSY = "Sigo respondiendo tu mensaje anterior. Espera un momento y vuelve a escribirme."
UNAVAILABLE = "No pude comunicarme con MindOS. Revisa que el stack esté en marcha e inténtalo otra vez."
EMPTY_REPLY = "No obtuve respuesta del asistente. Inténtalo otra vez."
TYPING_INTERVAL_SECONDS = 4.0


def unauthorized_message(user_id: int) -> str:
    return (
        "Este es un asistente privado y tu cuenta no está autorizada.\n"
        f"Tu ID de Telegram es {user_id}. Si eres la persona dueña, agrégalo a "
        "TELEGRAM_ALLOWED_USER_IDS en el .env y reinicia el canal."
    )


class TelegramConversationService:
    def __init__(
        self,
        channel: ChatChannelPort,
        assistant: AssistantPort,
        allowed_user_ids: frozenset[int],
        typing_interval: float = TYPING_INTERVAL_SECONDS,
    ):
        self._channel = channel
        self._assistant = assistant
        self._allowed = allowed_user_ids
        self._typing_interval = typing_interval
        self._conversations: dict[int, str] = {}
        self._locks: defaultdict[int, asyncio.Lock] = defaultdict(asyncio.Lock)

    async def handle(self, message: IncomingMessage) -> None:
        """Atiende un mensaje. Nunca propaga errores: el bucle de lectura debe seguir vivo."""
        try:
            await self._handle(message)
        except Exception as e:
            logger.error("Error al atender un mensaje de Telegram", chat_id=message.chat_id,
                         error_type=type(e).__name__)

    async def _handle(self, message: IncomingMessage) -> None:
        if message.user_id not in self._allowed:
            logger.warning("Mensaje de un usuario no autorizado", user_id=message.user_id)
            await self._channel.send(message.chat_id, unauthorized_message(message.user_id))
            return

        text = (message.text or "").strip()
        if not text:
            await self._channel.send(message.chat_id, ONLY_TEXT)
            return

        if text.startswith("/"):
            await self._command(message.chat_id, text)
            return

        async with self._locks[message.chat_id]:
            await self._answer(message.chat_id, text)

    async def _command(self, chat_id: int, text: str) -> None:
        # En grupos llega como `/nueva@nombre_del_bot`.
        command = text.split()[0].split("@")[0].lower()
        if command in ("/start", "/ayuda", "/help"):
            await self._channel.send(chat_id, WELCOME)
        elif command == "/nueva":
            async with self._locks[chat_id]:
                self._conversations.pop(chat_id, None)
            await self._channel.send(chat_id, NEW_CONVERSATION)
        else:
            await self._channel.send(chat_id, UNKNOWN_COMMAND)

    async def _answer(self, chat_id: int, text: str) -> None:
        typing = asyncio.create_task(self._keep_typing(chat_id))
        try:
            reply = await self._ask(chat_id, text)
        except ConversationBusyError:
            await self._channel.send(chat_id, BUSY)
            return
        except AssistantUnavailableError as e:
            logger.error("El asistente no está disponible", reason=str(e))
            await self._channel.send(chat_id, UNAVAILABLE)
            return
        finally:
            typing.cancel()
            with contextlib.suppress(asyncio.CancelledError):
                await typing

        self._conversations[chat_id] = reply.conversation_id
        for chunk in split_message(self._compose(reply)):
            await self._channel.send(chat_id, chunk, markdown_to_telegram_html(chunk))

    async def _ask(self, chat_id: int, text: str) -> AssistantReply:
        conversation_id = self._conversations.get(chat_id)
        try:
            return await self._assistant.reply(text, conversation_id)
        except ConversationNotFoundError:
            # Agents se reinició y olvidó la conversación: se sigue en una nueva sin molestar.
            self._conversations.pop(chat_id, None)
            return await self._assistant.reply(text, None)

    @staticmethod
    def _compose(reply: AssistantReply) -> str:
        parts = [reply.text] if reply.text else []
        if reply.error:
            parts.append(f"*No pude terminar la respuesta: {reply.error}*")
        sources = sources_markdown(reply.sources)
        if sources and reply.text:
            parts.append(sources)
        return "\n\n".join(parts) if parts else EMPTY_REPLY

    async def _keep_typing(self, chat_id: int) -> None:
        while True:
            with contextlib.suppress(Exception):
                await self._channel.show_typing(chat_id)
            await asyncio.sleep(self._typing_interval)
