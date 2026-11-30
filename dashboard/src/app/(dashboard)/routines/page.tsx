"use client";

import { useCallback, useEffect, useId, useRef, useState } from "react";

import {
  Badge,
  Button,
  Callout,
  Card,
  EmptyState,
  ErrorNotice,
  PageHeader,
  SectionTitle,
  Skeleton,
  formatNumber,
  formatUsd,
} from "@/components/ui";
import {
  type Routine,
  type RoutineRun,
  activateRoutine,
  archiveRoutine,
  createRoutine,
  listRoutineRuns,
  listRoutines,
  pauseRoutine,
  routineErrorMessage,
  routineFormErrors,
  runRoutine,
} from "@/lib/routines-client";

const PRESETS = [
  { id: "daily", label: "Cada día a las 9:00", cron: "0 9 * * *" },
  { id: "monday", label: "Cada lunes a las 9:00", cron: "0 9 * * 1" },
  { id: "sunday", label: "Cada domingo a las 20:00", cron: "0 20 * * 0" },
  { id: "month", label: "El día 1 de cada mes a las 9:00", cron: "0 9 1 * *" },
  { id: "custom", label: "Personalizado", cron: "" },
] as const;

type PresetId = (typeof PRESETS)[number]["id"];
type BusyAction = "activate" | "pause" | "archive" | "run";

const FIELD =
  "w-full min-h-12 rounded-2xl border border-hairline-strong bg-paper px-4 py-3 text-body-sm text-obsidian placeholder:text-muted";

const CUSTOM_CRON_PREFIX = "según la expresión cron";

function browserTimeZone(): string | undefined {
  try {
    return Intl.DateTimeFormat().resolvedOptions().timeZone;
  } catch {
    return undefined;
  }
}

function zoneOrLocal(timeZone: string): string | undefined {
  try {
    new Intl.DateTimeFormat("es", { timeZone }).format(0);
    return timeZone;
  } catch {
    return undefined;
  }
}

/**
 * Día civil en la zona de la rutina. Restar milisegundos movería "mañana" cuando cambia la hora.
 */
function calendarDay(date: Date, timeZone: string | undefined): string {
  return new Intl.DateTimeFormat("en-CA", {
    timeZone,
    year: "numeric",
    month: "2-digit",
    day: "2-digit",
  }).format(date);
}

function formatWhen(iso: string, timeZone: string): { relative: string; absolute: string } | null {
  const date = new Date(iso);
  if (Number.isNaN(date.getTime())) return null;
  const zone = zoneOrLocal(timeZone);
  const clock: Intl.DateTimeFormatOptions = { hour: "2-digit", minute: "2-digit", hourCycle: "h23" };
  const absolute = new Intl.DateTimeFormat("es", {
    timeZone: zone,
    day: "numeric",
    month: "long",
    year: "numeric",
    ...clock,
  }).format(date);
  const time = new Intl.DateTimeFormat("es", { timeZone: zone, ...clock }).format(date);
  const dayDiff = Math.round(
    (Date.parse(`${calendarDay(date, zone)}T00:00:00Z`) - Date.parse(`${calendarDay(new Date(), zone)}T00:00:00Z`)) /
      86_400_000,
  );
  const relativeDay = new Intl.RelativeTimeFormat("es", { numeric: "auto" });
  let relative: string;
  if (Math.abs(dayDiff) <= 2) {
    relative = `${relativeDay.format(dayDiff, "day")} a las ${time}`;
  } else if (Math.abs(dayDiff) < 7) {
    const weekday = new Intl.DateTimeFormat("es", { timeZone: zone, weekday: "long" }).format(date);
    relative = `el ${weekday} a las ${time}`;
  } else {
    relative = relativeDay.format(dayDiff, "day");
  }
  return { relative, absolute };
}

function Metric({
  label,
  value,
  detail,
  muted = false,
}: {
  label: string;
  value: string;
  detail?: string;
  muted?: boolean;
}) {
  return (
    <div className="min-w-0">
      <p className="mono-label text-muted">{label}</p>
      <p className={`mt-1 text-body break-words tabular-nums ${muted ? "text-slate" : "text-obsidian"}`}>{value}</p>
      {detail && <p className="mt-1 text-caption break-words text-slate">{detail}</p>}
    </div>
  );
}

