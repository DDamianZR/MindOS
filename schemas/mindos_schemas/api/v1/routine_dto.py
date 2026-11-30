# DTOs API v1 — rutinas del agente (Fase 8)
from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field

RoutineStatus = Literal["pending_activation", "active", "paused", "archived"]


class RoutineDto(BaseModel):
    """
    Una tarea recurrente del agente: a la hora indicada ejecuta `prompt` como un turno del
    asistente y guarda el resultado. Las que crea el asistente nacen en `pending_activation`:
    solo corren cuando la persona las activa (human-in-the-loop). Nunca se borran: se archivan.
    """
    id: str
    title: str
    prompt: str = Field(..., description="Lo que el agente debe hacer en cada ejecución")
    schedule: str = Field(..., description="Expresión cron de 5 campos, p.ej. '0 9 * * 1' = lunes 9:00")
    schedule_description: str = Field(..., description="La expresión cron en español legible")
    timezone: str = Field(..., description="Zona horaria IANA en que se interpreta `schedule`")
    status: RoutineStatus
    created_by: Literal["assistant", "user"]
    created_at: datetime
    next_run_at: datetime | None = None
    last_run_at: datetime | None = None
    runs_count: int = 0
    cost_usd: float = Field(0.0, description="Costo estimado acumulado de sus ejecuciones")
    costed_runs: int = Field(0, description="Ejecuciones con uso registrado (las anteriores al registro no cuentan)")
    runs_per_month: float | None = Field(
        default=None, description="Cuántas veces dispara el horario en 30 días; nulo si no se pudo calcular"
    )
    estimated_monthly_usd: float | None = Field(
        default=None,
        description="Costo medio por ejecución × runs_per_month; nulo sin ejecuciones con costo o en demo",
    )


class RoutineRunDto(BaseModel):
    id: str
    routine_id: str
    started_at: datetime
    finished_at: datetime | None = None
    status: Literal["running", "ok", "error"]
    output: str = Field("", description="Texto final que produjo el agente (o el error legible)")
    duration_seconds: float | None = None
    input_tokens: int | None = Field(default=None, description="Nulo si la ejecución no tiene uso registrado")
    output_tokens: int | None = None
    cost_usd: float | None = None


class CreateRoutineRequest(BaseModel):
    title: str = Field(..., min_length=1, max_length=120)
    prompt: str = Field(..., min_length=1, max_length=4000)
    schedule: str = Field(..., description="Expresión cron de 5 campos")
    timezone: str | None = Field(default=None, description="IANA; nulo = la del servidor (ROUTINES_TIMEZONE)")


class RoutineListResponse(BaseModel):
    routines: list[RoutineDto]


class RoutineRunsResponse(BaseModel):
    runs: list[RoutineRunDto]
