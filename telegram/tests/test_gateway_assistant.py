import json

import httpx
import pytest

from telegram.src.application.ports.assistant import (
    AssistantUnavailableError,
    ConversationBusyError,
    ConversationNotFoundError,
)
from telegram.src.infrastructure.adapters.gateway_assistant import GatewayAssistant


def _sse(*events: tuple[str, dict]) -> bytes:
    return "".join(
        f"event: {name}\ndata: {json.dumps(data, ensure_ascii=False)}\n\n" for name, data in events
    ).encode()


def _assistant(handler) -> GatewayAssistant:
    client = httpx.AsyncClient(transport=httpx.MockTransport(handler))
    return GatewayAssistant(client, "http://gateway:8000/", "clave-de-servicio")


async def test_junta_el_turno_completo_y_envia_la_api_key():
    seen = {}

    def handler(request: httpx.Request) -> httpx.Response:
        seen["url"] = str(request.url)
        seen["key"] = request.headers.get("x-api-key")
        seen["body"] = json.loads(request.content)
        return httpx.Response(200, headers={"content-type": "text/event-stream"}, content=_sse(
            ("conversation", {"conversation_id": "c-1"}),
            ("thinking", {"text": "pensando"}),
            ("text", {"text": "Tienes que entregar "}),
            ("tool_end", {"sources": [{"kind": "memory", "node_id": "n1", "title": "TT1"}]}),
            ("text", {"text": "el protocolo."}),
            ("done", {"stop_reason": "end_turn"}),
        ))

    reply = await _assistant(handler).reply("¿Qué entrego?", None, "Damián")

    assert seen["url"] == "http://gateway:8000/api/v1/agents/assistant/chat"
    assert seen["key"] == "clave-de-servicio"
    assert seen["body"] == {
        "message": "¿Qué entrego?", "conversation_id": None, "channel": "telegram", "participant": "Damián",
    }
    assert reply.conversation_id == "c-1"
    assert reply.text == "Tienes que entregar el protocolo."
    assert reply.sources == [{"kind": "memory", "node_id": "n1", "title": "TT1"}]
    assert reply.error is None


async def test_restart_descarta_el_texto_parcial():
    def handler(request):
        return httpx.Response(200, content=_sse(
            ("conversation", {"conversation_id": "c-1"}),
            ("text", {"text": "borrador"}),
            ("restart", {}),
            ("text", {"text": "definitivo"}),
            ("done", {}),
        ))

    assert (await _assistant(handler).reply("hola", "c-1")).text == "definitivo"


async def test_error_del_turno_viaja_en_la_respuesta():
    def handler(request):
        return httpx.Response(200, content=_sse(
            ("conversation", {"conversation_id": "c-1"}),
            ("error", {"message": "Se agotó el saldo de la API."}),
        ))

    reply = await _assistant(handler).reply("hola", None)
    assert reply.text == ""
    assert reply.error == "Se agotó el saldo de la API."


@pytest.mark.parametrize(("status", "conversation_id", "error"), [
    (404, "c-vieja", ConversationNotFoundError),
    (409, "c-1", ConversationBusyError),
    (401, None, AssistantUnavailableError),
    (502, None, AssistantUnavailableError),
])
async def test_errores_http(status, conversation_id, error):
    def handler(request):
        return httpx.Response(status, json={"detail": "x"})

    with pytest.raises(error):
        await _assistant(handler).reply("hola", conversation_id)


async def test_gateway_caido():
    def handler(request):
        raise httpx.ConnectError("sin conexión")

    with pytest.raises(AssistantUnavailableError):
        await _assistant(handler).reply("hola", None)
