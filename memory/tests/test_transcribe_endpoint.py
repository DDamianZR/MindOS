"""`POST /api/v1/memory/transcribe`: el audio crudo entra, el texto sale, y nada se guarda."""
from fastapi.testclient import TestClient

from memory.src import main as memory_main
from memory.src.application.ports.stt import SttPort


class RecordingStt(SttPort):
    def __init__(self):
        self.calls: list[tuple[int, str]] = []

    async def transcribe(self, file_bytes: bytes, mime_type: str) -> str:
        self.calls.append((len(file_bytes), mime_type))
        return "Recuérdame entregar el TT1 el viernes"


def _client(monkeypatch) -> tuple[TestClient, RecordingStt]:
    stt = RecordingStt()
    monkeypatch.setattr(memory_main, "stt_provider", stt)
    return TestClient(memory_main.app), stt


def test_transcribe_returns_the_text(monkeypatch):
    client, stt = _client(monkeypatch)
    resp = client.post(
        "/api/v1/memory/transcribe", content=b"OggS-audio", headers={"Content-Type": "audio/ogg; codecs=opus"},
    )
    assert resp.status_code == 200, resp.text
    assert resp.json() == {"text": "Recuérdame entregar el TT1 el viernes"}
    assert stt.calls == [(10, "audio/ogg")]


def test_transcribe_rejects_what_is_not_audio(monkeypatch):
    client, stt = _client(monkeypatch)
    resp = client.post("/api/v1/memory/transcribe", content=b"{}", headers={"Content-Type": "application/json"})
    assert resp.status_code == 415
    assert stt.calls == []


def test_transcribe_rejects_empty_audio(monkeypatch):
    client, _ = _client(monkeypatch)
    resp = client.post("/api/v1/memory/transcribe", content=b"", headers={"Content-Type": "audio/ogg"})
    assert resp.status_code == 422
