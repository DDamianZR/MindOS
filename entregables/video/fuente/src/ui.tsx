import React from "react";
import { Easing, interpolate, useCurrentFrame } from "remotion";
import { COLOR, FONT } from "./theme";

// Piezas compartidas por todas las escenas, para que el video se vea como una sola cosa.

export const EASE_OUT = Easing.bezier(0.22, 1, 0.36, 1); // entrar
export const EASE_IN_OUT = Easing.bezier(0.65, 0, 0.35, 1); // mover cámara
export const EASE_IN = Easing.bezier(0.55, 0, 1, 0.45); // salir

/** 0→1 entre dos cuadros, con la curva dada, sujeto en los extremos. */
export const progress = (frame: number, start: number, end: number, easing = EASE_OUT) =>
  interpolate(frame, [start, end], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing });

/** Fondo de papel de la consola. */
export const Paper: React.FC<{ children?: React.ReactNode; color?: string }> = ({ children, color = COLOR.paper }) => (
  <div style={{ position: "absolute", inset: 0, background: color, overflow: "hidden" }}>{children}</div>
);

/** Tarjeta blanca con filete, la misma de la consola. */
export const Card: React.FC<{ children: React.ReactNode; style?: React.CSSProperties }> = ({ children, style }) => (
  <div
    style={{
      background: COLOR.paper,
      border: `1px solid ${COLOR.hairline}`,
      borderRadius: 24,
      boxShadow: "0 24px 60px rgba(23,25,28,0.10)",
      ...style,
    }}
  >
    {children}
  </div>
);

/** Título corto sobre la imagen: Inter 700, quieto mientras se lee. Una palabra puede ir en acento. */
export const Caption: React.FC<{ text: string; accent?: string; style?: React.CSSProperties }> = ({ text, accent, style }) => {
  const parts = accent ? text.split(accent) : [text];
  return (
    <div
      style={{
        fontFamily: FONT.sans,
        fontWeight: 700,
        fontSize: 64,
        letterSpacing: "-0.02em",
        color: COLOR.ink,
        lineHeight: 1.05,
        ...style,
      }}
    >
      {accent ? (
        <>
          {parts[0]}
          <span style={{ color: COLOR.iris }}>{accent}</span>
          {parts[1]}
        </>
      ) : (
        text
      )}
    </div>
  );
};

/**
 * Cursor del sistema (flecha negra con borde blanco), 56 px de alto. `path` son puntos [cuadro, x, y];
 * `clickAt` es el cuadro del clic (se encoge un instante).
 */
export const Cursor: React.FC<{ path: Array<[number, number, number]>; clickAt?: number }> = ({ path, clickAt }) => {
  const frame = useCurrentFrame();
  const frames = path.map((p) => p[0]);
  const x = interpolate(frame, frames, path.map((p) => p[1]), { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: EASE_IN_OUT });
  const y = interpolate(frame, frames, path.map((p) => p[2]), { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: EASE_IN_OUT });
  const press = clickAt === undefined ? 1 : interpolate(frame, [clickAt - 2, clickAt, clickAt + 4], [1, 0.86, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <svg
      width={40}
      height={56}
      viewBox="0 0 20 28"
      style={{ position: "absolute", left: x, top: y, transform: `scale(${press})`, transformOrigin: "0 0", filter: "drop-shadow(0 4px 8px rgba(0,0,0,0.25))" }}
    >
      <path d="M1 1 L1 22 L6.5 16.8 L10.2 25.5 L13.6 24 L9.9 15.5 L17 15.5 Z" fill="#000" stroke="#fff" strokeWidth={1.6} strokeLinejoin="round" />
    </svg>
  );
};
