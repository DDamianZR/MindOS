"""
El asistente de MindOS visto desde el canal: `POST /api/v1/agents/assistant/chat` por el Gateway.

La respuesta es un stream SSE (ver `agents/src/api/assistant_router.py`). Telegram no muestra
texto a medio escribir, así que aquí se junta el turno completo: texto, fuentes y error.
"""
import json
from collections.abc import AsyncIterator
from typing import Any

import httpx

from telegram.src.application.ports.assistant import (
    AssistantPort,
    AssistantReply,
    AssistantUnavailableError,
    ConversationBusyError,
    ConversationNotFoundError,
)

CHAT_PATH = "/api/v1/agents/assistant/chat"


class GatewayAssistant(AssistantPort):
    def __init__(self, http_client: httpx.AsyncClient, gateway_url: str, api_key: str):
        self._http = http_client
        self._url = gateway_url.rstrip("/") + CHAT_PATH
        self._api_key = api_key

    async def reply(
        self, message: str, conversation_id: str | None, participant: str | None = None
    ) -> AssistantReply:
        headers = {"X-Api-Key": self._api_key, "Accept": "text/event-stream"}
        payload = {
            "message": message,
            "conversation_id": conversation_id,
            "channel": "telegram",
            "participant": (participant or "")[:120] or None,
        }
        try:
            async with self._http.stream("POST", self._url, json=payload, headers=headers) as response:
                if response.status_code == 404 and conversation_id:
                    raise ConversationNotFoundError(conversation_id)
                if response.status_code == 409:
                    raise ConversationBusyError(conversation_id)
                if response.status_code >= 400:
                    await response.aread()
                    raise AssistantUnavailableError(f"El Gateway respondió HTTP {response.status_code}")
                return await collect_turn(response.aiter_lines())
        except httpx.HTTPError as e:
            raise AssistantUnavailableError(type(e).__name__) from e


async def collect_turn(lines: AsyncIterator[str]) -> AssistantReply:
    """Lee los eventos SSE de un turno y devuelve lo que la persona tiene que ver."""
    conversation_id: str | None = None
    parts: list[str] = []
    sources: list[dict[str, Any]] = []
    error: str | None = None

    async for event, data in _events(lines):
        if event == "conversation":
            conversation_id = data.get("conversation_id")
        elif event == "text":
            parts.append(str(data.get("text", "")))
        elif event == "restart":
            # El turno se reintenta desde cero: el texto parcial ya no vale.
            parts.clear()
        elif event == "tool_end":
            sources.extend(s for s in data.get("sources") or [] if isinstance(s, dict))
        elif event == "error":
            error = str(data.get("message") or "error desconocido")

    if not conversation_id:
        raise AssistantUnavailableError("El stream del asistente no trajo la conversación")
    return AssistantReply(conversation_id=conversation_id, text="".join(parts).strip(),
                          sources=sources, error=error)


async def _events(lines: AsyncIterator[str]) -> AsyncIterator[tuple[str, dict[str, Any]]]:
    event: str | None = None
    data_lines: list[str] = []
    async for line in lines:
        if line == "":
            if event and data_lines:
                yield event, _parse(data_lines)
            event, data_lines = None, []
        elif line.startswith("event:"):
            event = line[len("event:"):].strip()
        elif line.startswith("data:"):
            data_lines.append(line[len("data:"):].lstrip())
    if event and data_lines:
        yield event, _parse(data_lines)


def _parse(data_lines: list[str]) -> dict[str, Any]:
    try:
        data = json.loads("\n".join(data_lines))
    except json.JSONDecodeError:
        return {}
    return data if isinstance(data, dict) else {}
