from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any


@dataclass
class AssistantReply:
    """Un turno completo del asistente, ya reunido a partir del stream."""
    conversation_id: str
    text: str
    sources: list[dict[str, Any]] = field(default_factory=list)
    # Mensaje del evento `error` si el turno no terminó bien; el texto parcial puede venir igual.
    error: str | None = None


class ConversationNotFoundError(Exception):
    """La conversación ya no existe en Agents (p.ej. se reinició con el almacén en memoria)."""


class ConversationBusyError(Exception):
    """Esa conversación todavía está respondiendo un mensaje anterior."""


class AssistantUnavailableError(Exception):
    """No se pudo hablar con MindOS (Gateway caído, credencial inválida, error inesperado)."""


class AssistantPort(ABC):
    @abstractmethod
    async def reply(
        self, message: str, conversation_id: str | None, participant: str | None = None
    ) -> AssistantReply:
        """
        Envía un mensaje al asistente y devuelve el turno completo. Nulo abre conversación;
        `participant` (quién escribe) queda anotado en la conversación nueva.
        """
