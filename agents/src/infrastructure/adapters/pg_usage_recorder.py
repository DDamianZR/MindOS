"""
Uso del asistente en Postgres (Fase 9).

Los números coinciden con `InMemoryUsageRecorder`, pero salen de SQL y no hay tope de
turnos: es la historia completa y sigue ahí aunque el proceso arranque de nuevo.
"""
from collections.abc import Callable
from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone

from mindos_common.ids import new_id
from sqlalchemy import case, distinct, func, select, text
from sqlalchemy.ext.asyncio import AsyncSession

from agents.src.application.ports.usage_recorder import (
    CostBreakdown,
    DayCount,
    RoutineCost,
    RunCost,
    ToolCount,
    UsageRecorderPort,
    UsageSnapshot,
    UsageTotals,
)
from agents.src.infrastructure.adapters.in_memory_usage_recorder import (
    _DAY_WINDOW,
    _as_utc,
    _cache_hit_ratio,
    _estimated_cost_usd,
    _normalize_usage,
)
from agents.src.infrastructure.database.models import DbUsageTurn
from agents.src.infrastructure.database.session import SessionFactory

_USAGE_TABLE = DbUsageTurn.__tablename__


def _date_label(value: date | datetime | str) -> str:
    # `datetime` es subclase de `date`: hay que descartarlo antes o el isoformat trae la hora.
    if isinstance(value, datetime):
        return value.date().isoformat()
    if isinstance(value, date):
        return value.isoformat()
    return str(value)


@dataclass(frozen=True)
class _Totals:
    turns: int
    routine_turns: int
    failed_turns: int
    conversations: int
    usage: UsageTotals
    chat: UsageTotals
    routines: UsageTotals
    failed: UsageTotals
    avg_turn_seconds: float | None
    first_at: datetime | None


def _sum_if(predicate, column, label: str):
    return func.coalesce(func.sum(case((predicate, column), else_=0)), 0).label(label)


def _token_sums(predicate, prefix: str):
    return (
        _sum_if(predicate, DbUsageTurn.input_tokens, f"{prefix}_input"),
        _sum_if(predicate, DbUsageTurn.output_tokens, f"{prefix}_output"),
        _sum_if(predicate, DbUsageTurn.cache_read_input_tokens, f"{prefix}_cache_read"),
        _sum_if(predicate, DbUsageTurn.cache_creation_input_tokens, f"{prefix}_cache_creation"),
    )


def _usage_from(row, prefix: str) -> UsageTotals:
    return UsageTotals(
        input_tokens=int(getattr(row, f"{prefix}_input")),
        output_tokens=int(getattr(row, f"{prefix}_output")),
        cache_read_input_tokens=int(getattr(row, f"{prefix}_cache_read")),
        cache_creation_input_tokens=int(getattr(row, f"{prefix}_cache_creation")),
    )


def _usage_columns():
    return (
        func.coalesce(func.sum(DbUsageTurn.input_tokens), 0).label("input_tokens"),
        func.coalesce(func.sum(DbUsageTurn.output_tokens), 0).label("output_tokens"),
        func.coalesce(func.sum(DbUsageTurn.cache_read_input_tokens), 0).label("cache_read_input_tokens"),
        func.coalesce(
            func.sum(DbUsageTurn.cache_creation_input_tokens), 0
        ).label("cache_creation_input_tokens"),
    )


def _usage_of_row(row) -> UsageTotals:
    return UsageTotals(
        input_tokens=int(row.input_tokens),
        output_tokens=int(row.output_tokens),
        cache_read_input_tokens=int(row.cache_read_input_tokens),
        cache_creation_input_tokens=int(row.cache_creation_input_tokens),
    )


