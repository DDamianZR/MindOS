"use client";

import { useEffect, useRef } from "react";

/** Colores de las partículas sobre el vacío: el saturado de cada categoría y dos de apoyo. */
export const CONSTELLATION_COLORS = {
  memoria: "#8052ff",
  pensamiento: "#ffb829",
  agente: "#f08a5d",
  actividad: "#2bb39a",
  enlace: "#4f7cff",
  chispa: "#d45ad8",
} as const;

export interface ConstellationGroup {
  color: string;
  /** Peso relativo del grupo: cuántas partículas le tocan del total. */
  weight: number;
}

interface Particle {
  x: number;
  y: number;
  size: number;
  angle: number;
  spin: number;
  phase: number;
  orbit: number;
  color: string;
  alpha: number;
  ambient: boolean;
}

const DEFAULT_GROUPS: ConstellationGroup[] = [
  { color: CONSTELLATION_COLORS.memoria, weight: 4 },
  { color: CONSTELLATION_COLORS.pensamiento, weight: 2 },
  { color: CONSTELLATION_COLORS.agente, weight: 2 },
  { color: CONSTELLATION_COLORS.actividad, weight: 2 },
  { color: CONSTELLATION_COLORS.enlace, weight: 1 },
  { color: CONSTELLATION_COLORS.chispa, weight: 1 },
];

// Generador con semilla: la misma memoria dibuja siempre la misma constelación.
function seeded(seed: number): () => number {
  let state = seed >>> 0 || 1;
  return () => {
    state = (state * 1664525 + 1013904223) >>> 0;
    return state / 4294967296;
  };
}

/** Silueta de cerebro: dos hemisferios que se solapan, con el borde ondulado. */
function insideBrain(x: number, y: number): boolean {
  const lobe = (cx: number, cy: number, rx: number, ry: number) => {
    const dx = (x - cx) / rx;
    const dy = (y - cy) / ry;
    const angle = Math.atan2(dy, dx);
    const wobble = 1 + 0.07 * Math.sin(angle * 7) + 0.04 * Math.sin(angle * 13 + 1.3);
    return dx * dx + dy * dy <= wobble * wobble;
  };
  const cerebellum = (() => {
    const dx = (x - 0.6) / 0.17;
    const dy = (y - 0.74) / 0.1;
    return dx * dx + dy * dy <= 1;
  })();
  return lobe(0.4, 0.46, 0.27, 0.3) || lobe(0.6, 0.45, 0.25, 0.28) || cerebellum;
}

function build(groups: ConstellationGroup[], total: number, seed: number): { particles: Particle[]; links: Array<[number, number]> } {
  const random = seeded(seed);
  const weightSum = groups.reduce((sum, group) => sum + Math.max(0, group.weight), 0) || 1;
  const palette: string[] = [];
  for (const group of groups) {
    const share = Math.max(1, Math.round((Math.max(0, group.weight) / weightSum) * total));
    for (let i = 0; i < share; i += 1) palette.push(group.color);
  }
  const particles: Particle[] = [];
  for (const color of palette) {
    let x = 0;
    let y = 0;
    for (let tries = 0; tries < 40; tries += 1) {
      x = 0.1 + random() * 0.8;
      y = 0.12 + random() * 0.76;
      if (insideBrain(x, y)) break;
    }
    particles.push({
      x,
      y,
      size: 2.6 + random() * 4.2,
      angle: random() * Math.PI * 2,
      spin: (random() - 0.5) * 0.25,
      phase: random() * Math.PI * 2,
      orbit: 1.5 + random() * 4,
      color,
      alpha: 0.55 + random() * 0.45,
      ambient: false,
    });
  }
  // Polvo alrededor: da profundidad sin competir con la figura.
  const ambientCount = Math.round(total * 0.35);
  const ambientColors = groups.map((group) => group.color);
  for (let i = 0; i < ambientCount; i += 1) {
    particles.push({
      x: random(),
      y: random(),
      size: 1.6 + random() * 2.4,
      angle: random() * Math.PI * 2,
      spin: (random() - 0.5) * 0.2,
      phase: random() * Math.PI * 2,
      orbit: 3 + random() * 8,
      color: ambientColors[i % ambientColors.length] ?? CONSTELLATION_COLORS.memoria,
      alpha: 0.12 + random() * 0.22,
      ambient: true,
    });
  }
  // Enlaces entre vecinos cercanos: la memoria es un grafo, no una nube.
  const links: Array<[number, number]> = [];
  const core = particles.filter((particle) => !particle.ambient);
  for (let i = 0; i < core.length && links.length < 260; i += 3) {
    let best = -1;
    let bestDistance = Infinity;
    for (let j = 0; j < core.length; j += 1) {
      if (i === j) continue;
      const dx = core[i].x - core[j].x;
      const dy = core[i].y - core[j].y;
      const distance = dx * dx + dy * dy;
      if (distance < bestDistance && distance > 0.0004) {
        bestDistance = distance;
        best = j;
      }
    }
    if (best >= 0 && bestDistance < 0.006) links.push([i, best]);
  }
  return { particles, links };
}

function prefersReducedMotion(): boolean {
  return typeof window !== "undefined" && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
}

/**
 * Constelación de la memoria: triángulos de colores que forman un cerebro sobre el vacío.
 * Decorativa (aria-hidden): lo que dice ya está en el texto de al lado. Se mueve despacio, se
 * detiene fuera de pantalla o con la pestaña oculta, y queda fija si se prefiere menos movimiento.
 */
