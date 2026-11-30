// Kit de interfaz de MindOS («constelación sobre papel»). Todas las vistas se arman con estas
// piezas para que el sistema se mantenga solo: tarjetas de 24 px, botones en píldora, serif en
// los títulos sobre papel, un único acento iris para la acción y bandas de vacío para la memoria.
import Link from "next/link";
import type { ComponentProps, ReactNode } from "react";

function cx(...parts: Array<string | false | null | undefined>): string {
  return parts.filter(Boolean).join(" ");
}

/** Contenedor de página: 1200 px de ancho máximo y 20 px de margen lateral (24 en escritorio). */
export function Container({ className, children }: { className?: string; children: ReactNode }) {
  return <div className={cx("mx-auto w-full max-w-[1200px] px-5 md:px-6", className)}>{children}</div>;
}

// --- Botones ---

/**
 * primary: la acción de la vista, en iris. Una por vista.
 * solid: acción fuerte que no es la principal (tinta).
 * ghost: secundaria, píldora con borde.
 * ghost-dark: secundaria sobre el vacío.
 */
type ButtonVariant = "primary" | "solid" | "ghost" | "ghost-dark";

const BUTTON_BASE =
  "inline-flex min-h-10 items-center justify-center gap-1.5 rounded-full px-5 py-2 text-[15px] leading-none font-medium whitespace-nowrap transition-colors duration-150 disabled:cursor-not-allowed disabled:opacity-45";

const BUTTON_VARIANTS: Record<ButtonVariant, string> = {
  primary: "bg-iris text-paper hover:bg-iris-deep",
  solid: "bg-obsidian text-paper hover:bg-[#2a2d33]",
  ghost: "border border-hairline-strong text-obsidian hover:border-obsidian hover:bg-wash",
  "ghost-dark": "border border-midnight-line text-paper hover:border-paper/60 hover:bg-paper/5",
};

export function Button({
  variant = "primary",
  className,
  ...props
}: ComponentProps<"button"> & { variant?: ButtonVariant }) {
  return <button className={cx(BUTTON_BASE, BUTTON_VARIANTS[variant], className)} {...props} />;
}

export function ButtonLink({
  variant = "primary",
  className,
  ...props
}: ComponentProps<typeof Link> & { variant?: ButtonVariant }) {
  return <Link className={cx(BUTTON_BASE, BUTTON_VARIANTS[variant], className)} {...props} />;
}

/** Enlace de texto con flecha: la acción de menor énfasis. Subraya solo al pasar el cursor. */
export function ArrowLink({ className, children, ...props }: ComponentProps<typeof Link>) {
  return (
    <Link
      className={cx(
        "group inline-flex items-center gap-1.5 text-body-sm text-obsidian underline-offset-4 hover:underline",
        className,
      )}
      {...props}
    >
      {children}
      <span aria-hidden="true" className="transition-transform duration-150 group-hover:translate-x-0.5">
        →
      </span>
    </Link>
  );
}

// --- Etiquetas ---

/** Etiqueta en mayúsculas pequeñas (12 px, seminegrita, tracking abierto). */
export function MonoLabel({ className, children }: { className?: string; children: ReactNode }) {
  return <span className={cx("mono-label", className)}>{children}</span>;
}

/** Insignia en píldora. `tone` la rellena con el tinte de su categoría y le pone su punto. */
export function Badge({
  tone,
  className,
  children,
}: {
  tone?: Tone;
  className?: string;
  children: ReactNode;
}) {
  return (
    <span
      className={cx(
        "inline-flex items-center gap-1.5 rounded-full px-2.5 py-1 text-[12px] leading-none font-medium",
        tone ? TONE_FILL[tone] : "border border-hairline text-slate",
        className,
      )}
    >
      {tone && <span aria-hidden="true" className={cx("size-1.5 rounded-full", TONE_DOT[tone])} />}
      {children}
    </span>
  );
}

// --- Encabezados ---

/**
 * Encabezado de vista: título en serif 400 y, opcionalmente, una continuación en cursiva gris
 * (la frase que termina la idea). `size="display"` solo para portadas.
 */
