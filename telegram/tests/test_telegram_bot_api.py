import json

import httpx
import pytest

from telegram.src.infrastructure.adapters.telegram_bot_api import TelegramApiError, TelegramBotApi

TOKEN = "123:secreto"


def _api(handler) -> TelegramBotApi:
    return TelegramBotApi(httpx.AsyncClient(transport=httpx.MockTransport(handler)), TOKEN)


async def test_receive_lee_mensajes_y_avanza_el_offset():
    def handler(request):
        assert request.url.path == f"/bot{TOKEN}/getUpdates"
        assert json.loads(request.content)["offset"] == 10
        return httpx.Response(200, json={"ok": True, "result": [
            {"update_id": 10, "message": {"chat": {"id": 5}, "from": {"id": 1001, "first_name": "Damián"},
                                          "text": "hola"}},
            {"update_id": 11, "edited_message": {"chat": {"id": 5}}},
            {"update_id": 12, "message": {"chat": {"id": 5}, "from": {"id": 1001}, "photo": []}},
        ]})

    batch = await _api(handler).receive(10, 1)

    assert batch.next_offset == 13
    assert [(m.chat_id, m.user_id, m.text) for m in batch.messages] == [(5, 1001, "hola"), (5, 1001, None)]


async def test_html_rechazado_se_reenvia_como_texto_plano():
    sent = []

    def handler(request):
        body = json.loads(request.content)
        sent.append(body)
        if body.get("parse_mode") == "HTML":
            return httpx.Response(400, json={"ok": False, "description": "Bad Request: can't parse entities"})
        return httpx.Response(200, json={"ok": True, "result": {}})

    await _api(handler).send(5, "**hola**", "<b>hola")

    assert [b["text"] for b in sent] == ["<b>hola", "**hola**"]


async def test_los_errores_no_filtran_el_token():
    def handler(request):
        raise httpx.ConnectError(f"no se pudo conectar a {request.url}")

    with pytest.raises(TelegramApiError) as error:
        await _api(handler).receive(None, 1)

    assert TOKEN not in str(error.value)
    assert error.value.__cause__ is None


async def test_receive_lee_notas_de_voz_y_audios():
    def handler(request):
        return httpx.Response(200, json={"ok": True, "result": [
            {"update_id": 1, "message": {"chat": {"id": 5}, "from": {"id": 1001},
                                         "voice": {"file_id": "v1", "mime_type": "audio/ogg", "duration": 4}}},
            {"update_id": 2, "message": {"chat": {"id": 5}, "from": {"id": 1001}, "caption": "resúmelo",
                                         "audio": {"file_id": "a1", "mime_type": "audio/mpeg", "file_size": 900}}},
        ]})

    batch = await _api(handler).receive(None, 1)

    voice, audio = batch.messages
    assert (voice.audio.file_id, voice.audio.mime_type, voice.audio.duration_seconds) == ("v1", "audio/ogg", 4)
    assert (audio.audio.file_id, audio.audio.mime_type, audio.text) == ("a1", "audio/mpeg", "resúmelo")


async def test_download_pide_la_ruta_y_baja_el_archivo():
    seen = []

    def handler(request):
        seen.append(request.url.path)
        if request.url.path.endswith("/getFile"):
            assert json.loads(request.content) == {"file_id": "v1"}
            return httpx.Response(200, json={"ok": True, "result": {"file_path": "voice/file_7.oga"}})
        return httpx.Response(200, content=b"OggS-audio")

    assert await _api(handler).download("v1") == b"OggS-audio"
    assert seen == [f"/bot{TOKEN}/getFile", f"/file/bot{TOKEN}/voice/file_7.oga"]