export function Constellation({
  groups = DEFAULT_GROUPS,
  density = 420,
  seed = 7,
  className,
}: {
  groups?: ConstellationGroup[];
  density?: number;
  seed?: number;
  className?: string;
}) {
  const canvasRef = useRef<HTMLCanvasElement>(null);
  const groupsKey = JSON.stringify(groups);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const context = canvas.getContext("2d");
    if (!context) return;

    const parsedGroups = JSON.parse(groupsKey) as ConstellationGroup[];
    const { particles, links } = build(parsedGroups, Math.max(60, Math.min(900, density)), seed);
    const core = particles.filter((particle) => !particle.ambient);
    const reduced = prefersReducedMotion();
    let width = 0;
    let height = 0;
    let frame = 0;
    let visible = true;
    let start = performance.now();
    const pointer = { x: 0, y: 0, tx: 0, ty: 0 };

    const resize = () => {
      const rect = canvas.getBoundingClientRect();
      const ratio = Math.min(window.devicePixelRatio || 1, 2);
      width = rect.width;
      height = rect.height;
      canvas.width = Math.max(1, Math.round(width * ratio));
      canvas.height = Math.max(1, Math.round(height * ratio));
      context.setTransform(ratio, 0, 0, ratio, 0, 0);
    };

    const position = (particle: Particle, time: number) => {
      const drift = reduced ? 0 : time / 1000;
      const depth = particle.ambient ? 0.35 : 1;
      const ox = Math.cos(drift * 0.35 + particle.phase) * particle.orbit;
      const oy = Math.sin(drift * 0.28 + particle.phase) * particle.orbit;
      const side = Math.min(width, height * 1.15);
      const left = (width - side) / 2;
      const top = (height - side / 1.15) / 2;
      const baseX = particle.ambient ? particle.x * width : left + particle.x * side;
      const baseY = particle.ambient ? particle.y * height : top + (particle.y * side) / 1.15;
      return {
        x: baseX + ox + pointer.x * 10 * depth,
        y: baseY + oy + pointer.y * 8 * depth,
      };
    };

    const draw = (time: number) => {
      const elapsed = time - start;
      context.clearRect(0, 0, width, height);
      pointer.x += (pointer.tx - pointer.x) * 0.04;
      pointer.y += (pointer.ty - pointer.y) * 0.04;

      context.lineWidth = 0.6;
      context.strokeStyle = "rgba(189, 189, 189, 0.12)";
      context.beginPath();
      for (const [a, b] of links) {
        const from = position(core[a], elapsed);
        const to = position(core[b], elapsed);
        context.moveTo(from.x, from.y);
        context.lineTo(to.x, to.y);
      }
      context.stroke();

      for (const particle of particles) {
        const point = position(particle, elapsed);
        const angle = particle.angle + (reduced ? 0 : (elapsed / 1000) * particle.spin);
        const twinkle = reduced ? 1 : 0.82 + 0.18 * Math.sin(elapsed / 900 + particle.phase * 3);
        const radius = particle.size;
        context.globalAlpha = particle.alpha * twinkle;
        context.strokeStyle = particle.color;
        context.lineWidth = particle.ambient ? 0.8 : 1.15;
        context.beginPath();
        for (let corner = 0; corner < 3; corner += 1) {
          const theta = angle + (corner * Math.PI * 2) / 3;
          const x = point.x + Math.cos(theta) * radius;
          const y = point.y + Math.sin(theta) * radius;
          if (corner === 0) context.moveTo(x, y);
          else context.lineTo(x, y);
        }
        context.closePath();
        context.stroke();
      }
      context.globalAlpha = 1;
    };

    const loop = (time: number) => {
      draw(time);
      if (!reduced && visible && !document.hidden) frame = requestAnimationFrame(loop);
    };

    const restart = () => {
      cancelAnimationFrame(frame);
      if (reduced) {
        draw(performance.now());
        return;
      }
      if (visible && !document.hidden) frame = requestAnimationFrame(loop);
    };

    resize();
    start = performance.now();
    draw(start);
    restart();

    const resizeObserver = new ResizeObserver(() => {
      resize();
      draw(performance.now());
    });
    resizeObserver.observe(canvas);

    const intersection = new IntersectionObserver(([entry]) => {
      visible = entry?.isIntersecting ?? true;
      restart();
    });
    intersection.observe(canvas);

    const onVisibility = () => restart();
    document.addEventListener("visibilitychange", onVisibility);

    const onPointer = (event: PointerEvent) => {
      const rect = canvas.getBoundingClientRect();
      pointer.tx = ((event.clientX - rect.left) / Math.max(1, rect.width) - 0.5) * 2;
      pointer.ty = ((event.clientY - rect.top) / Math.max(1, rect.height) - 0.5) * 2;
    };
    if (!reduced) window.addEventListener("pointermove", onPointer, { passive: true });

    return () => {
      cancelAnimationFrame(frame);
      resizeObserver.disconnect();
      intersection.disconnect();
      document.removeEventListener("visibilitychange", onVisibility);
      window.removeEventListener("pointermove", onPointer);
    };
  }, [groupsKey, density, seed]);

  return <canvas ref={canvasRef} aria-hidden="true" className={className} />;
}
