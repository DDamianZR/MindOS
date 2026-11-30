"""Puerto para anotar el uso del asistente personal y leer sus agregados (Fase 8)."""
from abc import ABC, abstractmethod
from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class UsageTotals:
    input_tokens: int = 0
    output_tokens: int = 0
    cache_read_input_tokens: int = 0
    cache_creation_input_tokens: int = 0


@dataclass(frozen=True)
class ToolCount:
    key: str
    count: int


@dataclass(frozen=True)
class DayCount:
    """Un día UTC (`YYYY-MM-DD`) y cuántos turnos cayeron en él."""
    date: str
    turns: int


@dataclass(frozen=True)
class CostBreakdown:
    """`chat_usd + routines_usd` es el total; `failed_usd` es la parte de ese total en turnos fallidos."""
    chat_usd: float = 0.0
    routines_usd: float = 0.0
    failed_usd: float = 0.0


@dataclass(frozen=True)
class RoutineCost:
    """Uso acumulado de las ejecuciones de una rutina."""
    routine_id: str
    runs: int
    cost_usd: float
    input_tokens: int
    output_tokens: int


@dataclass(frozen=True)
class RunCost:
    """Uso de una ejecución de rutina."""
    run_id: str
    cost_usd: float
    input_tokens: int
    output_tokens: int
    duration_seconds: float


@dataclass(frozen=True)
class UsageSnapshot:
    """Agregados del asistente desde que arrancó el registro de uso."""
    since: str
    conversations: int  # solo las del chat
    turns: int  # chat y rutinas
    routine_turns: int
    failed_turns: int
    tool_calls: list[ToolCount]
    usage: UsageTotals
    cache_hit_ratio: float | None
    estimated_cost_usd: float
    cost_breakdown: CostBreakdown
    avg_turn_seconds: float | None
    turns_by_day: list[DayCount]


class UsageRecorderPort(ABC):
    """
    Anota cada turno cerrado del asistente y devuelve el uso acumulado desde el primer turno
    registrado. En memoria se reinicia con el servicio; en Postgres se conserva (Fase 9).
    """

    @abstractmethod
    async def record_turn(
        self,
        conversation_id: str,
        *,
        ok: bool,
        duration_seconds: float,
        tools: list[str],
        usage: dict[str, int] | None = None,
        at: datetime | None = None,
        routine_id: str | None = None,
        run_id: str | None = None,
    ) -> None:
        """
        Registra un turno ya cerrado.

        `ok` es falso si terminó en error. `tools` es el nombre de cada herramienta que
        terminó (`tool_end`), repetido si se usó más de una vez. `usage` trae las claves del
        evento `done` (input_tokens, output_tokens, cache_read_input_tokens,
        cache_creation_input_tokens); las que falten cuentan como 0. `at` nulo significa ahora.
        `routine_id` y `run_id` marcan el turno como una ejecución de rutina; nulos = chat.
        """

    @abstractmethod
    async def snapshot(self, model: str) -> UsageSnapshot:
        """
        Agregados para `/assistant/stats`.

        `model` elige la tarifa en USD por millón de tokens. `demo`, o un modelo sin tarifa,
        cuesta 0. `cache_hit_ratio` es cache_read / (input + cache_read + cache_creation),
        o nulo si ese denominador es 0.
        """

    @abstractmethod
    async def routine_costs(self, model: str) -> dict[str, RoutineCost]:
        """Uso acumulado por rutina, con la misma tarifa que `snapshot`. Sin turnos, no aparece."""

    @abstractmethod
    async def run_costs(self, model: str, routine_id: str) -> dict[str, RunCost]:
        """Uso de cada ejecución de `routine_id`, por id de ejecución."""