function WhenMetric({
  label,
  iso,
  timeZone,
  empty,
  paused = false,
}: {
  label: string;
  iso: string | null;
  timeZone: string;
  empty: string;
  paused?: boolean;
}) {
  if (paused) return <Metric label={label} value="En pausa" muted />;
  const when = iso ? formatWhen(iso, timeZone) : null;
  if (!when) return <Metric label={label} value={empty} muted />;
  return <Metric label={label} value={when.relative} detail={when.absolute} />;
}

function customCronExpression(routine: Routine): string | null {
  const description = routine.schedule_description.trim();
  if (!description.toLocaleLowerCase("es").startsWith(CUSTOM_CRON_PREFIX)) return null;
  return description.slice(CUSTOM_CRON_PREFIX.length).trim() || routine.schedule;
}

function ScheduleBlock({ routine }: { routine: Routine }) {
  const expression = customCronExpression(routine);
  if (expression) {
    return (
      <div className="mt-4 min-w-0">
        <p className="mono-label text-muted">Horario personalizado</p>
        <p className="mt-1 font-mono text-body-sm break-words text-obsidian">{expression}</p>
      </div>
    );
  }
  return <p className="mt-4 text-body text-slate">{routine.schedule_description}</p>;
}

function runsLabel(count: number): string {
  return count === 1 ? "1 ejecución" : `${formatNumber(count)} ejecuciones`;
}

function roundedMonthlyRuns(value: number | null | undefined): number | null {
  if (typeof value !== "number" || !Number.isFinite(value) || value < 0) return null;
  return Math.round(value);
}

function costedDetail(count: number): string {
  if (count <= 0) return "Aún sin ejecuciones con costo";
  return count === 1 ? "en 1 ejecución" : `en ${formatNumber(count)} ejecuciones`;
}

function monthlyEstimateValue(routine: Routine): string {
  if (routine.estimated_monthly_usd != null) return formatUsd(routine.estimated_monthly_usd);
  if (routine.runs_per_month != null) return "Se calcula tras la primera ejecución";
  return "Aún sin estimación";
}

function monthlyEstimateDetail(routine: Routine): string | undefined {
  const count = roundedMonthlyRuns(routine.runs_per_month);
  if (count === null) return undefined;
  return count === 1 ? "≈ 1 ejecución al mes" : `≈ ${formatNumber(count)} ejecuciones al mes`;
}

function cadenceText(runsPerMonth: number | null | undefined): string | null {
  const count = roundedMonthlyRuns(runsPerMonth);
  if (count === null) return null;
  return count === 1 ? "Correría una vez al mes." : `Correría unas ${formatNumber(count)} veces al mes.`;
}

function FrequencyNotice({ routine }: { routine: Routine }) {
  const runs = routine.runs_per_month;
  if (typeof runs !== "number" || !Number.isFinite(runs) || !(runs > 1000)) return null;
  const monthly = routine.estimated_monthly_usd;
  return (
    <div className="mt-5">
      <Callout className="tabular-nums">
        Este horario corre muy seguido: unas {formatNumber(Math.round(runs))} veces al mes.
        {monthly != null && <> Con lo que cuesta cada ejecución, serían unos {formatUsd(monthly)} al mes.</>}
      </Callout>
    </div>
  );
}

function replaceRoutine(list: Routine[], next: Routine): Routine[] {
  if (next.status === "archived") return list.filter((item) => item.id !== next.id);
  const exists = list.some((item) => item.id === next.id);
  if (!exists) return [next, ...list];
  return list.map((item) => (item.id === next.id ? next : item));
}

function FieldError({ id, message }: { id: string; message?: string }) {
  if (!message) return null;
  return (
    <div id={id} className="mt-2">
      <ErrorNotice>{message}</ErrorNotice>
    </div>
  );
}

function RunOutput({ output }: { output: string }) {
  const [expanded, setExpanded] = useState(false);
  const long = output.split("\n").length > 12 || output.length > 320;
  if (!output.trim()) {
    return <p className="text-body-sm text-slate">Esta ejecución no dejó texto.</p>;
  }
  return (
    <div>
      <p className={`whitespace-pre-wrap text-body-sm text-obsidian ${!expanded && long ? "line-clamp-12" : ""}`}>
        {output}
      </p>
      {long && (
        <Button
          type="button"
          variant="ghost"
          className="mt-3"
          aria-expanded={expanded}
          onClick={() => setExpanded((value) => !value)}
        >
          {expanded ? "Ver menos" : "Ver todo"}
        </Button>
      )}
    </div>
  );
}