export function PageHeader({
  title,
  continuation,
  description,
  actions,
  size = "heading",
}: {
  title: ReactNode;
  continuation?: ReactNode;
  description?: ReactNode;
  actions?: ReactNode;
  size?: "display" | "heading";
}) {
  const titleSize = size === "display" ? "text-heading md:text-display" : "text-heading-sm md:text-heading";
  return (
    <header className="mb-10 flex flex-wrap items-end justify-between gap-6">
      <div className="max-w-[46rem]">
        <h1 className={cx(titleSize, "serif-title text-obsidian")}>
          {title}
          {continuation && (
            <>
              {" "}
              <span className="text-slate italic">{continuation}</span>
            </>
          )}
        </h1>
        {description && <p className="mt-5 max-w-[40rem] text-body text-slate">{description}</p>}
      </div>
      {actions && <div className="flex flex-wrap gap-2">{actions}</div>}
    </header>
  );
}

/** Título de sección: serif sobre papel; sans escultórica sobre el vacío. */
export function SectionTitle({
  children,
  aside,
  dark = false,
}: {
  children: ReactNode;
  aside?: ReactNode;
  dark?: boolean;
}) {
  return (
    <div className="mb-6 flex flex-wrap items-baseline justify-between gap-x-4 gap-y-1">
      <h2
        className={
          dark
            ? "void-display text-[30px] text-paper md:text-[36px]"
            : "serif-title text-[28px] leading-tight tracking-[-0.4px] text-obsidian md:text-heading-sm"
        }
      >
        {children}
      </h2>
      {aside && <div className={cx("text-caption", dark ? "text-ash" : "text-slate")}>{aside}</div>}
    </div>
  );
}

// --- Tarjetas ---

/** Categoría con significado fijo en toda la app. */
export type Tone = "memoria" | "pensamiento" | "agente" | "actividad";

export const TONE_FILL: Record<Tone, string> = {
  memoria: "bg-sky text-obsidian",
  pensamiento: "bg-blush text-obsidian",
  agente: "bg-peach text-sienna",
  actividad: "bg-mint text-obsidian",
};

/** El color saturado de cada categoría: puntos, marcas y partículas de la constelación. */
export const TONE_DOT: Record<Tone, string> = {
  memoria: "bg-iris",
  pensamiento: "bg-saffron",
  agente: "bg-[#f08a5d]",
  actividad: "bg-verdant",
};

/**
 * Tarjeta: superficie por defecto, blanca con borde fino y 24 px de radio. `tone="mist"` para
 * bloques neutros sin borde; `tone="accent"` es el melocotón de «te necesita» (una por vista).
 */
export function Card({
  className,
  children,
  as: Tag = "div",
  tone = "paper",
}: {
  className?: string;
  children: ReactNode;
  as?: "div" | "section" | "article" | "li";
  tone?: "paper" | "mist" | "accent";
}) {
  const surface = {
    paper: "border border-hairline bg-paper",
    mist: "bg-wash",
    accent: "bg-peach text-sienna",
  }[tone];
  return <Tag className={cx("rounded-3xl p-6", surface, className)}>{children}</Tag>;
}

/** Aviso editorial en melocotón: lo que necesita a la persona (gasto, aprobaciones). */
export function Callout({
  title,
  children,
  className,
}: {
  title?: ReactNode;
  children: ReactNode;
  className?: string;
}) {
  return (
    <div className={cx("rounded-2xl bg-peach px-5 py-4 text-sienna", className)}>
      {title && <p className="text-body-sm font-medium">{title}</p>}
      <div className={cx("text-caption", title ? "mt-1" : undefined)}>{children}</div>
    </div>
  );
}

/**
 * Métrica: artefacto blanco que flota (una de las pocas superficies con sombra), con el punto de
 * su categoría, la cifra grande y una línea de contexto.
 */
export function StatCard({
  tone,
  label,
  value,
  caption,
  trend,
}: {
  tone: Tone;
  label: string;
  value: ReactNode;
  caption?: ReactNode;
  trend?: "up" | "down";
}) {
  return (
    <div className="flex min-h-[176px] flex-col justify-between rounded-[20px] bg-paper p-6 shadow-float">
      <p className="flex items-center gap-2 text-slate">
        <span aria-hidden="true" className={cx("size-2 shrink-0 rounded-full", TONE_DOT[tone])} />
        <span className="mono-label">
          {trend === "up" && "↑ "}
          {trend === "down" && "↓ "}
          {label}
        </span>
      </p>
      <div>
        <p className="mt-6 text-[44px] leading-none font-[450] tracking-[-1.2px] text-obsidian tabular-nums md:text-[52px]">
          {value}
        </p>
        {caption && <p className="mt-2 text-caption text-slate">{caption}</p>}
      </div>
    </div>
  );
}

