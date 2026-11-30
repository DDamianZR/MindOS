"use client";

import { usePathname, useRouter, useSearchParams } from "next/navigation";
import { useCallback, useEffect, useRef, useState } from "react";

import { Button } from "@/components/ui";
import { search } from "@/lib/api-client";
import { GUIDE_STEPS, type GuideLink, type GuideStep } from "@/content/guia-demo";

const STORAGE_KEY = "mindos.guia";
// Alto de la navegación fija con su submenú, más aire para el aro.
const NAV_OFFSET = 136;

interface StoredGuide {
  active: boolean;
  index: number;
  minimized: boolean;
}

function readStored(): StoredGuide | null {
  try {
    const raw = window.localStorage.getItem(STORAGE_KEY);
    return raw ? (JSON.parse(raw) as StoredGuide) : null;
  } catch {
    return null;
  }
}

function writeStored(value: StoredGuide | null) {
  try {
    if (value) window.localStorage.setItem(STORAGE_KEY, JSON.stringify(value));
    else window.localStorage.removeItem(STORAGE_KEY);
  } catch {
    // Sin almacenamiento (ventana privada): la guía funciona igual, solo no se recuerda el paso.
  }
}

function buildUrl(route: string, query: Record<string, string> = {}): string {
  const params = new URLSearchParams(query);
  const qs = params.toString();
  return qs ? `${route}?${qs}` : route;
}

/** Busca en la memoria el nodo de la demo que el paso necesita (sus ids cambian en cada carga). */
async function resolveStepUrl(step: GuideStep): Promise<string> {
  const query = { ...(step.query ?? {}) };
  if (step.lookup) {
    const { results } = await search(step.lookup.search, 20);
    const hit = results.find((r) => r.title.startsWith(step.lookup!.titleStartsWith));
    if (!hit) throw new Error(step.lookup.titleStartsWith);
    query[step.lookup.param] = hit.node_id;
  }
  return buildUrl(step.route, query);
}

function isTypingTarget(target: EventTarget | null): boolean {
  if (!(target instanceof HTMLElement)) return false;
  const tag = target.tagName;
  return tag === "INPUT" || tag === "TEXTAREA" || tag === "SELECT" || target.isContentEditable;
}

/** Aro que resalta el elemento del paso. Sigue al elemento mientras la vista carga o se desplaza. */
function Spotlight({ target }: { target: string }) {
  const [rect, setRect] = useState<DOMRect | null>(null);
  const scrolledFor = useRef<string | null>(null);

  useEffect(() => {
    let frame = 0;
    function track() {
      const el = document.querySelector<HTMLElement>(`[data-guia="${target}"]`);
      if (el) {
        if (scrolledFor.current !== target) {
          scrolledFor.current = target;
          const box = el.getBoundingClientRect();
          // Lo alto se alinea arriba (bajo la navegación fija); lo bajo, al centro de la pantalla.
          const top =
            box.height > window.innerHeight * 0.55
              ? box.top + window.scrollY - NAV_OFFSET
              : box.top + window.scrollY - (window.innerHeight - box.height) / 2;
          window.scrollTo({ top: Math.max(0, top), behavior: "smooth" });
        }
        const next = el.getBoundingClientRect();
        setRect((prev) =>
          prev && prev.top === next.top && prev.left === next.left && prev.width === next.width && prev.height === next.height
            ? prev
            : next,
        );
      } else {
        setRect(null);
      }
      frame = window.setTimeout(track, 250);
    }
    track();
    return () => window.clearTimeout(frame);
  }, [target]);

  if (!rect || rect.width === 0) return null;
  const pad = 8;
  return (
    <div
      aria-hidden="true"
      className="guia-spotlight pointer-events-none fixed z-40 rounded-[28px] border-2 border-iris"
      style={{
        top: rect.top - pad,
        left: rect.left - pad,
        width: rect.width + pad * 2,
        height: rect.height + pad * 2,
      }}
    />
  );
}

