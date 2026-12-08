"use client";

import Image from "next/image";
import Link from "next/link";
import { useRouter, useSearchParams } from "next/navigation";
import { Suspense, useState, type MouseEvent } from "react";

import { Badge, ButtonLink, Card, MonoLabel, PageHeader, Skeleton, formatNumber } from "@/components/ui";
import { DIAGRAMS, DIAGRAM_PHASES, phaseOf, type Diagram } from "@/content/diagrams";

function cx(...parts: Array<string | false | null | undefined>): string {
  return parts.filter(Boolean).join(" ");
}

function diagramHref(slug: string): string {
  const params = new URLSearchParams();
  params.set("d", slug);
  return `/diagrams?${params.toString()}`;
}

function DiagramsHeader() {
  return (
    <PageHeader
      title="Diagramas"
      continuation="cómo está hecho MindOS"
      description="Los diagramas del documento de entregables, ordenados por fase. Cada uno dice en qué sección del documento aparece y cuál es su archivo de draw.io."
      actions={
        <ButtonLink href="/produccion" variant="ghost">
          Camino a producción
        </ButtonLink>
      }
    />
  );
}

function PhaseCounts() {
  return (
    <dl className="mt-10 grid grid-cols-2 gap-4 sm:grid-cols-4">
      {DIAGRAM_PHASES.map((phase) => (
        <div key={phase.id} className="min-w-0">
          <dt>
            <MonoLabel>{phase.title}</MonoLabel>
          </dt>
          <dd className="mt-2 serif-title text-[32px] leading-none text-obsidian tabular-nums">
            {formatNumber(DIAGRAMS.filter((diagram) => phaseOf(diagram)?.id === phase.id).length)}
          </dd>
        </div>
      ))}
    </dl>
  );
}

function DiagramsFallback() {
  return (
    <div>
      <p className="sr-only">Cargando los diagramas.</p>
      <Skeleton className="h-16 w-full max-w-xl" />
      <div className="mt-8 flex gap-2">
        <Skeleton className="h-11 w-24" />
        <Skeleton className="h-11 w-32" />
        <Skeleton className="h-11 w-28" />
      </div>
      <Skeleton className="mt-8 h-80 w-full" />
    </div>
  );
}

function DiagramViewer({ diagram }: { diagram: Diagram }) {
  return (
    <article>
      <div className="flex min-w-0 flex-wrap items-baseline gap-x-3 gap-y-1">
        <span className="font-mono text-mono text-muted tabular-nums">{diagram.section}</span>
        <h2 className="serif-title text-heading-sm break-words text-obsidian">{diagram.title}</h2>
      </div>
      <p className="mt-4 max-w-[40rem] text-body text-slate">{diagram.description}</p>
      <figure className="mt-8 min-w-0 overflow-hidden rounded-3xl bg-fog p-4 sm:p-8">
        <a href={diagram.image} target="_blank" rel="noreferrer" className="block rounded-2xl bg-paper p-2">
          <Image
            src={diagram.image}
            alt={diagram.description}
            width={diagram.width}
            height={diagram.height}
            sizes="(min-width: 1280px) 1200px, 100vw"
            unoptimized
            preload
            className="h-auto w-full"
          />
        </a>
        <figcaption className="mt-3 text-caption text-slate">
          Captura de draw.io. Ábrela para verla en tamaño completo.
        </figcaption>
      </figure>
      <p className="mt-6 text-body-sm text-slate">
        Archivo editable:{" "}
        <span className="font-mono text-mono break-all">entregables/documento-word/drawio/{diagram.drawio}</span>
      </p>
    </article>
  );
}

