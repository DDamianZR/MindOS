from abc import ABC, abstractmethod


class TranscriptionError(Exception):
    """No se pudo transcribir el audio (servicio caído, formato ilegible...)."""


class TranscriberPort(ABC):
    @abstractmethod
    async def transcribe(self, audio: bytes, mime_type: str) -> str:
        """Texto del audio; cadena vacía si no se entiende nada."""
