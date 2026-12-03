"use client";

import { useEffect, useId, useRef, useState } from "react";

import { Button, ErrorNotice, Skeleton } from "@/components/ui";

export type MermaidResult = { ok: true } | { ok: false; message: string };

// Una sola initialize: cada llamada pisa la config global de la librería.
let mermaidPromise: Promise<typeof import("mermaid").default> | null = null;
let renderSeq = 0;

function nextRenderId(): string {
  renderSeq += 1;
  // El id entra en un selector (`#id`): único y con letra inicial.
  return `mindosMermaid${renderSeq}`;
}

function loadMermaid(): Promise<typeof import("mermaid").default> {
  if (!mermaidPromise) {
    mermaidPromise = Promise.all([import("mermaid"), import("@mermaid-js/layout-elk")])
      .then(([mod, elk]) => {
        const mermaid = mod.default;
        // ELK enruta las aristas en ángulo recto y alinea los nodos por capas, como se dibuja
        // a mano en draw.io o Visio; el acomodo por defecto (dagre + curvas) cruza las flechas.
        mermaid.registerLayoutLoaders(elk.default);
        // El acabado de draw.io, la herramienta con que se dibujan estos planos: Helvetica de 12 px,
        // trazo negro de 1 px, flechas de punta clásica y su paleta pastel por tipo de símbolo
        // (ver DRAWIO_KINDS abajo). Los diagramas que no son de flujo toman el azul de proceso.
        const fontFamily = "Helvetica, Arial, sans-serif";
        const ink = "#000000";
        const blue = { fill: "#dae8fc", stroke: "#6c8ebf" };
        const yellow = { fill: "#fff2cc", stroke: "#d6b656" };
        const gray = { fill: "#f5f5f5", stroke: "#666666" };
        mermaid.initialize({
          startOnLoad: false,
          securityLevel: "strict",
          // El gráfico de error de la librería no es el aviso de esta vista.
          suppressErrorRendering: true,
          darkMode: false,
          theme: "base",
          layout: "elk",
          elk: {
            mergeEdges: false,
            // Brandes-Köpf alinea los nodos en columnas y deja las aristas rectas siempre que puede.
            nodePlacementStrategy: "BRANDES_KOEPF",
            // Los ciclos (un reintento que vuelve arriba) se rompen respetando el orden en que se
            // declaran los nodos: así el Inicio siempre queda arriba y el regreso va por el costado.
            cycleBreakingStrategy: "MODEL_ORDER",
            considerModelOrder: "NODES_AND_EDGES",
          },
          // Con ELK las aristas ya llegan ortogonales; `linear` las dibuja tal cual, sin suavizar.
          flowchart: { curve: "linear", padding: 10, nodeSpacing: 40, rankSpacing: 48 },
          class: { curve: "linear" } as never,
          state: { curve: "linear" } as never,
          sequence: { mirrorActors: false, actorMargin: 60, noteAlign: "left" },
          fontFamily,
          themeVariables: {
            fontFamily,
            // Se mide a 13 px y se pinta a 12 px (abajo): deja aire para que ninguna etiqueta, ni
            // los títulos de grupo en negrita, pierda su última letra.
            fontSize: "13px",
            darkMode: false,
            useGradient: false,
            dropShadow: "none",
            background: "#ffffff",
            primaryColor: blue.fill,
            primaryTextColor: ink,
            primaryBorderColor: blue.stroke,
            secondaryColor: yellow.fill,
            secondaryTextColor: ink,
            secondaryBorderColor: yellow.stroke,
            tertiaryColor: gray.fill,
            tertiaryTextColor: ink,
            tertiaryBorderColor: gray.stroke,
            lineColor: ink,
            textColor: ink,
            mainBkg: blue.fill,
            nodeBkg: blue.fill,
            nodeBorder: blue.stroke,
            nodeTextColor: ink,
            clusterBkg: gray.fill,
            clusterBorder: gray.stroke,
            defaultLinkColor: ink,
            titleColor: ink,
            edgeLabelBackground: "#ffffff",
            arrowheadColor: ink,
            actorBkg: blue.fill,
            actorBorder: blue.stroke,
            actorTextColor: ink,
            actorLineColor: gray.stroke,
            signalColor: ink,
            signalTextColor: ink,
            noteBkgColor: yellow.fill,
            noteTextColor: ink,
            noteBorderColor: yellow.stroke,
            activationBorderColor: blue.stroke,
            activationBkgColor: "#ffffff",
            labelBoxBkgColor: gray.fill,
            labelBoxBorderColor: gray.stroke,
            labelTextColor: ink,
            loopTextColor: ink,
            taskBkgColor: blue.fill,
            taskBorderColor: blue.stroke,
            taskTextColor: ink,
            activeTaskBkgColor: yellow.fill,
            activeTaskBorderColor: yellow.stroke,
            doneTaskBkgColor: "#d5e8d4",
            doneTaskBorderColor: "#82b366",
            critBkgColor: "#f8cecc",
            critBorderColor: "#b85450",
            sectionBkgColor: "#ffffff",
            altSectionBkgColor: gray.fill,
            gridColor: "#e6e6e6",
            todayLineColor: "#b85450",
          },
          // Esquinas rectas y trazo de 1 px; cada símbolo de flujo con su color de draw.io.
          themeCSS: `
            .node rect, .node polygon, .node path, .cluster rect { rx: 0; ry: 0; stroke-width: 1px; }
            .node .label, .edgeLabel { font-size: 12px; color: #000; }
            .edgeLabel, .edgeLabel p, .edgeLabel rect { background-color: #ffffff; fill: #ffffff; }
            .edgeLabel p { padding: 0 2px; }
            .flowchart-link, .edgePath .path, .relation, .transition { stroke-width: 1px; }
            .cluster-label .nodeLabel, .cluster-label span { font-weight: 700; font-size: 12px; }
            ${DRAWIO_CSS}
          `,
        });
        return mermaid;
      })
      .catch((err: unknown) => {
        mermaidPromise = null;
        throw err;
      });
  }
  return mermaidPromise;
}

