"""Entrada HTTP al pipeline de ingestión, la que usa Comms cuando no hay Redis."""
import json

from fastapi.testclient import TestClient

from memory.src import main as memory_main


def _payload(**overrides):
    body = {
        "message_id": "m-1", "sender_id": "consola", "recipient_id": "mindos",
        "provider": "rest", "text": "Nota capturada sin Redis", "media_url": None, "metadata": {},
    }
    body.update(overrides)
    return body


def test_entrega_el_mismo_evento_que_el_consumidor_del_bus(monkeypatch):
    received = []

    async def fake_handle(event):
        received.append(event)

    monkeypatch.setattr(memory_main.pipeline_service, "handle_event", fake_handle)
    correlation = "0190f0a0-0000-7000-8000-000000000002"

    with TestClient(memory_main.app) as client:
        resp = client.post("/api/v1/memory/inbound", json=_payload(),
                           headers={"X-Correlation-Id": correlation})

    assert resp.status_code == 202
    assert resp.json() == {"status": "accepted", "message_id": "m-1"}
    assert len(received) == 1
    assert received[0]["correlation_id"] == correlation
    assert json.loads(received[0]["data"])["text"] == "Nota capturada sin Redis"


def test_un_evento_incompleto_se_rechaza_sin_llegar_al_pipeline(monkeypatch):
    received = []

    async def fake_handle(event):
        received.append(event)

    monkeypatch.setattr(memory_main.pipeline_service, "handle_event", fake_handle)

    with TestClient(memory_main.app) as client:
        resp = client.post("/api/v1/memory/inbound", json={"text": "sin remitente ni canal"})

    assert resp.status_code == 422
    assert received == []
