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

const BRAIN_ASPECT = 1.25;

// Cerebro de perfil, mirando a la izquierda, en coordenadas de una caja 1.25:1 (x e y de 0 a 1).
// Contorno del cerebro: frontal a la izquierda, occipital a la derecha, temporal colgando abajo.
const CEREBRUM: Array<[number, number]> = [
  [0.13, 0.56], [0.1, 0.47], [0.11, 0.37], [0.15, 0.28], [0.21, 0.2], [0.29, 0.14], [0.39, 0.1],
  [0.5, 0.08], [0.61, 0.09], [0.71, 0.12], [0.8, 0.18], [0.87, 0.26], [0.91, 0.35], [0.92, 0.44],
  [0.9, 0.52], [0.85, 0.58], [0.78, 0.61], [0.7, 0.61], [0.64, 0.63], [0.6, 0.68], [0.53, 0.72],
  [0.44, 0.74], [0.35, 0.73], [0.28, 0.69], [0.24, 0.64], [0.19, 0.62],
];
// Cisura lateral (de Silvio): separa el lóbulo temporal del frontal y el parietal.
const SYLVIAN: Array<[number, number]> = [[0.27, 0.62], [0.37, 0.57], [0.48, 0.52], [0.58, 0.47], [0.64, 0.42]];
// Surco central (de Rolando): baja desde la coronilla hacia la cisura lateral.
const CENTRAL: Array<[number, number]> = [[0.55, 0.09], [0.53, 0.2], [0.5, 0.31], [0.47, 0.42], [0.45, 0.53]];
const CEREBELLUM = { cx: 0.76, cy: 0.7, rx: 0.13, ry: 0.08 };
const STEM: Array<[number, number]> = [[0.6, 0.66], [0.66, 0.66], [0.62, 0.92], [0.56, 0.92]];

function insidePolygon(x: number, y: number, polygon: Array<[number, number]>): boolean {
  let inside = false;
  for (let i = 0, j = polygon.length - 1; i < polygon.length; j = i, i += 1) {
    const [xi, yi] = polygon[i];
    const [xj, yj] = polygon[j];
    if (yi > y !== yj > y && x < ((xj - xi) * (y - yi)) / (yj - yi) + xi) inside = !inside;
  }
  return inside;
}

function distanceToPath(x: number, y: number, path: Array<[number, number]>): number {
  let best = Infinity;
  for (let i = 0; i < path.length - 1; i += 1) {
    const [ax, ay] = path[i];
    const [bx, by] = path[i + 1];
    const dx = bx - ax;
    const dy = by - ay;
    const t = Math.max(0, Math.min(1, ((x - ax) * dx + (y - ay) * dy) / (dx * dx + dy * dy)));
    best = Math.min(best, Math.hypot(x - (ax + t * dx), y - (ay + t * dy)));
  }
  return best;
}

function insideCerebellum(x: number, y: number): boolean {
  const dx = (x - CEREBELLUM.cx) / CEREBELLUM.rx;
  const dy = (y - CEREBELLUM.cy) / CEREBELLUM.ry;
  return dx * dx + dy * dy <= 1 && !insidePolygon(x, y, CEREBRUM);
}

/**
 * ¿Cae una partícula aquí? Dentro del cerebro solo sobre las circunvoluciones (franjas onduladas
 * en torno al centro), nunca en las cisuras; el cerebelo con estrías horizontales.
 */
function acceptsParticle(x: number, y: number): boolean {
  if (insidePolygon(x, y, CEREBRUM)) {
    if (distanceToPath(x, y, SYLVIAN) < 0.018 || distanceToPath(x, y, CENTRAL) < 0.011) return false;
    const r = Math.hypot((x - 0.5) * 1.25, y - 0.4);
    const angle = Math.atan2(y - 0.4, x - 0.5);
    const fold = Math.sin(r * 46 + 2.4 * Math.sin(angle * 5) + 1.4 * Math.sin(angle * 11 + 0.7));
    return fold > 0.05;
  }
  if (insideCerebellum(x, y)) return Math.sin(y * 170) > 0;
  return insidePolygon(x, y, STEM);
}

