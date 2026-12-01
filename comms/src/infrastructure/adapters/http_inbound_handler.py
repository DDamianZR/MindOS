from typing import Any

import httpx
from mindos_common.context import get_correlation_id
from mindos_common.ids import new_id
from mindos_common.logging import get_logger
from mindos_schemas.events.v1.communication_events import MessageReceivedEventData

from comms.src.application.ports.communication import CommunicationInboundPort

logger = get_logger("http_inbound_handler")

MEMORY_INBOUND_PATH = "/api/v1/memory/inbound"


class HttpInboundHandler(CommunicationInboundPort):
    """
    Entrega el mismo `MessageReceivedEventData` que el bus, pero por HTTP directo al pipeline de
    ingestión de Memory. Es para el arranque local sin Redis (`scripts/dev_stack.py`); con Redis
    disponible se usa `EventBusInboundHandler`, que desacopla a Comms de la disponibilidad de Memory.
    """
    def __init__(self, http_client: httpx.AsyncClient, memory_url: str):
        self.http_client = http_client
        self.url = memory_url.rstrip("/") + MEMORY_INBOUND_PATH

    async def receive(
        self,
        provider: str,
        sender_id: str,
        recipient_id: str,
        text: str,
        message_id: str,
        media_url: str | None = None,
        metadata: dict[str, Any] | None = None,
    ) -> str:
        event_data = MessageReceivedEventData(
            message_id=message_id, sender_id=sender_id, recipient_id=recipient_id,
            provider=provider, text=text, media_url=media_url, metadata=metadata or {},
        )
        correlation_id = get_correlation_id() or new_id()
        response = await self.http_client.post(
            self.url,
            content=event_data.model_dump_json(),
            headers={"Content-Type": "application/json", "X-Correlation-Id": str(correlation_id)},
        )
        response.raise_for_status()
        logger.info(
            "Mensaje entrante entregado a Memory por HTTP", provider=provider, message_id=message_id,
            correlation_id=str(correlation_id),
        )
        return message_id