const RUN_STATUS: Record<RoutineRun["status"], string> = {
  running: "En curso",
  ok: "Completada",
  error: "Con un problema",
};

function formatRunDuration(seconds: number): string {
  if (seconds < 60) {
    const digits = seconds < 10 ? 1 : 0;
    const text = new Intl.NumberFormat("es", {
      minimumFractionDigits: digits,
      maximumFractionDigits: digits,
    }).format(seconds);
    return `${text} s`;
  }
  const total = Math.round(seconds);
  const minutes = Math.floor(total / 60);
  const rest = total % 60;
  if (rest === 0) return `${formatNumber(minutes)} min`;
  return `${formatNumber(minutes)} min ${rest} s`;
}

function runSummary(run: RoutineRun): string {
  const parts = [RUN_STATUS[run.status]];
  if (run.duration_seconds != null) parts.push(formatRunDuration(run.duration_seconds));
  if (run.input_tokens != null && run.output_tokens != null) {
    parts.push(`${formatNumber(run.input_tokens + run.output_tokens)} tokens`);
  }
  if (run.cost_usd != null) parts.push(formatUsd(run.cost_usd));
  return parts.join(" · ");
}

function RoutineRuns({ routineId, timeZone, refreshKey }: { routineId: string; timeZone: string; refreshKey: number }) {
  const [runs, setRuns] = useState<RoutineRun[] | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);
  const openRef = useRef(false);
  const ticket = useRef(0);

  const load = useCallback(async () => {
    const current = ++ticket.current;
    setLoading(true);
    setError(null);
    try {
      const data = await listRoutineRuns(routineId);
      if (current !== ticket.current) return;
      setRuns(data.runs);
    } catch (err) {
      if (current !== ticket.current) return;
      setError(routineErrorMessage(err, "No se pudieron cargar las ejecuciones. Ábrelas de nuevo en un momento."));
    } finally {
      if (current === ticket.current) setLoading(false);
    }
  }, [routineId]);

  useEffect(() => {
    // El panel ya está abierto: hay que volver a pedir las ejecuciones tras "Ejecutar ahora".
    if (!openRef.current || refreshKey === 0) return;
    void load();
  }, [refreshKey, load]);

  return (
    <details
      className="mt-6 border-t border-hairline pt-4"
      onToggle={(event) => {
        const open = event.currentTarget.open;
        openRef.current = open;
        if (open) void load();
      }}
    >
      <summary className="flex min-h-11 cursor-pointer items-center text-body-sm text-slate">Ver ejecuciones</summary>
      <div className="mt-3 space-y-4">
        {loading && (
          <>
            <p role="status" className="sr-only">
              Cargando ejecuciones.
            </p>
            <Skeleton className="h-16 w-full" />
          </>
        )}
        {error && <ErrorNotice>{error}</ErrorNotice>}
        {runs && runs.length === 0 && !loading && (
          <p className="text-body-sm text-slate">Todavía no hay ejecuciones.</p>
        )}
        {runs && runs.length > 0 && (
          <ul className="divide-y divide-hairline">
            {runs.map((run) => {
              const when = formatWhen(run.started_at, timeZone);
              return (
                <li key={run.id} className="py-4 first:pt-0">
                  <p className="text-body text-obsidian">{when ? when.relative : "Fecha no disponible"}</p>
                  {when && <p className="mt-1 text-caption text-muted">{when.absolute}</p>}
                  <p className="mt-1 text-caption break-words text-slate tabular-nums">{runSummary(run)}</p>
                  <div className="mt-2">
                    <RunOutput output={run.output} />
                  </div>
                </li>
              );
            })}
          </ul>
        )}
      </div>
    </details>
  );
}

