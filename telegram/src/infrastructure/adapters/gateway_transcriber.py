"""
Transcripción de notas de voz por el Gateway: `POST /api/v1/memory/transcribe`.

El audio viaja tal cual en el cuerpo, con su `Content-Type`. Memory lo transcribe en la misma
máquina (faster-whisper): la voz no sale a ningún servicio externo.
"""
import httpx

from telegram.src.application.ports.transcriber import TranscriberPort, TranscriptionError

TRANSCRIBE_PATH = "/api/v1/memory/transcribe"


class GatewayTranscriber(TranscriberPort):
    def __init__(self, http_client: httpx.AsyncClient, gateway_url: str, api_key: str):
        self._http = http_client
        self._url = gateway_url.rstrip("/") + TRANSCRIBE_PATH
        self._api_key = api_key

    async def transcribe(self, audio: bytes, mime_type: str) -> str:
        headers = {"X-Api-Key": self._api_key, "Content-Type": mime_type or "audio/ogg"}
        try:
            response = await self._http.post(self._url, content=audio, headers=headers)
        except httpx.HTTPError as e:
            raise TranscriptionError(type(e).__name__) from e
        if response.status_code >= 400:
            raise TranscriptionError(f"El Gateway respondió HTTP {response.status_code}")
        try:
            return str(response.json().get("text") or "").strip()
        except ValueError as e:
            raise TranscriptionError("Respuesta sin JSON") from e
