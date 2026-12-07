import httpx
import pytest

from telegram.src.application.ports.transcriber import TranscriptionError
from telegram.src.infrastructure.adapters.gateway_transcriber import GatewayTranscriber


def _transcriber(handler) -> GatewayTranscriber:
    return GatewayTranscriber(httpx.AsyncClient(transport=httpx.MockTransport(handler)), "http://gw:8000/", "clave")


async def test_manda_el_audio_crudo_con_su_tipo_y_la_api_key():
    seen = {}

    def handler(request):
        seen.update(url=str(request.url), key=request.headers["x-api-key"],
                    type=request.headers["content-type"], body=request.content)
        return httpx.Response(200, json={"text": " Hola MindOS "})

    assert await _transcriber(handler).transcribe(b"OggS", "audio/ogg") == "Hola MindOS"
    assert seen == {"url": "http://gw:8000/api/v1/memory/transcribe", "key": "clave",
                    "type": "audio/ogg", "body": b"OggS"}


async def test_un_error_del_gateway_es_error_de_transcripcion():
    with pytest.raises(TranscriptionError):
        await _transcriber(lambda r: httpx.Response(422, json={"detail": "x"})).transcribe(b"a", "audio/ogg")
