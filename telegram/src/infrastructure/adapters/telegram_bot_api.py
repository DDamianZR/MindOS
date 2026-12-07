"""
Bot API de Telegram con long polling (`getUpdates`).

Con long polling es el canal quien llama a Telegram, así que no hace falta exponer ningún puerto
ni tener dominio: funciona igual en una laptop detrás del router que en un servidor.

El token viaja en la URL de cada llamada. Por eso ningún error de esta capa incluye la URL ni el
texto de las excepciones de httpx, que la llevan dentro.
"""
from typing import Any

import httpx

from telegram.src.application.ports.chat_channel import (
    AudioAttachment,
    ChatChannelPort,
    IncomingMessage,
    ReceivedBatch,
)


class TelegramApiError(Exception):
    pass


class TelegramBotApi(ChatChannelPort):
    def __init__(self, http_client: httpx.AsyncClient, token: str,
                 api_url: str = "https://api.telegram.org"):
        self._http = http_client
        self._base = f"{api_url.rstrip('/')}/bot{token}"
        self._files = f"{api_url.rstrip('/')}/file/bot{token}"

    async def get_bot_username(self) -> str:
        result = await self._call("getMe", {})
        return str(result.get("username", ""))

    async def receive(self, offset: int | None, timeout_seconds: int) -> ReceivedBatch:
        payload: dict[str, Any] = {"timeout": timeout_seconds, "allowed_updates": ["message"]}
        if offset is not None:
            payload["offset"] = offset
        updates = await self._call("getUpdates", payload, timeout=timeout_seconds + 15)

        next_offset = offset
        messages: list[IncomingMessage] = []
        for update in updates or []:
            next_offset = max(next_offset or 0, int(update["update_id"]) + 1)
            message = update.get("message")
            if not message or "chat" not in message or "from" not in message:
                continue
            messages.append(IncomingMessage(
                chat_id=int(message["chat"]["id"]),
                user_id=int(message["from"]["id"]),
                text=message.get("text") or message.get("caption"),
                first_name=str(message["from"].get("first_name", "")),
                audio=_audio_of(message),
            ))
        return ReceivedBatch(next_offset=next_offset, messages=messages)

    async def send(self, chat_id: int, plain: str, html: str | None = None) -> None:
        if html is not None:
            try:
                await self._call("sendMessage", {
                    "chat_id": chat_id, "text": html, "parse_mode": "HTML",
                    "link_preview_options": {"is_disabled": True},
                })
                return
            except TelegramApiError as e:
                # Un HTML que Telegram no acepta no debe dejar a la persona sin respuesta.
                if "parse" not in str(e).lower():
                    raise
        await self._call("sendMessage", {
            "chat_id": chat_id, "text": plain, "link_preview_options": {"is_disabled": True},
        })

    async def show_typing(self, chat_id: int) -> None:
        await self._call("sendChatAction", {"chat_id": chat_id, "action": "typing"})

    async def download(self, file_id: str) -> bytes:
        info = await self._call("getFile", {"file_id": file_id})
        file_path = (info or {}).get("file_path")
        if not file_path:
            raise TelegramApiError("getFile: sin file_path (¿archivo de más de 20 MB?)")
        try:
            response = await self._http.get(f"{self._files}/{file_path}", timeout=60.0)
        except httpx.HTTPError as e:
            raise TelegramApiError(f"descarga: {type(e).__name__}") from None
        if response.status_code != 200:
            raise TelegramApiError(f"descarga: HTTP {response.status_code}")
        return response.content

    async def _call(self, method: str, payload: dict[str, Any], timeout: float = 30.0) -> Any:
        try:
            response = await self._http.post(f"{self._base}/{method}", json=payload, timeout=timeout)
        except httpx.HTTPError as e:
            raise TelegramApiError(f"{method}: {type(e).__name__}") from None
        try:
            body = response.json()
        except ValueError:
            raise TelegramApiError(f"{method}: HTTP {response.status_code} sin JSON") from None
        if not body.get("ok"):
            raise TelegramApiError(f"{method}: {body.get('description', response.status_code)}")
        return body.get("result")


def _audio_of(message: dict[str, Any]) -> AudioAttachment | None:
    """Nota de voz (`voice`, Opus en Ogg) o archivo de audio (`audio`, MP3/M4A...)."""
    item = message.get("voice") or message.get("audio")
    if not isinstance(item, dict) or not item.get("file_id"):
        return None
    return AudioAttachment(
        file_id=str(item["file_id"]),
        mime_type=str(item.get("mime_type") or "audio/ogg"),
        duration_seconds=int(item.get("duration") or 0),
        file_size=int(item.get("file_size") or 0),
    )