// Paleta de draw.io por símbolo ISO 5807. La forma de cada nodo se lee del código (ver tagKinds).
const DRAWIO_KINDS: Record<string, { fill: string; stroke: string }> = {
  process: { fill: "#dae8fc", stroke: "#6c8ebf" },
  subprocess: { fill: "#dae8fc", stroke: "#6c8ebf" },
  decision: { fill: "#fff2cc", stroke: "#d6b656" },
  terminal: { fill: "#d5e8d4", stroke: "#82b366" },
  io: { fill: "#ffe6cc", stroke: "#d79b00" },
  database: { fill: "#e1d5e7", stroke: "#9673a6" },
  connector: { fill: "#f5f5f5", stroke: "#666666" },
};
const DRAWIO_CSS = Object.entries(DRAWIO_KINDS)
  .map(([kind, c]) => `.node[data-kind="${kind}"] :is(rect, polygon, path, circle) { fill: ${c.fill} !important; stroke: ${c.stroke} !important; }`)
  .join("\n");

// Apertura de la forma en Mermaid → símbolo. El orden importa: las de dos caracteres primero.
const SHAPE_OPENERS: Array<[string, string]> = [
  ["([", "terminal"], ["[(", "database"], ["[[", "subprocess"], ["[/", "io"],
  ["((", "connector"], ["{", "decision"], ["[", "process"], ["(", "process"],
];
const NODE_DECL = /(?:^|[\s;&>|-])([A-Za-z][\w]*)\s*(\(\[|\[\(|\[\[|\[\/|\(\(|\{|\[|\()/g;

function nodeKinds(code: string): Map<string, string> {
  const kinds = new Map<string, string>();
  if (!/^\s*(flowchart|graph)\b/.test(code)) return kinds;
  // Sin el texto entre comillas: un paréntesis dentro de una etiqueta no declara nada.
  const structure = code.replace(/"[^"]*"/g, '""');
  for (const [, id, opener] of structure.matchAll(NODE_DECL)) {
    if (id === "subgraph" || kinds.has(id)) continue;
    const kind = SHAPE_OPENERS.find(([open]) => open === opener)?.[1];
    if (kind) kinds.set(id, kind);
  }
  return kinds;
}

function tagKinds(root: SVGSVGElement, code: string) {
  const kinds = nodeKinds(code);
  if (kinds.size === 0) return;
  for (const node of root.querySelectorAll<SVGGElement>("g.node")) {
    const id = node.id.match(/flowchart-(.+)-\d+$/)?.[1];
    const kind = id ? kinds.get(id) : undefined;
    if (kind) node.setAttribute("data-kind", kind);
  }
}

// El mapa mental tiene su propio acomodo radial; con ELK no se dibuja.
const OWN_LAYOUT = /^\s*mindmap\b/;

function withLayout(code: string): string {
  return OWN_LAYOUT.test(code) ? `---\nconfig:\n  layout: dagre\n---\n${code}` : code;
}

// El layout de ELK fija `curve = "rounded"` en cada arista, sin opción para cambiarlo: dibuja cada
// quiebre como una curva cuadrática cuyo punto de control es el vértice. Volver a unir con rectas
// hasta ese vértice deja la esquina en ángulo recto, como en un plano.
const ROUNDED_CORNER = /Q\s*(-?[\d.]+)[\s,]+(-?[\d.]+)\s+(-?[\d.]+)[\s,]+(-?[\d.]+)/g;

function sharpenCorners(root: SVGSVGElement) {
  for (const path of root.querySelectorAll<SVGPathElement>("path.flowchart-link")) {
    const d = path.getAttribute("d");
    if (d?.includes("Q")) path.setAttribute("d", d.replace(ROUNDED_CORNER, "L$1,$2 L$3,$4"));
  }
}

function messageOf(err: unknown): string {
  if (typeof err === "string" && err.trim()) return err.trim();
  if (err instanceof Error && err.message.trim()) return err.message.trim();
  if (err && typeof err === "object") {
    const record = err as { str?: unknown; message?: unknown };
    if (typeof record.str === "string" && record.str.trim()) return record.str.trim();
    if (typeof record.message === "string" && record.message.trim()) return record.message.trim();
  }
  return "No se pudo leer el error.";
}

function removeMermaidLeftovers(id: string, host: HTMLElement) {
  for (const candidate of [id, `d${id}`, `i${id}`]) {
    const node = document.getElementById(candidate);
    if (node && !host.contains(node)) node.remove();
  }
}

function prefixSvgIds(root: SVGSVGElement, prefix: string) {
  const nodes = [root, ...root.querySelectorAll<Element>("[id]")];
  const map = new Map<string, string>();
  for (const node of nodes) {
    if (node.id && !map.has(node.id)) map.set(node.id, `${prefix}-${node.id}`);
  }
  for (const node of nodes) {
    const next = node.id ? map.get(node.id) : undefined;
    if (next) node.id = next;
  }
  const ordered = [...map.entries()].sort((a, b) => b[0].length - a[0].length);
  const rewrite = (value: string) => {
    let next = value;
    for (const [oldId, newId] of ordered) next = next.replaceAll(`#${oldId}`, `#${newId}`);
    return next;
  };
  for (const node of [root, ...root.querySelectorAll<Element>("*")]) {
    for (const attr of node.getAttributeNames()) {
      const value = node.getAttribute(attr);
      if (!value || !value.includes("#")) continue;
      const next = rewrite(value);
      if (next !== value) node.setAttribute(attr, next);
    }
  }
  for (const style of root.querySelectorAll("style")) {
    const css = style.textContent;
    if (!css || !css.includes("#")) continue;
    style.textContent = rewrite(css);
  }
}

function presentSvg(markup: string, fit: "contain" | "natural", code = ""): SVGSVGElement {
  // Analizador HTML, no XML: las etiquetas de los flowcharts van en <foreignObject> como HTML y
  // traen <br> sin cerrar, que es HTML válido pero XML inválido. Con "image/svg+xml" todos los
  // diagramas con saltos de línea fallaban. El SVG ya viene saneado por Mermaid (securityLevel strict).
  const template = document.createElement("template");
  template.innerHTML = markup.trim();
  const root = template.content.firstElementChild;
  if (!root || root.localName !== "svg") {
    throw new Error("El dibujo no devolvió un SVG válido.");
  }
  const imported = document.importNode(root, true);
  if (!(imported instanceof SVGSVGElement)) {
    throw new Error("El dibujo no devolvió un SVG válido.");
  }
  sharpenCorners(imported);
  tagKinds(imported, code);
  if (fit === "natural") prefixSvgIds(imported, "full");

  const widthAttr = imported.getAttribute("width");
  const heightAttr = imported.getAttribute("height");
  const width = widthAttr ? Number.parseFloat(widthAttr) : Number.NaN;
  const height = heightAttr ? Number.parseFloat(heightAttr) : Number.NaN;
  if (!imported.getAttribute("viewBox") && Number.isFinite(width) && Number.isFinite(height)) {
    imported.setAttribute("viewBox", `0 0 ${width} ${height}`);
  }

  if (fit === "contain") {
    imported.removeAttribute("width");
    imported.removeAttribute("height");
    // A su tamaño natural como máximo: ampliar un diagrama chico engorda el trazo y el texto.
    const viewBoxWidth = imported.viewBox.baseVal?.width;
    imported.style.maxWidth = viewBoxWidth ? `min(100%, ${Math.ceil(viewBoxWidth)}px)` : "100%";
    imported.style.marginInline = "auto";
    imported.style.width = "100%";
    imported.style.height = "auto";
  } else {
    imported.style.maxWidth = "none";
    imported.style.height = "auto";
    if (Number.isFinite(width)) imported.style.width = `${width}px`;
  }
  return imported;
}

export function MermaidDiagram({
  code,
  label,
  quiet = false,
  onSettled,
}: {
  code: string;
  label: string;
  /** Sin botón de pantalla completa: lo usa la revisión, que dibuja fuera de la vista. */
  quiet?: boolean;
  onSettled?: (result: MermaidResult) => void;
}) {
  const titleId = useId();
  const inlineRef = useRef<HTMLDivElement>(null);
  const dialogRef = useRef<HTMLDialogElement>(null);
  const dialogHostRef = useRef<HTMLDivElement>(null);
  const svgRef = useRef<string | null>(null);
  const onSettledRef = useRef(onSettled);
  const [phase, setPhase] = useState<"loading" | "ready" | "error">("loading");
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    onSettledRef.current = onSettled;
  }, [onSettled]);

  useEffect(() => {
    const host = inlineRef.current;
    if (!host) return;
    const report = onSettledRef.current;
    let cancelled = false;
    const id = nextRenderId();

    (async () => {
      if (!code.trim()) {
        if (cancelled) return;
        const message = "El diagrama no incluye código.";
        host.replaceChildren();
        svgRef.current = null;
        setError(message);
        setPhase("error");
        report?.({ ok: false, message });
        return;
      }
      try {
        const mermaid = await loadMermaid();
        const { svg, bindFunctions } = await mermaid.render(id, withLayout(code), host);
        if (cancelled) return;
        if (!svg.trim()) throw new Error("El dibujo volvió vacío.");
        host.replaceChildren(presentSvg(svg, "contain", code));
        try {
          bindFunctions?.(host);
        } catch {
          // Con securityLevel strict no hay interacción. Si el enlace falla, el SVG ya está.
        }
        svgRef.current = svg;
        setError(null);
        setPhase("ready");
        report?.({ ok: true });
      } catch (err) {
        if (cancelled) return;
        host.replaceChildren();
        svgRef.current = null;
        const message = messageOf(err);
        setError(message);
        setPhase("error");
        report?.({ ok: false, message });
      } finally {
        removeMermaidLeftovers(id, host);
      }
    })();

    return () => {
      cancelled = true;
    };
  }, [code]);

  function openFullscreen() {
    const dialog = dialogRef.current;
    const host = dialogHostRef.current;
    const markup = svgRef.current;
    if (!dialog || !host || !markup || dialog.open) return;
    try {
      host.replaceChildren(presentSvg(markup, "natural", code));
    } catch {
      host.textContent = "No se pudo ampliar este diagrama.";
    }
    dialog.showModal();
    host.focus();
  }

  const showRegion = phase === "ready" && !quiet;

  return (
    <div>
      {phase === "loading" && <Skeleton className="h-48 w-full" />}
      <div
        ref={inlineRef}
        tabIndex={showRegion ? 0 : undefined}
        role={showRegion ? "region" : undefined}
        aria-label={showRegion ? `Diagrama: ${label}` : undefined}
        className="overflow-x-auto [&_svg]:block [&_svg]:h-auto [&_svg]:max-w-full"
      />
      {phase === "error" && error && (
        <div>
          <ErrorNotice>Este diagrama tiene un error de sintaxis y no se pudo dibujar.</ErrorNotice>
          <details className="mt-3">
            <summary className="cursor-pointer text-caption text-slate">Detalle técnico</summary>
            <pre
              tabIndex={0}
              role="region"
              aria-label="Detalle técnico del error"
              className="mt-2 max-w-full overflow-x-auto rounded-2xl bg-wash p-4 font-mono text-mono whitespace-pre-wrap break-words text-slate"
            >
              <code>{error}</code>
            </pre>
          </details>
        </div>
      )}
      {!quiet && phase === "ready" && (
        <>
          <div className="mt-4">
            <Button type="button" variant="ghost" onClick={openFullscreen}>
              Ver a pantalla completa
            </Button>
          </div>
          {/* El diálogo nativo cierra con Escape y devuelve el foco. No hace falta un listener. */}
          <dialog
            ref={dialogRef}
            aria-labelledby={titleId}
            onClose={() => dialogHostRef.current?.replaceChildren()}
            className="max-h-[calc(100dvh-2rem)] max-w-[calc(100dvw-2rem)] rounded-3xl border border-hairline bg-paper p-5 text-left text-obsidian shadow-float overscroll-contain [&::backdrop]:overflow-hidden [&::backdrop]:bg-obsidian/20 [&::backdrop]:overscroll-contain"
          >
            <div className="sticky top-0 z-10 mb-4 flex items-start justify-between gap-4 bg-paper py-1">
              <h2 id={titleId} className="serif-title text-[26px] leading-tight">
                A pantalla completa
              </h2>
              <form method="dialog">
                <Button type="submit" variant="ghost">
                  Cerrar
                </Button>
              </form>
            </div>
            <div
              ref={dialogHostRef}
              tabIndex={0}
              aria-label="Diagrama a tamaño natural"
              className="overflow-auto overscroll-contain"
            />
          </dialog>
        </>
      )}
    </div>
  );
}
