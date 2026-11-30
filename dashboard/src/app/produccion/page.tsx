"use client";

import { Constellation } from "@/components/Constellation";
import { MermaidDiagram } from "@/components/diagrams/MermaidDiagram";
import { BrandLogo } from "@/components/TopNav";
import { Badge, ButtonLink, Card, Container, type Tone } from "@/components/ui";
import {
  PRODUCTION_DIAGRAMS,
  PRODUCTION_STAGES,
  type ProductionState,
} from "@/content/produccion";

const STATE_LABEL: Record<ProductionState, string> = {
  hecho: "Hecho",
  en_curso: "En curso",
  pendiente: "Pendiente",
};

const STATE_TONE: Record<ProductionState, Tone | undefined> = {
  hecho: "actividad",
  en_curso: "memoria",
  pendiente: undefined,
};

function StateBadge({ state }: { state: ProductionState }) {
  return <Badge tone={STATE_TONE[state]}>{STATE_LABEL[state]}</Badge>;
}

function stageCount(state: ProductionState): number {
  return PRODUCTION_STAGES.filter((stage) => stage.state === state).length;
}

/**
 * Página pública (fuera del grupo con sesión): el plan de producción y su avance, para verlo
 * desde cualquier dispositivo aunque el backend todavía corra solo en casa.
 */
export default function ProduccionPage() {
  const inProgress = stageCount("en_curso");
  const pending = stageCount("pendiente");

  return (
    <div className="flex-1 overflow-x-clip">
      <header className="absolute inset-x-0 top-0 z-10">
        <Container className="flex h-[68px] items-center justify-between">
          <BrandLogo dark />
          <ButtonLink href="/login" variant="ghost-dark">
            Entrar
          </ButtonLink>
        </Container>
      </header>

      <section className="bg-void text-paper">
        <Container className="grid items-center gap-6 pt-32 pb-20 md:grid-cols-[minmax(0,1.1fr)_minmax(0,1fr)] md:gap-10 md:pt-36 md:pb-28">
          <div className="min-w-0 animate-drift-in">
            <p className="mono-label text-saffron">Camino a producción</p>
            <h1 className="void-display mt-6 text-[48px] text-paper sm:text-[64px] lg:text-[80px]">
              De tu PC a tu servidor.
            </h1>
            <p className="void-body mt-7 max-w-[32rem] text-silver">
              Cómo va a vivir MindOS cuando esté en producción, en qué orden se llega y qué falta. Los diagramas
              dibujan el estado objetivo; cada uno dice si ya está hecho.
            </p>
            <dl className="mt-10 flex flex-wrap gap-x-10 gap-y-4">
              <div>
                <dt className="mono-label text-ash">Stages en curso</dt>
                <dd className="void-display mt-1 text-[44px] text-paper tabular-nums">{inProgress}</dd>
              </div>
              <div>
                <dt className="mono-label text-ash">Pendientes</dt>
                <dd className="void-display mt-1 text-[44px] text-paper tabular-nums">{pending}</dd>
              </div>
              <div>
                <dt className="mono-label text-ash">Diagramas</dt>
                <dd className="void-display mt-1 text-[44px] text-paper tabular-nums">{PRODUCTION_DIAGRAMS.length}</dd>
              </div>
            </dl>
          </div>
          <Constellation density={360} seed={11} className="h-64 w-full min-w-0 sm:h-80 md:h-[440px]" />
        </Container>
      </section>

      <section className="py-20 md:py-24">
        <Container>
          <h2 className="serif-title text-[28px] leading-tight tracking-[-0.4px] text-obsidian md:text-heading-sm">
            Stages y puertas
          </h2>
          <p className="mt-3 max-w-[40rem] text-body text-slate">
            Cada stage termina en una puerta que se comprueba en el servidor real. La 3 es la de seguridad: antes de
            ella nada queda expuesto a internet.
          </p>
          <ol className="mt-10 grid gap-3 sm:grid-cols-2 lg:grid-cols-4">
            {PRODUCTION_STAGES.map((stage) => (
              <li key={stage.id}>
                <Card tone={stage.state === "pendiente" ? "paper" : "mist"} className="h-full">
                  <div className="flex items-center justify-between gap-3">
                    <span className="serif-title text-[40px] leading-none text-obsidian tabular-nums">{stage.id}</span>
                    <StateBadge state={stage.state} />
                  </div>
                  <p className="mt-6 text-subheading font-medium text-obsidian">{stage.title}</p>
                  <p className="mt-2 text-caption text-slate">{stage.gate}</p>
                </Card>
              </li>
            ))}
          </ol>
        </Container>
      </section>

      <section className="bg-fog py-20 md:py-24">
        <Container>
          <h2 className="serif-title text-[28px] leading-tight tracking-[-0.4px] text-obsidian md:text-heading-sm">
            Diagramas
          </h2>
          <nav aria-label="Diagramas de producción" className="mt-6">
            <ul className="flex flex-wrap gap-2">
              {PRODUCTION_DIAGRAMS.map((diagram) => (
                <li key={diagram.slug}>
                  <a
                    href={`#${diagram.slug}`}
                    className="inline-flex min-h-10 items-center rounded-full bg-paper px-4 text-caption text-slate transition-colors hover:text-obsidian"
                  >
                    {diagram.title}
                  </a>
                </li>
              ))}
            </ul>
          </nav>

          <div className="mt-12 space-y-16 md:space-y-20">
            {PRODUCTION_DIAGRAMS.map((diagram, index) => (
              <article key={diagram.slug} id={diagram.slug} className="scroll-mt-8">
                <div className="flex flex-wrap items-center gap-3">
                  <span className="mono-label text-muted tabular-nums">{String(index + 1).padStart(2, "0")}</span>
                  <StateBadge state={diagram.state} />
                </div>
                <h3 className="serif-title mt-3 text-[30px] leading-tight tracking-[-0.45px] text-obsidian md:text-[36px]">
                  {diagram.title}
                </h3>
                <p className="mt-3 max-w-[44rem] text-body text-slate">{diagram.description}</p>
                <div className="mt-8 overflow-x-auto rounded-3xl bg-paper p-4 shadow-float md:p-8">
                  <MermaidDiagram code={diagram.mermaid} label={diagram.title} />
                </div>
                <p className="mt-4 text-caption text-muted">
                  Basado en{" "}
                  {diagram.basedOn.map((path, i) => (
                    <span key={path}>
                      <code className="font-mono text-mono-sm text-slate">{path}</code>
                      {i < diagram.basedOn.length - 1 ? ", " : ""}
                    </span>
                  ))}
                </p>
              </article>
            ))}
          </div>
        </Container>
      </section>

      <footer className="py-12">
        <Container className="flex flex-wrap items-center justify-between gap-4 text-caption text-muted">
          <p>Página pública: no incluye direcciones, dominios, puertos internos ni secretos.</p>
          <ButtonLink href="/login" variant="ghost">
            Entrar a la consola
          </ButtonLink>
        </Container>
      </footer>
    </div>
  );
}