function RoutineActions({
  routine,
  busy,
  confirming,
  onActivate,
  onPause,
  onAskArchive,
  onConfirmArchive,
  onCancelArchive,
  onRun,
}: {
  routine: Routine;
  busy: BusyAction | null;
  confirming: boolean;
  onActivate: () => void;
  onPause: () => void;
  onAskArchive: () => void;
  onConfirmArchive: () => void;
  onCancelArchive: () => void;
  onRun: () => void;
}) {
  const disabled = busy !== null;
  return (
    <div className="mt-4 flex flex-wrap items-center gap-2">
      <Button type="button" variant="ghost" disabled={disabled} onClick={onRun}>
        {busy === "run" ? "Ejecutando…" : "Ejecutar ahora"}
      </Button>
      {routine.status === "active" ? (
        <Button type="button" variant="ghost" disabled={disabled} onClick={onPause}>
          {busy === "pause" ? "Pausando…" : "Pausar"}
        </Button>
      ) : (
        <Button type="button" disabled={disabled} onClick={onActivate}>
          {busy === "activate" ? "Activando…" : "Activar"}
        </Button>
      )}
      {confirming ? (
        <div className="basis-full rounded-2xl bg-wash p-4">
          <p className="text-body-sm text-obsidian">
            ¿Archivar esta rutina? Dejará de correr y no aparecerá en la lista.
          </p>
          <div className="mt-3 flex flex-wrap gap-2">
            <Button type="button" variant="solid" disabled={disabled} onClick={onConfirmArchive}>
              {busy === "archive" ? "Archivando…" : "Archivar"}
            </Button>
            <Button type="button" variant="ghost" disabled={disabled} onClick={onCancelArchive}>
              Cancelar
            </Button>
          </div>
        </div>
      ) : (
        <Button type="button" variant="ghost" disabled={disabled} onClick={onAskArchive}>
          Archivar
        </Button>
      )}
    </div>
  );
}