function DiagramsCatalog() {
  const searchParams = useSearchParams();
  const router = useRouter();
  const [phaseId, setPhaseId] = useState<string | null>(null);
  const requested = searchParams.get("d");
  const selected = DIAGRAMS.find((diagram) => diagram.slug === requested) ?? DIAGRAMS[0];

  function openDiagram(event: MouseEvent<HTMLAnchorElement>, slug: string) {
    if (event.button !== 0 || event.metaKey || event.altKey || event.ctrlKey || event.shiftKey) return;
    event.preventDefault();
    router.replace(diagramHref(slug), { scroll: false });
  }

  const activePhase = phaseId ?? phaseOf(selected)?.id ?? "all";
  const visible = activePhase === "all" ? DIAGRAMS : DIAGRAMS.filter((diagram) => phaseOf(diagram)?.id === activePhase);
  const selectedIndex = visible.findIndex((diagram) => diagram.slug === selected.slug);
  const previous = selectedIndex > 0 ? visible[selectedIndex - 1] : undefined;
  const next = selectedIndex >= 0 && selectedIndex < visible.length - 1 ? visible[selectedIndex + 1] : undefined;
  const filters = [{ id: "all", title: "Todas" }, ...DIAGRAM_PHASES];

  function selectPhase(id: string) {
    setPhaseId(id);
    const list = id === "all" ? DIAGRAMS : DIAGRAMS.filter((diagram) => phaseOf(diagram)?.id === id);
    if (list.some((diagram) => diagram.slug === selected.slug)) return;
    if (list[0]) router.replace(diagramHref(list[0].slug), { scroll: false });
  }

  return (
    <>
      <DiagramsHeader />
      <PhaseCounts />
      <div className="mt-16">
        <div role="group" aria-label="Fases" className="flex flex-wrap gap-2">
          {filters.map((filter) => {
            const pressed = filter.id === activePhase;
            return (
              <button
                key={filter.id}
                type="button"
                aria-pressed={pressed}
                onClick={() => selectPhase(filter.id)}
                className={cx(
                  "inline-flex min-h-11 items-center rounded-full px-4 py-1.5 text-caption",
                  pressed ? "bg-obsidian text-paper" : "bg-wash text-slate hover:text-obsidian",
                )}
              >
                {filter.title}
              </button>
            );
          })}
        </div>
        <div className="mt-8 min-w-0">
          <DiagramViewer key={selected.slug} diagram={selected} />
          <nav aria-label="Recorrer los diagramas" className="mt-8 flex items-center justify-between gap-3">
            {previous ? (
              <ButtonLink href={diagramHref(previous.slug)} variant="ghost" onClick={(event) => openDiagram(event, previous.slug)}>
                Anterior
              </ButtonLink>
            ) : (
              <span />
            )}
            {next ? (
              <ButtonLink href={diagramHref(next.slug)} variant="ghost" onClick={(event) => openDiagram(event, next.slug)}>
                Siguiente
              </ButtonLink>
            ) : (
              <span />
            )}
          </nav>
        </div>
        <ul aria-label="Diagramas" className="mt-16 grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-3">
          {visible.map((diagram) => {
            const active = diagram.slug === selected.slug;
            return (
              <Card
                key={diagram.slug}
                as="li"
                className="transition-colors hover:border-obsidian has-[[aria-current=true]]:border-obsidian"
              >
                <Link
                  href={diagramHref(diagram.slug)}
                  scroll={false}
                  aria-current={active ? "true" : undefined}
                  onClick={(event) => openDiagram(event, diagram.slug)}
                  className="-m-6 flex min-h-11 flex-col p-6"
                >
                  <span className="flex items-center justify-between gap-3">
                    <span className="font-mono text-mono-sm text-muted tabular-nums">{diagram.section}</span>
                    <Badge>{phaseOf(diagram)?.title}</Badge>
                  </span>
                  <span className="mt-3 serif-title text-[22px] leading-snug break-words text-obsidian">
                    {diagram.title}
                  </span>
                </Link>
              </Card>
            );
          })}
        </ul>
      </div>
    </>
  );
}

export default function DiagramsPage() {
  return (
    <Suspense fallback={<DiagramsFallback />}>
      <DiagramsCatalog />
    </Suspense>
  );
}
