"use client";

import Link from "next/link";
import { useRouter, useSearchParams } from "next/navigation";
import { Suspense, useRef, useState, type MouseEvent } from "react";

import { DiagramViewer, statusLabel } from "@/components/diagrams/DiagramViewer";
import { MermaidDiagram, type MermaidResult } from "@/components/diagrams/MermaidDiagram";
import { Badge, ButtonLink, Card, EmptyState, MonoLabel, PageHeader, Skeleton, formatNumber } from "@/components/ui";
import { DIAGRAM_CATEGORIES, type Diagram, type DiagramCategory } from "@/content/diagrams";

function cx(...parts: Array<string | false | null | undefined>): string {
  return parts.filter(Boolean).join(" ");
}

function diagramHref(id: string): string {
  const params = new URLSearchParams();
  params.set("d", id);
  return `/diagrams?${params.toString()}`;
}

function DiagramsHeader() {
  return (
    <PageHeader
      title="Diagramas"
      continuation="cómo está hecho MindOS"
      description="El catálogo completo de diagramas del sistema, dibujados a partir del código. Los que no describen nada que MindOS tenga hoy están marcados con el motivo."
      actions={
        <>
          <ButtonLink href="/produccion" variant="ghost">
            Camino a producción
          </ButtonLink>
          <ButtonLink href="https://ddamianzr.github.io/MindOS/" variant="ghost" target="_blank" rel="noreferrer">
            C4 interactivo
          </ButtonLink>
        </>
      }
    />
  );
}