function NewRoutineForm({ onCreated }: { onCreated: (routine: Routine) => void }) {
  const baseId = useId();
  const titleRef = useRef<HTMLInputElement>(null);
  const promptRef = useRef<HTMLTextAreaElement>(null);
  const firstWhenRef = useRef<HTMLInputElement>(null);
  const scheduleRef = useRef<HTMLInputElement>(null);
  const [title, setTitle] = useState("");
  const [prompt, setPrompt] = useState("");
  const [preset, setPreset] = useState<PresetId | "">("");
  const [cron, setCron] = useState("");
  const [errors, setErrors] = useState<ReturnType<typeof routineFormErrors>>({});
  const [submitting, setSubmitting] = useState(false);

  useEffect(() => {
    titleRef.current?.focus();
  }, []);

  const titleErrorId = `${baseId}-title-error`;
  const promptErrorId = `${baseId}-prompt-error`;
  const scheduleErrorId = `${baseId}-schedule-error`;
  const cronHelpId = `${baseId}-cron-help`;

  function localErrors(): ReturnType<typeof routineFormErrors> {
    const next: ReturnType<typeof routineFormErrors> = {};
    const cleanTitle = title.trim();
    const cleanPrompt = prompt.trim();
    if (!cleanTitle) next.title = "Escribe un título.";
    else if (cleanTitle.length > 120) next.title = "El título admite hasta 120 caracteres.";
    if (!cleanPrompt) next.prompt = "Escribe qué debe hacer el agente.";
    else if (cleanPrompt.length > 4000) next.prompt = "Ese texto admite hasta 4000 caracteres.";
    if (!preset) next.schedule = "Elige cuándo debe correr.";
    else if (preset === "custom") {
      const expression = cron.trim();
      if (!expression) next.schedule = "Escribe la expresión cron.";
      else if (expression.split(/\s+/).length !== 5) {
        next.schedule = "Hacen falta cinco campos separados por espacios. Por ejemplo, 30 18 * * 5.";
      }
    }
    return next;
  }

  function focusFirst(next: ReturnType<typeof routineFormErrors>) {
    if (next.title) titleRef.current?.focus();
    else if (next.prompt) promptRef.current?.focus();
    else if (next.schedule && preset === "custom") scheduleRef.current?.focus();
    else if (next.schedule) firstWhenRef.current?.focus();
  }

  async function handleSubmit(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const next = localErrors();
    if (next.title || next.prompt || next.schedule) {
      setErrors(next);
      focusFirst(next);
      return;
    }
    const chosen = PRESETS.find((item) => item.id === preset);
    const schedule = preset === "custom" ? cron.trim() : chosen?.cron ?? "";
    setSubmitting(true);
    setErrors({});
    try {
      const created = await createRoutine({
        title: title.trim(),
        prompt: prompt.trim(),
        schedule,
        timezone: browserTimeZone() ?? null,
      });
      onCreated(created);
    } catch (err) {
      const parsed = routineFormErrors(err);
      setErrors(parsed);
      focusFirst(parsed);
    } finally {
      setSubmitting(false);
    }
  }

  return (
    <Card>
      <div id={`${baseId}-heading`}>
        <SectionTitle>Nueva rutina</SectionTitle>
      </div>
      <form noValidate aria-labelledby={`${baseId}-heading`} onSubmit={handleSubmit} className="max-w-[40rem]">
        {errors.form && (
          <div className="mb-4">
            <ErrorNotice>{errors.form}</ErrorNotice>
          </div>
        )}
        <div className="mb-4">
          <label htmlFor={`${baseId}-title`} className="mono-label mb-2 block text-muted">
            Título
          </label>
          <input
            ref={titleRef}
            id={`${baseId}-title`}
            name="title"
            value={title}
            required
            maxLength={120}
            aria-required="true"
            aria-invalid={errors.title ? true : undefined}
            aria-describedby={errors.title ? titleErrorId : undefined}
            onChange={(event) => {
              const value = event.target.value;
              setTitle(value);
              setErrors((current) => (current.title ? { ...current, title: value.trim() ? undefined : current.title } : current));
            }}
            className={FIELD}
          />
          <FieldError id={titleErrorId} message={errors.title} />
        </div>
        <div className="mb-4">
          <label htmlFor={`${baseId}-prompt`} className="mono-label mb-2 block text-muted">
            Qué debe hacer
          </label>
          <textarea
            ref={promptRef}
            id={`${baseId}-prompt`}
            name="prompt"
            value={prompt}
            required
            maxLength={4000}
            rows={4}
            aria-required="true"
            aria-invalid={errors.prompt ? true : undefined}
            aria-describedby={errors.prompt ? promptErrorId : undefined}
            onChange={(event) => {
              const value = event.target.value;
              setPrompt(value);
              setErrors((current) =>
                current.prompt ? { ...current, prompt: value.trim() ? undefined : current.prompt } : current,
              );
            }}
            className={`${FIELD} min-h-28 resize-y`}
          />
          <FieldError id={promptErrorId} message={errors.prompt} />
        </div>
        <fieldset
          className="mb-5 min-w-0 border-0 p-0"
          aria-invalid={errors.schedule && preset !== "custom" ? true : undefined}
          aria-describedby={errors.schedule && preset !== "custom" ? scheduleErrorId : undefined}
        >
          <legend className="mono-label mb-3 block text-muted">Cuándo</legend>
          <div className="flex flex-wrap gap-2">
            {PRESETS.map((item, index) => (
              <label
                key={item.id}
                className="relative inline-flex min-h-11 cursor-pointer items-center rounded-full border border-transparent bg-wash px-4 text-body-sm text-obsidian has-[:checked]:bg-obsidian has-[:checked]:text-paper has-[:focus-visible]:outline-2 has-[:focus-visible]:outline-offset-2 has-[:focus-visible]:outline-solid has-[:focus-visible]:outline-iris forced-colors:border forced-colors:border-[ButtonText] forced-colors:has-[:checked]:outline-2 forced-colors:has-[:checked]:outline-[CanvasText]"
              >
                <input
                  ref={index === 0 ? firstWhenRef : undefined}
                  type="radio"
                  name={`${baseId}-when`}
                  value={item.id}
                  checked={preset === item.id}
                  onChange={() => {
                    setPreset(item.id);
                    setErrors((current) => ({ ...current, schedule: undefined }));
                  }}
                  className="sr-only focus-visible:outline-none"
                />
                {item.label}
              </label>
            ))}
          </div>
          {preset === "custom" && (
            <div className="mt-3">
              <label htmlFor={`${baseId}-schedule`} className="mono-label mb-2 block text-muted">
                Expresión cron
              </label>
              <input
                ref={scheduleRef}
                id={`${baseId}-schedule`}
                name="schedule"
                value={cron}
                required
                autoComplete="off"
                autoCorrect="off"
                autoCapitalize="none"
                spellCheck={false}
                aria-invalid={errors.schedule ? true : undefined}
                aria-describedby={errors.schedule ? `${cronHelpId} ${scheduleErrorId}` : cronHelpId}
                onChange={(event) => {
                  const value = event.target.value;
                  setCron(value);
                  setErrors((current) => {
                    if (!current.schedule) return current;
                    const fields = value.trim().split(/\s+/).filter(Boolean);
                    return fields.length === 5 ? { ...current, schedule: undefined } : current;
                  });
                }}
                className={`${FIELD} font-mono`}
              />
              <FieldError id={scheduleErrorId} message={errors.schedule} />
              <p id={cronHelpId} className="mt-2 text-caption text-slate">
                Cinco campos separados por espacios: minuto, hora, día del mes, mes y día de la semana. Por ejemplo, 30
                18 * * 5.
              </p>
            </div>
          )}
          {preset !== "custom" && <FieldError id={scheduleErrorId} message={errors.schedule} />}
        </fieldset>
        <Button type="submit" disabled={submitting} aria-busy={submitting}>
          {submitting ? "Creando…" : "Crear rutina"}
        </Button>
      </form>
    </Card>
  );
}

