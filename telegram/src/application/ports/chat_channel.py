from abc import ABC, abstractmethod
from dataclasses import dataclass, field


@dataclass
class AudioAttachment:
    """Una nota de voz o un archivo de audio adjunto; se descarga con `ChatChannelPort.download`."""
    file_id: str
    mime_type: str = "audio/ogg"
    duration_seconds: int = 0
    file_size: int = 0


@dataclass
class IncomingMessage:
    chat_id: int
    user_id: int
    # Nulo si el mensaje no trae texto (foto, nota de voz, sticker...).
    text: str | None
    first_name: str = ""
    audio: AudioAttachment | None = None


@dataclass
class ReceivedBatch:
    """Mensajes recibidos y el offset a pedir la próxima vez (confirma los ya leídos)."""
    next_offset: int | None
    messages: list[IncomingMessage] = field(default_factory=list)


class ChatChannelPort(ABC):
    @abstractmethod
    async def receive(self, offset: int | None, timeout_seconds: int) -> ReceivedBatch:
        """Espera mensajes nuevos hasta `timeout_seconds` (long polling)."""

    @abstractmethod
    async def send(self, chat_id: int, plain: str, html: str | None = None) -> None:
        """Envía un mensaje. Si el HTML no se puede interpretar, se reenvía como texto plano."""

    @abstractmethod
    async def show_typing(self, chat_id: int) -> None:
        """Muestra «escribiendo…» en el chat durante unos segundos."""

    @abstractmethod
    async def download(self, file_id: str) -> bytes:
        """Descarga un archivo adjunto (p.ej. una nota de voz)."""