function CatalogCounts({ diagrams }: { diagrams: Diagram[] }) {
  const generated = diagrams.filter((diagram) => diagram.status === "generated").length;
  const existing = diagrams.filter((diagram) => diagram.status === "existing").length;
  const skipped = diagrams.filter((diagram) => diagram.status === "not_applicable").length;
  const items = [
    { label: "Generados", value: generated },
    { label: "Existentes", value: existing },
    { label: "No aplican", value: skipped },
  ];
  return (
    <dl className="mt-10 grid grid-cols-3 gap-4">
      {items.map((item) => (
        <div key={item.label} className="min-w-0">
          <dt>
            <MonoLabel>{item.label}</MonoLabel>
          </dt>
          <dd className="mt-2 serif-title text-[32px] leading-none text-obsidian tabular-nums">{formatNumber(item.value)}</dd>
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
      <div className="mt-8 grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-3">
        <Skeleton className="h-36" />
        <Skeleton className="h-36" />
        <Skeleton className="h-36" />
      </div>
    </div>
  );
}

interface ReviewRow {
  id: string;
  title: string;
  ok: boolean;
  message?: string;
}

function Verification({ diagrams }: { diagrams: Diagram[] }) {
  const [cursor, setCursor] = useState(0);
  const [rows, setRows] = useState<ReviewRow[]>([]);
  const seen = useRef(new Set<string>());
  const current = diagrams[cursor];
  const total = diagrams.length;
  const position = total === 0 ? 0 : Math.min(cursor + (cursor < total ? 1 : 0), total);

  function settle(id: string, title: string, result: MermaidResult) {
    if (seen.current.has(id)) return;
    seen.current.add(id);
    setRows((prev) => [
      ...prev,
      { id, title, ok: result.ok, message: result.ok ? undefined : result.message },
    ]);
    setCursor((value) => value + 1);
  }

  if (total === 0) {
    return (
      <div className="mt-16">
        <EmptyState
          title="No hay diagramas generados para revisar."
          action={
            <ButtonLink href="/diagrams" variant="ghost">
              Volver al catálogo
            </ButtonLink>
          }
        >
          Ningún diagrama del catálogo está dibujado con código.
        </EmptyState>
      </div>
    );
  }

  return (
    <div className="mt-16">
      <p className="max-w-[40rem] text-body text-slate">
        Se dibujan uno por uno los diagramas hechos con código, para comprobar que se pueden leer.
      </p>
      <p id="revision-progreso" className="mt-6 text-body text-muted tabular-nums">
        {position} de {total}
      </p>
      <progress
        className="mt-3 block h-2 w-full max-w-xs accent-obsidian"
        max={total}
        value={cursor}
        aria-labelledby="revision-progreso"
      />
      {current ? (
        <p className="mt-3 text-caption text-slate">
          Revisando {current.id} {current.title}
        </p>
      ) : (
        <p className="mt-3 text-caption text-slate">Revisión terminada.</p>
      )}
      <div
        tabIndex={0}
        role="region"
        aria-labelledby="revision-caption"
        className="mt-8 max-w-full overflow-x-auto"
      >
        <table className="w-full border-collapse text-left">
          <caption id="revision-caption" className="mb-4 text-left text-body-sm font-medium text-obsidian">
            Resultado de la comprobación
          </caption>
          <thead className="sticky top-0 bg-paper">
            <tr className="border-b border-hairline">
              <th scope="col" className="py-2 pr-4 text-left">
                <MonoLabel>Id</MonoLabel>
              </th>
              <th scope="col" className="py-2 pr-4 text-left">
                <MonoLabel>Título</MonoLabel>
              </th>
              <th scope="col" className="py-2 text-left">
                <MonoLabel>Resultado</MonoLabel>
              </th>
            </tr>
          </thead>
          <tbody>
            {rows.map((row) => (
              <tr key={row.id} className="border-b border-hairline align-top">
                <th scope="row" className="py-2 pr-4 font-mono text-mono font-medium text-obsidian">
                  {row.id}
                </th>
                <td className="py-2 pr-4 text-body-sm break-words text-obsidian">{row.title}</td>
                <td className={cx("py-2 text-caption break-words", row.ok ? "text-success" : "text-danger")}>
                  {row.ok ? "Bien" : row.message}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
      {/*
        Recorte de 0 px: el dibujo se mide a 800 px pero no ensancha la página.
        Uno por vez, para no congelar el navegador con todo el catálogo.
      */}
      <div inert className="pointer-events-none fixed top-0 left-0 h-0 w-0 overflow-hidden">
        <div className="w-[800px]">
          {current && (
            <MermaidDiagram
              key={current.id}
              code={current.mermaid ?? ""}
              label={current.title}
              quiet
              onSettled={(result) => settle(current.id, current.title, result)}
            />
          )}
        </div>
      </div>
    </div>
  );
}

function familyOf(diagram: Diagram, families: DiagramCategory[]): string {
  return families.find((family) => family.diagrams.some((item) => item.id === diagram.id))?.id ?? "all";
}

function DiagramsCatalog() {
  const searchParams = useSearchParams();
  const router = useRouter();
  const [familyId, setFamilyId] = useState<string | null>(null);
  const diagrams = DIAGRAM_CATEGORIES.flatMap((category) => category.diagrams);
  const families = DIAGRAM_CATEGORIES.filter((category) => category.diagrams.length > 0);
  const verifying = searchParams.get("verificar") === "1";
  const requested = searchParams.get("d");
  const selected =
    diagrams.find((diagram) => diagram.id === requested) ??
    diagrams.find((diagram) => diagram.status !== "not_applicable") ??
    diagrams[0];

  function openDiagram(event: MouseEvent<HTMLAnchorElement>, id: string) {
    if (event.button !== 0 || event.metaKey || event.altKey || event.ctrlKey || event.shiftKey) return;
    event.preventDefault();
    router.replace(diagramHref(id), { scroll: false });
  }

  if (diagrams.length === 0) {
    return (
      <>
        <DiagramsHeader />
        <div className="mt-16">
          <EmptyState
            title="El catálogo todavía no tiene diagramas."
            action={
              <ButtonLink href="https://ddamianzr.github.io/MindOS/" variant="ghost" target="_blank" rel="noreferrer">
                C4 interactivo
              </ButtonLink>
            }
          >
            Cuando cada familia tenga los suyos, vas a poder verlos desde aquí.
          </EmptyState>
        </div>
      </>
    );
  }

  const activeFamily = familyId ?? (selected ? familyOf(selected, families) : "all");
  const visible =
    activeFamily === "all"
      ? diagrams
      : (families.find((family) => family.id === activeFamily)?.diagrams ?? diagrams);
  const selectedIndex = selected ? visible.findIndex((diagram) => diagram.id === selected.id) : -1;
  const previous = selectedIndex > 0 ? visible[selectedIndex - 1] : undefined;
  const next = selectedIndex >= 0 && selectedIndex < visible.length - 1 ? visible[selectedIndex + 1] : undefined;
  const filters = [{ id: "all", title: "Todas" }, ...families.map((family) => ({ id: family.id, title: family.title }))];

  function selectFamily(id: string) {
    setFamilyId(id);
    const list = id === "all" ? diagrams : (families.find((family) => family.id === id)?.diagrams ?? []);
    if (selected && list.some((diagram) => diagram.id === selected.id)) return;
    const nextDiagram = list.find((diagram) => diagram.status !== "not_applicable") ?? list[0];
    if (nextDiagram) router.replace(diagramHref(nextDiagram.id), { scroll: false });
  }

  return (
    <>
      <DiagramsHeader />
      <CatalogCounts diagrams={diagrams} />
      {verifying ? (
        <Verification diagrams={diagrams.filter((diagram) => diagram.status === "generated" && diagram.mermaid)} />
      ) : (
        selected && (
          <div className="mt-16">
            <div role="group" aria-label="Familias de diagramas" className="flex flex-wrap gap-2">
              {filters.map((filter) => {
                const pressed = filter.id === activeFamily;
                return (
                  <button
                    key={filter.id}
                    type="button"
                    aria-pressed={pressed}
                    onClick={() => selectFamily(filter.id)}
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
              <DiagramViewer key={selected.id} diagram={selected} />
              <nav aria-label="Recorrer el catálogo" className="mt-8 flex items-center justify-between gap-3">
                {previous ? (
                  <ButtonLink
                    href={diagramHref(previous.id)}
                    variant="ghost"
                    onClick={(event) => openDiagram(event, previous.id)}
                  >
                    Anterior
                  </ButtonLink>
                ) : (
                  <span />
                )}
                {next ? (
                  <ButtonLink href={diagramHref(next.id)} variant="ghost" onClick={(event) => openDiagram(event, next.id)}>
                    Siguiente
                  </ButtonLink>
                ) : (
                  <span />
                )}
              </nav>
            </div>
            <ul aria-label="Catálogo de diagramas" className="mt-16 grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-3">
              {visible.map((diagram) => {
                const active = diagram.id === selected.id;
                return (
                  <Card
                    key={diagram.id}
                    as="li"
                    className="transition-colors hover:border-obsidian has-[[aria-current=true]]:border-obsidian"
                  >
                    <Link
                      href={diagramHref(diagram.id)}
                      scroll={false}
                      aria-current={active ? "true" : undefined}
                      onClick={(event) => openDiagram(event, diagram.id)}
                      className="-m-6 flex min-h-11 flex-col p-6"
                    >
                      <span className="flex items-center justify-between gap-3">
                        <span className="font-mono text-mono-sm text-muted tabular-nums">{diagram.id}</span>
                        <Badge
                          tone={
                            diagram.status === "generated"
                              ? "actividad"
                              : diagram.status === "existing"
                                ? "memoria"
                                : undefined
                          }
                        >
                          {statusLabel(diagram.status)}
                        </Badge>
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
        )
      )}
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