/** Un punto sobre el contorno: los triángulos del borde dibujan la silueta. */
function pointOnOutline(random: () => number): [number, number] {
  const ring = random() < 0.82 ? CEREBRUM : null;
  if (!ring) {
    const theta = random() * Math.PI * 2;
    return [CEREBELLUM.cx + Math.cos(theta) * CEREBELLUM.rx, CEREBELLUM.cy + Math.sin(theta) * CEREBELLUM.ry];
  }
  const index = Math.floor(random() * ring.length);
  const [ax, ay] = ring[index];
  const [bx, by] = ring[(index + 1) % ring.length];
  const t = random();
  return [ax + (bx - ax) * t + (random() - 0.5) * 0.012, ay + (by - ay) * t + (random() - 0.5) * 0.012];
}

/**
 * Un punto sobre un surco: las curvas de nivel de la misma función que define las franjas son
 * líneas onduladas concéntricas, que se leen como los pliegues de la corteza.
 */
function pointOnSulcus(random: () => number): [number, number] {
  for (let tries = 0; tries < 60; tries += 1) {
    const level = 1 + Math.floor(random() * 7);
    const angle = random() * Math.PI * 2;
    const r = (level * Math.PI - 2.4 * Math.sin(angle * 5) - 1.4 * Math.sin(angle * 11 + 0.7)) / 46;
    if (r <= 0.02) continue;
    const x = 0.5 + (Math.cos(angle) * r) / 1.25;
    const y = 0.4 + Math.sin(angle) * r;
    if (!insidePolygon(x, y, CEREBRUM)) continue;
    if (distanceToPath(x, y, SYLVIAN) < 0.018 || distanceToPath(x, y, CENTRAL) < 0.011) continue;
    return [x, y];
  }
  return pointOnOutline(random);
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
  palette.forEach((color, index) => {
    let x = 0.5;
    let y = 0.4;
    // Un tercio dibuja el contorno, un tercio los surcos y el resto rellena las circunvoluciones.
    const outline = index % 3 === 0;
    const sulcus = index % 3 === 1;
    if (outline) {
      [x, y] = pointOnOutline(random);
    } else if (sulcus) {
      [x, y] = pointOnSulcus(random);
    } else {
      for (let tries = 0; tries < 80; tries += 1) {
        x = 0.08 + random() * 0.86;
        y = 0.06 + random() * 0.88;
        if (acceptsParticle(x, y)) break;
      }
    }
    particles.push({
      x,
      y,
      size: outline ? 1.8 + random() * 1.6 : 1.7 + random() * 2.6,
      angle: random() * Math.PI * 2,
      spin: (random() - 0.5) * 0.25,
      phase: random() * Math.PI * 2,
      orbit: outline ? 0.4 + random() * 0.8 : 0.6 + random() * 1.4,
      color,
      alpha: outline ? 0.75 + random() * 0.25 : 0.5 + random() * 0.45,
      ambient: false,
    });
  });
  // Polvo alrededor: da profundidad sin competir con la figura.
  const ambientCount = Math.round(total * 0.18);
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
    // La silueta necesita masa para leerse: por debajo de ~650 partículas parece una nube.
    const { particles, links } = build(parsedGroups, Math.max(650, Math.min(1100, density * 1.8)), seed);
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
      const boxWidth = Math.min(width, height * BRAIN_ASPECT);
      const boxHeight = boxWidth / BRAIN_ASPECT;
      const left = (width - boxWidth) / 2;
      const top = (height - boxHeight) / 2;
      const baseX = particle.ambient ? particle.x * width : left + particle.x * boxWidth;
      const baseY = particle.ambient ? particle.y * height : top + particle.y * boxHeight;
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