export default function RoutinesPage() {
  const [routines, setRoutines] = useState<Routine[] | null>(null);
  const [loadError, setLoadError] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);
  const [formOpen, setFormOpen] = useState(false);
  const [status, setStatus] = useState<string | null>(null);
  const [busy, setBusy] = useState<{ id: string; action: BusyAction } | null>(null);
  const [cardErrors, setCardErrors] = useState<Record<string, string>>({});
  const [notices, setNotices] = useState<Record<string, string>>({});
  const [confirmId, setConfirmId] = useState<string | null>(null);
  const [refreshKeys, setRefreshKeys] = useState<Record<string, number>>({});
  const statusRef = useRef<HTMLParagraphElement>(null);

  function load() {
    setLoading(true);
    setLoadError(null);
    listRoutines()
      .then((data) => setRoutines(data.routines.filter((routine) => routine.status !== "archived")))
      .catch((err) =>
        setLoadError(routineErrorMessage(err, "No se pudieron cargar las rutinas. Revisa la conexión e inténtalo de nuevo.")),
      )
      .finally(() => setLoading(false));
  }

  // Al entrar se pide la lista. El estado de carga ya está puesto, antes de que responda el Gateway.
  useEffect(load, []);

  function announce(message: string, moveFocus = false) {
    setStatus(message);
    if (moveFocus) requestAnimationFrame(() => statusRef.current?.focus());
  }

  async function mutate(id: string, action: BusyAction, run: () => Promise<Routine>, success: string) {
    setBusy({ id, action });
    setCardErrors((current) => ({ ...current, [id]: "" }));
    try {
      const next = await run();
      setRoutines((current) => (current ? replaceRoutine(current, next) : [next]));
      if (action === "archive") setConfirmId(null);
      announce(success, action === "archive");
    } catch (err) {
      setCardErrors((current) => ({
        ...current,
        [id]: routineErrorMessage(err, "No se pudo completar la acción. Inténtalo de nuevo."),
      }));
    } finally {
      setBusy(null);
    }
  }

  async function handleRun(id: string) {
    setBusy({ id, action: "run" });
    setCardErrors((current) => ({ ...current, [id]: "" }));
    try {
      await runRoutine(id);
      setNotices((current) => ({
        ...current,
        [id]: "Se pidió ejecutarla ahora. El resultado aparecerá en las ejecuciones.",
      }));
      setRefreshKeys((current) => ({ ...current, [id]: (current[id] ?? 0) + 1 }));
      announce("Se pidió ejecutar la rutina.");
    } catch (err) {
      setCardErrors((current) => ({
        ...current,
        [id]: routineErrorMessage(err, "No se pudo ejecutar la rutina. Inténtalo de nuevo."),
      }));
    } finally {
      setBusy(null);
    }
  }

  const visible = routines ?? [];
  const pending = visible.filter((routine) => routine.status === "pending_activation");
  const own = visible.filter((routine) => routine.status !== "pending_activation");
  const isEmpty = routines !== null && visible.length === 0;

  return (
    <>
      <PageHeader
        title="Rutinas"
        continuation="lo que el agente hace por ti cada cierto tiempo"
        description="Tareas que el agente ejecuta solo, a la hora que indiques. Las que propone el asistente no corren hasta que las actives."
        actions={
          visible.length > 0 ? (
            <Button
              type="button"
              variant="ghost"
              aria-expanded={formOpen}
              aria-controls="nueva-rutina"
              onClick={() => setFormOpen((open) => !open)}
            >
              Nueva rutina
            </Button>
          ) : undefined
        }
      />

      <p ref={statusRef} tabIndex={-1} role="status" className={status ? "mb-8 text-body-sm text-obsidian" : "sr-only"}>
        {status}
      </p>

      {loading && (
        <div className="space-y-3">
          <p role="status" className="sr-only">
            Cargando rutinas.
          </p>
          <Skeleton className="h-64 w-full" />
          <Skeleton className="h-64 w-full" />
        </div>
      )}

      {loadError && (
        <div className="space-y-3">
          <ErrorNotice>{loadError}</ErrorNotice>
          <Button type="button" variant="ghost" onClick={load}>
            Reintentar
          </Button>
        </div>
      )}

      {isEmpty && (
        <EmptyState
          title="Todavía no hay rutinas."
          action={
            <Button type="button" onClick={() => setFormOpen(true)}>
              Nueva rutina
            </Button>
          }
        >
          Pídele al asistente algo como «cada lunes a las 9 resúmeme las decisiones pendientes», o crea una aquí.
        </EmptyState>
      )}

      {formOpen && (
        <div id="nueva-rutina" className={isEmpty ? "mt-8" : undefined}>
          <NewRoutineForm
            onCreated={(routine) => {
              setRoutines((current) => replaceRoutine(current ?? [], routine));
              setFormOpen(false);
              announce("Rutina creada");
            }}
          />
        </div>
      )}

      {pending.length > 0 && (
        <section className="mt-16" aria-labelledby="rutinas-propuestas">
          <div id="rutinas-propuestas">
            <SectionTitle>Esperan tu visto bueno</SectionTitle>
          </div>
          <Callout className="mb-6">Las que propone el asistente no corren hasta que las actives.</Callout>
          <ul className="space-y-4">
            {pending.map((routine) => {
              const cardBusy = busy?.id === routine.id ? busy.action : null;
              const cadence = cadenceText(routine.runs_per_month);
              return (
                <Card key={routine.id} as="li">
                  <div className="flex flex-wrap items-start justify-between gap-x-4 gap-y-3">
                    <h3 className="serif-title min-w-0 text-[26px] leading-tight text-obsidian">{routine.title}</h3>
                    <Badge tone="agente">Propuesta por el asistente</Badge>
                  </div>
                  <p className="mt-4 whitespace-pre-wrap text-body break-words text-obsidian">{routine.prompt}</p>
                  <ScheduleBlock routine={routine} />
                  <p className="mt-1 font-mono text-mono-sm text-muted">{routine.timezone}</p>
                  {cadence && (
                    <p className="mt-3 text-body-sm break-words text-slate tabular-nums">{cadence}</p>
                  )}
                  <FrequencyNotice routine={routine} />
                  {cardErrors[routine.id] && (
                    <div className="mt-3">
                      <ErrorNotice>{cardErrors[routine.id]}</ErrorNotice>
                    </div>
                  )}
                  <div className="mt-5 flex flex-wrap gap-2">
                    <Button
                      type="button"
                      disabled={cardBusy !== null}
                      onClick={() => mutate(routine.id, "activate", () => activateRoutine(routine.id), "Rutina activada.")}
                    >
                      {cardBusy === "activate" ? "Activando…" : "Activar"}
                    </Button>
                    {confirmId === routine.id ? (
                      <div className="basis-full rounded-2xl bg-wash p-4">
                        <p className="text-body-sm text-obsidian">
                          ¿Archivar esta rutina? Dejará de correr y no aparecerá en la lista.
                        </p>
                        <div className="mt-3 flex flex-wrap gap-2">
                          <Button
                            type="button"
                            variant="solid"
                            disabled={cardBusy !== null}
                            onClick={() => mutate(routine.id, "archive", () => archiveRoutine(routine.id), "Rutina archivada.")}
                          >
                            {cardBusy === "archive" ? "Archivando…" : "Archivar"}
                          </Button>
                          <Button type="button" variant="ghost" disabled={cardBusy !== null} onClick={() => setConfirmId(null)}>
                            Cancelar
                          </Button>
                        </div>
                      </div>
                    ) : (
                      <Button type="button" variant="ghost" disabled={cardBusy !== null} onClick={() => setConfirmId(routine.id)}>
                        Archivar
                      </Button>
                    )}
                  </div>
                </Card>
              );
            })}
          </ul>
        </section>
      )}

      {own.length > 0 && (
        <section className="mt-16 md:mt-24" aria-labelledby="tus-rutinas" data-guia="rutinas-lista">
          <div id="tus-rutinas">
            <SectionTitle>Tus rutinas</SectionTitle>
          </div>
          <ul className="space-y-4">
            {own.map((routine) => {
              const cardBusy = busy?.id === routine.id ? busy.action : null;
              return (
                <Card key={routine.id} as="li">
                  <div className="flex flex-wrap items-start justify-between gap-x-4 gap-y-3">
                    <h3 className="serif-title min-w-0 text-[26px] leading-tight text-obsidian">{routine.title}</h3>
                    {routine.status === "active" ? (
                      <Badge tone="actividad">Activa</Badge>
                    ) : (
                      <Badge>En pausa</Badge>
                    )}
                  </div>
                  <ScheduleBlock routine={routine} />
                  <p className="mt-1 font-mono text-mono-sm text-muted">{routine.timezone}</p>
                  <div className="mt-6 grid min-w-0 grid-cols-2 gap-x-4 gap-y-5 lg:grid-cols-4">
                    <WhenMetric
                      label="Próxima ejecución"
                      iso={routine.next_run_at}
                      timeZone={routine.timezone}
                      empty="Sin próxima ejecución"
                      paused={routine.status === "paused"}
                    />
                    <WhenMetric
                      label="Última ejecución"
                      iso={routine.last_run_at}
                      timeZone={routine.timezone}
                      empty="Todavía no se ha ejecutado"
                    />
                    <Metric
                      label="Costo hasta ahora"
                      value={formatUsd(routine.cost_usd ?? 0)}
                      detail={costedDetail(routine.costed_runs ?? 0)}
                    />
                    <Metric
                      label="Al mes, estimado"
                      value={monthlyEstimateValue(routine)}
                      detail={monthlyEstimateDetail(routine)}
                      muted={routine.estimated_monthly_usd == null}
                    />
                  </div>
                  <p className="mt-5 text-caption text-muted tabular-nums">{runsLabel(routine.runs_count)}</p>
                  <FrequencyNotice routine={routine} />
                  {notices[routine.id] && (
                    <p role="status" className="mt-3 text-caption text-slate">
                      {notices[routine.id]}
                    </p>
                  )}
                  {cardErrors[routine.id] && (
                    <div className="mt-3">
                      <ErrorNotice>{cardErrors[routine.id]}</ErrorNotice>
                    </div>
                  )}
                  <RoutineActions
                    routine={routine}
                    busy={cardBusy}
                    confirming={confirmId === routine.id}
                    onRun={() => void handleRun(routine.id)}
                    onActivate={() => mutate(routine.id, "activate", () => activateRoutine(routine.id), "Rutina activada.")}
                    onPause={() => mutate(routine.id, "pause", () => pauseRoutine(routine.id), "Rutina en pausa.")}
                    onAskArchive={() => setConfirmId(routine.id)}
                    onCancelArchive={() => setConfirmId(null)}
                    onConfirmArchive={() =>
                      mutate(routine.id, "archive", () => archiveRoutine(routine.id), "Rutina archivada.")
                    }
                  />
                  <RoutineRuns routineId={routine.id} timeZone={routine.timezone} refreshKey={refreshKeys[routine.id] ?? 0} />
                </Card>
              );
            })}
          </ul>
        </section>
      )}
    </>
  );
}