async def _totals(session: AsyncSession) -> _Totals:
    # El chat es lo que no tiene rutina: las dos partes suman el total de tokens.
    chat = DbUsageTurn.routine_id.is_(None)
    routines = DbUsageTurn.routine_id.is_not(None)
    failed = DbUsageTurn.ok.is_(False)
    row = (
        await session.execute(
            select(
                func.count().label("turns"),
                func.coalesce(
                    func.sum(case((routines, 1), else_=0)),
                    0,
                ).label("routine_turns"),
                func.coalesce(
                    func.sum(case((DbUsageTurn.ok.is_(False), 1), else_=0)),
                    0,
                ).label("failed_turns"),
                func.count(distinct(case((chat, DbUsageTurn.conversation_id)))).label("conversations"),
                func.coalesce(func.sum(DbUsageTurn.input_tokens), 0).label("input_tokens"),
                func.coalesce(func.sum(DbUsageTurn.output_tokens), 0).label("output_tokens"),
                func.coalesce(
                    func.sum(DbUsageTurn.cache_read_input_tokens), 0
                ).label("cache_read_input_tokens"),
                func.coalesce(
                    func.sum(DbUsageTurn.cache_creation_input_tokens), 0
                ).label("cache_creation_input_tokens"),
                *_token_sums(chat, "chat"),
                *_token_sums(routines, "routines"),
                *_token_sums(failed, "failed"),
                func.avg(DbUsageTurn.duration_seconds).label("avg_turn_seconds"),
                func.min(DbUsageTurn.at).label("first_at"),
            ).select_from(DbUsageTurn)
        )
    ).one()
    avg = row.avg_turn_seconds
    return _Totals(
        turns=int(row.turns),
        routine_turns=int(row.routine_turns),
        failed_turns=int(row.failed_turns),
        conversations=int(row.conversations),
        usage=_usage_of_row(row),
        chat=_usage_from(row, "chat"),
        routines=_usage_from(row, "routines"),
        failed=_usage_from(row, "failed"),
        avg_turn_seconds=None if avg is None else float(avg),
        first_at=row.first_at,
    )


async def _tool_counts(session: AsyncSession) -> list[ToolCount]:
    # Cada aparición cuenta, también las repetidas dentro del mismo turno.
    rows = await session.execute(
        text(
            f"""
            SELECT elem AS tool, COUNT(*) AS n
            FROM {_USAGE_TABLE}
            CROSS JOIN LATERAL jsonb_array_elements_text(tools) AS elem
            GROUP BY elem
            ORDER BY n DESC, elem ASC
            """
        )
    )
    return [ToolCount(key=str(row.tool), count=int(row.n)) for row in rows]


async def _turns_by_day(session: AsyncSession, today: datetime) -> list[DayCount]:
    # El día es el de UTC, no el de la zona de la sesión: si no, la serie de 14 días se corre.
    end = _as_utc(today).date()
    start = end - timedelta(days=_DAY_WINDOW - 1)
    rows = await session.execute(
        text(
            f"""
            SELECT CAST(gs AS date) AS day, COUNT(t.id) AS turn_count
            FROM generate_series(
                CAST(:start AS timestamp),
                CAST(:end AS timestamp),
                INTERVAL '1 day'
            ) AS gs
            LEFT JOIN {_USAGE_TABLE} AS t
              ON CAST(t.at AT TIME ZONE 'UTC' AS date) = CAST(gs AS date)
            GROUP BY gs
            ORDER BY gs
            """
        ),
        {
            "start": datetime(start.year, start.month, start.day),
            "end": datetime(end.year, end.month, end.day),
        },
    )
    return [
        DayCount(date=_date_label(row.day), turns=int(row.turn_count))
        for row in rows
    ]


