import asyncio
import io

from faster_whisper import WhisperModel

from memory.src.application.ports.stt import SttPort


class FasterWhisperStt(SttPort):
    """
    Implementación real de SttPort (F3-T6) vía `faster-whisper` (CTranslate2), 100% local —
    sin llamadas a APIs externas de transcripción. El modelo se carga perezosamente en el
    primer uso (no en `__init__`): cargarlo de entrada bloquearía el arranque del servicio con
    una descarga/carga pesada aunque nunca llegue audio que transcribir.
    """
    def __init__(
        self,
        model_size: str = "small",
        device: str = "cpu",
        compute_type: str = "int8",
        language: str | None = None,
    ):
        self.model_size = model_size
        # Nulo = autodetección. Fijarlo ayuda con notas de voz cortas y modelos pequeños, que a
        # veces confunden el idioma en los primeros segundos.
        self.language = language or None
        self.device = device
        self.compute_type = compute_type
        self._model: WhisperModel | None = None

    def _get_model(self) -> WhisperModel:
        if self._model is None:
            self._model = WhisperModel(self.model_size, device=self.device, compute_type=self.compute_type)
        return self._model

    async def transcribe(self, file_bytes: bytes, mime_type: str) -> str:
        return await asyncio.to_thread(self._transcribe_sync, file_bytes, mime_type)

    def _transcribe_sync(self, file_bytes: bytes, mime_type: str) -> str:
        model = self._get_model()
        # Se decodifica desde memoria (PyAV detecta el formato: Ogg/Opus, MP3, M4A, WAV…). Un
        # archivo temporal abierto no se puede reabrir por nombre en Windows.
        segments, _info = model.transcribe(
            io.BytesIO(file_bytes), language=self.language, vad_filter=True
        )
        return " ".join(segment.text.strip() for segment in segments).strip()
