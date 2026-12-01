"""Captura sin Redis: Comms entrega el mismo evento a Memory por HTTP."""
import json

import httpx
from fastapi.testclient import TestClient

from comms.src import main as comms_main
from comms.src.infrastructure.adapters.http_inbound_handler import HttpInboundHandler


def _wire(monkeypatch, handler):
    client = httpx.AsyncClient(transport=httpx.MockTransport(handler))
    monkeypatch.setattr(comms_main, "inbound_handler", HttpInboundHandler(client, "http://memory:8001/"))


def test_captura_llega_a_memory_con_el_evento_y_la_correlacion(monkeypatch):
    seen = {}

    def handler(request: httpx.Request) -> httpx.Response:
        seen["url"] = str(request.url)
        seen["correlation"] = request.headers.get("x-correlation-id")
        seen["body"] = json.loads(request.content)
        return httpx.Response(202, json={"status": "accepted"})

    _wire(monkeypatch, handler)
    correlation = "0190f0a0-0000-7000-8000-000000000001"

    resp = TestClient(comms_main.app).post(
        "/api/v1/comms/inbound",
        json={"provider": "rest", "sender_id": "consola", "text": "Nota desde la consola"},
        headers={"X-Correlation-Id": correlation},
    )

    assert resp.status_code == 201
    assert seen["url"] == "http://memory:8001/api/v1/memory/inbound"
    assert seen["correlation"] == correlation
    assert seen["body"]["text"] == "Nota desde la consola"
    assert seen["body"]["provider"] == "rest"
    assert seen["body"]["message_id"] == resp.json()["message_id"]


def test_si_memory_no_responde_la_captura_falla_con_503(monkeypatch):
    def handler(request):
        raise httpx.ConnectError("sin conexión")

    _wire(monkeypatch, handler)

    resp = TestClient(comms_main.app).post(
        "/api/v1/comms/inbound", json={"provider": "rest", "sender_id": "consola", "text": "hola"},
    )

    assert resp.status_code == 503


def test_si_memory_rechaza_el_evento_la_captura_falla_con_503(monkeypatch):
    _wire(monkeypatch, lambda request: httpx.Response(422, json={"detail": "inválido"}))

    resp = TestClient(comms_main.app).post(
        "/api/v1/comms/inbound", json={"provider": "rest", "sender_id": "consola", "text": "hola"},
    )

    assert resp.status_code == 503