/** Selector por pestañas: control segmentado en píldoras; la activa, en tinta. */
export function TabCards<T extends string>({
  tabs,
  active,
  onChange,
  label,
}: {
  tabs: Array<{ id: T; label: string; count?: number }>;
  active: T;
  onChange: (id: T) => void;
  label: string;
}) {
  return (
    <div role="tablist" aria-label={label} className="flex flex-wrap gap-2">
      {tabs.map((tab) => {
        const selected = tab.id === active;
        return (
          <button
            key={tab.id}
            role="tab"
            aria-selected={selected}
            onClick={() => onChange(tab.id)}
            className={cx(
              "inline-flex min-h-11 items-center gap-2 rounded-full px-5 text-body-sm font-medium transition-colors",
              selected ? "bg-obsidian text-paper" : "bg-wash text-slate hover:text-obsidian",
            )}
          >
            {tab.label}
            {tab.count !== undefined && (
              <span className={cx("text-caption tabular-nums", selected ? "text-paper/70" : "text-muted")}>
                {tab.count}
              </span>
            )}
          </button>
        );
      })}
    </div>
  );
}

// --- Vacío ---

/** Banda de vacío: negro puro a todo el ancho, donde vive la memoria. Como mucho una por vista. */
export function DarkBand({ children, className }: { children: ReactNode; className?: string }) {
  return (
    <section className={cx("bg-void py-20 text-paper md:py-28", className)}>
      <Container>{children}</Container>
    </section>
  );
}

/** Tarjeta sobre el vacío: superficie apenas más clara; el borde se enciende en iris al pasar. */
export function PaperCard({
  badge,
  title,
  meta,
  href,
}: {
  badge: string;
  title: string;
  meta?: ReactNode;
  href?: string;
}) {
  const body = (
    <>
      <span className="mono-label text-saffron">{badge}</span>
      <span className="mt-5 block text-[22px] leading-snug font-normal tracking-[-0.4px] text-paper">{title}</span>
      {meta && <span className="mt-5 block text-caption text-ash">{meta}</span>}
    </>
  );
  const className = "relative block h-full rounded-3xl border border-midnight-line bg-midnight-card p-7";
  return href ? (
    <Link href={href} className={cx(className, "transition-colors hover:border-iris")}>
      {body}
    </Link>
  ) : (
    <div className={className}>{body}</div>
  );
}

// --- Estados ---

export function EmptyState({ title, children, action }: { title: string; children?: ReactNode; action?: ReactNode }) {
  return (
    <div className="rounded-3xl bg-wash px-6 py-12 md:px-10">
      <p className="serif-title text-[28px] leading-tight text-obsidian">{title}</p>
      {children && <p className="mt-3 max-w-[36rem] text-body-sm text-slate">{children}</p>}
      {action && <div className="mt-6">{action}</div>}
    </div>
  );
}

export function ErrorNotice({ children }: { children: ReactNode }) {
  return (
    <p role="alert" className="rounded-2xl border border-danger/25 bg-[#fef3f2] px-4 py-3 text-caption text-danger">
      {children}
    </p>
  );
}

export function Skeleton({ className }: { className?: string }) {
  return <div aria-hidden="true" className={cx("animate-pulse rounded-3xl bg-wash", className)} />;
}

// --- Formato ---

const NUMBER = new Intl.NumberFormat("es");
const COMPACT = new Intl.NumberFormat("es", { notation: "compact", maximumFractionDigits: 1 });
const USD_WHOLE = new Intl.NumberFormat("es", {
  style: "currency",
  currency: "USD",
  maximumFractionDigits: 0,
});
const USD_CENTS = new Intl.NumberFormat("es", {
  style: "currency",
  currency: "USD",
  minimumFractionDigits: 2,
  maximumFractionDigits: 2,
});
const USD_MILS = new Intl.NumberFormat("es", {
  style: "currency",
  currency: "USD",
  minimumFractionDigits: 3,
  maximumFractionDigits: 3,
});

export function formatNumber(value: number, compact = false): string {
  return compact && Math.abs(value) >= 10_000 ? COMPACT.format(value) : NUMBER.format(value);
}

/**
 * Cero se lee sin decimales. Por debajo de una milésima, tres decimales salen 0,000
 * y esconden que sí hubo gasto: se muestra el umbral.
 */
export function formatUsd(value: number): string {
  if (value === 0) return USD_WHOLE.format(0);
  if (value > 0 && value < 0.001) return `< ${USD_MILS.format(0.001)}`;
  return (value < 1 ? USD_MILS : USD_CENTS).format(value);
}