export function DemoGuide() {
  const router = useRouter();
  const pathname = usePathname();
  const searchParams = useSearchParams();
  const [state, setState] = useState<StoredGuide | null>(null);
  const [isNavigating, setIsNavigating] = useState(false);
  const [notice, setNotice] = useState<string | null>(null);

  // ?guia=1 empieza desde el primer paso y ?guia=0 la cierra. Sin el parámetro, una guía abierta
  // sigue en el paso donde iba (recargar la página no la reinicia).
  useEffect(() => {
    const flag = searchParams.get("guia");
    const stored = readStored();
    let next: StoredGuide | null = stored?.active ? stored : null;
    if (flag === "1") next = { active: true, index: 0, minimized: false };
    if (flag === "0") next = null;
    writeStored(next);
    // Hidratación desde almacenamiento del navegador: solo existe en el cliente.
    // eslint-disable-next-line react-hooks/set-state-in-effect
    setState(next);
  }, [searchParams]);

  const update = useCallback((next: StoredGuide | null) => {
    writeStored(next);
    setState(next);
  }, []);

  const goTo = useCallback(
    async (index: number) => {
      const step = GUIDE_STEPS[index];
      if (!step) return;
      update({ active: true, index, minimized: false });
      setNotice(null);
      setIsNavigating(true);
      try {
        router.push(await resolveStepUrl(step));
      } catch (err) {
        const missing = err instanceof Error ? err.message : "";
        setNotice(
          missing
            ? `No encontré «${missing}». ¿Cargaste la demo con python scripts/demo_escom.py?`
            : "No pude preparar este paso. Revisa que el Gateway esté en marcha.",
        );
      } finally {
        setIsNavigating(false);
      }
    },
    [router, update],
  );

  const openLink = useCallback(
    (link: GuideLink) => {
      setNotice(null);
      router.push(buildUrl(link.route, link.query));
    },
    [router],
  );

  // Flechas o el control de presentación (Avance/Retroceso de página) para moverse entre pasos.
  useEffect(() => {
    if (!state?.active || state.minimized) return;
    function onKeyDown(event: KeyboardEvent) {
      if (event.altKey || event.ctrlKey || event.metaKey || isTypingTarget(event.target)) return;
      if (!state) return;
      if ((event.key === "ArrowRight" || event.key === "PageDown") && state.index < GUIDE_STEPS.length - 1) {
        event.preventDefault();
        goTo(state.index + 1);
      } else if ((event.key === "ArrowLeft" || event.key === "PageUp") && state.index > 0) {
        event.preventDefault();
        goTo(state.index - 1);
      }
    }
    window.addEventListener("keydown", onKeyDown);
    return () => window.removeEventListener("keydown", onKeyDown);
  }, [state, goTo]);

  if (!state?.active) return null;

  const index = Math.min(state.index, GUIDE_STEPS.length - 1);
  const step = GUIDE_STEPS[index];
  const total = GUIDE_STEPS.length;
  const onStepRoute = pathname === step.route;
  const isLast = index === total - 1;
  // En el teléfono el panel ocupa el ancho; desde sm se pega a un lado con ancho fijo.
  const vertical = step.placement === "top" ? "top-20 sm:top-24" : "bottom-4";
  const side = step.placement === "left" ? "sm:right-auto" : "sm:left-auto";

  if (state.minimized) {
    return (
      <button
        type="button"
        onClick={() => update({ ...state, minimized: false })}
        className="fixed right-4 bottom-4 z-50 inline-flex min-h-11 items-center gap-2 rounded-full bg-midnight-card px-5 text-[15px] font-medium text-paper shadow-lg ring-1 ring-midnight-line hover:bg-obsidian"
      >
        <span aria-hidden="true" className="h-2 w-2 rounded-full bg-iris" />
        Guía · {index + 1} de {total}
      </button>
    );
  }

  return (
    <>
      {step.target && onStepRoute && <Spotlight key={`${step.id}-${pathname}`} target={step.target} />}

      <section
        aria-label="Guía de la demo"
        className={`fixed right-4 left-4 z-50 ${vertical} ${side} flex max-h-[min(72vh,620px)] flex-col overflow-hidden rounded-3xl bg-midnight-card text-paper shadow-2xl ring-1 ring-midnight-line sm:w-[400px]`}
      >
        <header className="flex items-center justify-between gap-3 border-b border-midnight-line px-5 py-3">
          <p className="mono-label text-ash">
            Guía · paso {index + 1} de {total}
          </p>
          <div className="flex items-center gap-1">
            <button
              type="button"
              onClick={() => update({ ...state, minimized: true })}
              className="min-h-9 rounded-full px-3 text-[13px] text-silver hover:bg-paper/5 hover:text-paper"
            >
              Ocultar
            </button>
            <button
              type="button"
              onClick={() => update(null)}
              aria-label="Cerrar la guía"
              className="min-h-9 rounded-full px-3 text-[13px] text-silver hover:bg-paper/5 hover:text-paper"
            >
              Cerrar
            </button>
          </div>
        </header>

        <ol aria-label="Pasos" className="flex gap-1 px-5 pt-4">
          {GUIDE_STEPS.map((s, i) => (
            <li key={s.id} className="flex-1">
              <button
                type="button"
                onClick={() => goTo(i)}
                aria-label={`Paso ${i + 1}: ${s.title}`}
                aria-current={i === index ? "step" : undefined}
                className="group block w-full py-1.5"
              >
                <span
                  className={`block h-1 rounded-full transition-colors ${
                    i === index ? "bg-iris" : i < index ? "bg-paper/50" : "bg-paper/15 group-hover:bg-paper/30"
                  }`}
                />
              </button>
            </li>
          ))}
        </ol>

        <div className="min-h-0 flex-1 overflow-y-auto px-5 pt-3 pb-5">
          <p className="mono-label text-iris-wash">{step.section}</p>
          <h2 className="mt-1 serif-title text-[26px] leading-tight">{step.title}</h2>

          <ul className="mt-4 space-y-2">
            {step.steps.map((line) => (
              <li key={line} className="flex gap-3 text-[15px] leading-relaxed text-silver">
                <span aria-hidden="true" className="mt-2.5 h-1.5 w-1.5 shrink-0 rounded-full bg-iris" />
                <span>{line}</span>
              </li>
            ))}
          </ul>

          <figure className="mt-5 border-l-2 border-saffron pl-4">
            <figcaption className="mono-label text-saffron">Di esto</figcaption>
            <blockquote className="mt-1.5 serif-title text-[18px] leading-snug text-paper">{step.say}</blockquote>
          </figure>

          {step.more && (
            <div className="mt-5">
              <p className="mono-label text-ash">{step.more.label}</p>
              <ul className="mt-2 flex flex-wrap gap-2">
                {step.more.links.map((link) => (
                  <li key={link.label}>
                    <button
                      type="button"
                      onClick={() => openLink(link)}
                      className="min-h-9 rounded-full border border-midnight-line px-3.5 text-[13px] text-paper hover:border-paper/60 hover:bg-paper/5"
                    >
                      {link.label}
                    </button>
                  </li>
                ))}
              </ul>
            </div>
          )}

          {!onStepRoute && !isNavigating && (
            <p className="mt-5 text-[13px] text-ash">
              Saliste de la vista de este paso.{" "}
              <button type="button" onClick={() => goTo(index)} className="text-paper underline underline-offset-4">
                Volver a ella
              </button>
            </p>
          )}

          {notice && (
            <p role="alert" className="mt-5 rounded-2xl bg-paper/5 px-4 py-3 text-[13px] text-saffron">
              {notice}
            </p>
          )}
        </div>

        <footer className="flex items-center justify-between gap-3 border-t border-midnight-line px-5 py-3">
          <Button type="button" variant="ghost-dark" onClick={() => goTo(index - 1)} disabled={index === 0 || isNavigating}>
            Anterior
          </Button>
          {isLast ? (
            <Button type="button" onClick={() => update(null)}>
              Terminar
            </Button>
          ) : (
            <Button type="button" onClick={() => goTo(index + 1)} disabled={isNavigating}>
              {isNavigating ? "Preparando…" : "Siguiente"}
            </Button>
          )}
        </footer>
      </section>
    </>
  );
}