class PgUsageRecorder(UsageRecorderPort):
    """Historia completa de turnos en `agent_usage_turns`. Una sesión corta por operación."""

    def __init__(
        self,
        session_factory: SessionFactory,
        clock: Callable[[], datetime] | None = None,
    ) -> None:
        self._sessions = session_factory
        self._clock = clock or (lambda: datetime.now(timezone.utc))
        # Si todavía no hay turnos, `since` es este instante (el recorder acaba de nacer).
        self._created_since = _as_utc(self._clock()).isoformat()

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
        totals = _normalize_usage(usage)
        moment = _as_utc(at or self._clock())
        async with self._sessions() as session:
            session.add(
                DbUsageTurn(
                    id=str(new_id()),
                    conversation_id=conversation_id,
                    at=moment,
                    ok=ok,
                    duration_seconds=float(duration_seconds),
                    tools=list(tools),
                    input_tokens=totals.input_tokens,
                    output_tokens=totals.output_tokens,
                    cache_read_input_tokens=totals.cache_read_input_tokens,
                    cache_creation_input_tokens=totals.cache_creation_input_tokens,
                    routine_id=routine_id,
                    run_id=run_id,
                )
            )
            await session.commit()

    async def snapshot(self, model: str) -> UsageSnapshot:
        async with self._sessions() as session:
            totals = await _totals(session)
            tool_calls = await _tool_counts(session)
            turns_by_day = await _turns_by_day(session, self._clock())
            await session.commit()
        # Con turnos, `since` es el `at` del más antiguo: un recorder nuevo (reinicio)
        # sigue contando desde el mismo momento, no desde que él se creó.
        since = (
            self._created_since
            if totals.first_at is None
            else _as_utc(totals.first_at).isoformat()
        )
        return UsageSnapshot(
            since=since,
            conversations=totals.conversations,
            turns=totals.turns,
            routine_turns=totals.routine_turns,
            failed_turns=totals.failed_turns,
            tool_calls=tool_calls,
            usage=totals.usage,
            cache_hit_ratio=_cache_hit_ratio(totals.usage),
            estimated_cost_usd=_estimated_cost_usd(model, totals.usage),
            cost_breakdown=CostBreakdown(
                chat_usd=_estimated_cost_usd(model, totals.chat),
                routines_usd=_estimated_cost_usd(model, totals.routines),
                failed_usd=_estimated_cost_usd(model, totals.failed),
            ),
            avg_turn_seconds=totals.avg_turn_seconds,
            turns_by_day=turns_by_day,
        )

    async def routine_costs(self, model: str) -> dict[str, RoutineCost]:
        async with self._sessions() as session:
            rows = (
                await session.execute(
                    select(
                        DbUsageTurn.routine_id,
                        func.count().label("runs"),
                        *_usage_columns(),
                    )
                    .where(DbUsageTurn.routine_id.is_not(None))
                    .group_by(DbUsageTurn.routine_id)
                )
            ).all()
            await session.commit()
        costs: dict[str, RoutineCost] = {}
        for row in rows:
            usage = _usage_of_row(row)
            routine_id = str(row.routine_id)
            costs[routine_id] = RoutineCost(
                routine_id=routine_id,
                runs=int(row.runs),
                cost_usd=_estimated_cost_usd(model, usage),
                input_tokens=usage.input_tokens,
                output_tokens=usage.output_tokens,
            )
        return costs

    async def run_costs(self, model: str, routine_id: str) -> dict[str, RunCost]:
        async with self._sessions() as session:
            rows = (
                await session.execute(
                    select(
                        DbUsageTurn.run_id,
                        func.coalesce(func.sum(DbUsageTurn.duration_seconds), 0).label("duration_seconds"),
                        *_usage_columns(),
                    )
                    .where(
                        DbUsageTurn.routine_id == routine_id,
                        DbUsageTurn.run_id.is_not(None),
                    )
                    .group_by(DbUsageTurn.run_id)
                )
            ).all()
            await session.commit()
        costs: dict[str, RunCost] = {}
        for row in rows:
            usage = _usage_of_row(row)
            run_id = str(row.run_id)
            costs[run_id] = RunCost(
                run_id=run_id,
                cost_usd=_estimated_cost_usd(model, usage),
                input_tokens=usage.input_tokens,
                output_tokens=usage.output_tokens,
                duration_seconds=float(row.duration_seconds),
            )
        return costs
