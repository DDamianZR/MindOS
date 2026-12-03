import React from "react";
import { Img, interpolate, staticFile, useCurrentFrame } from "remotion";
import { COLOR, FONT, s } from "../theme";
import { Card, EASE_IN, EASE_IN_OUT, EASE_OUT, Paper, progress } from "../ui";

// Segunda tarjeta de «Tus rutinas», medida en capturas/rutinas.png.
const CARD_LEFT = 373;
const CARD_RIGHT = 1532;
const CARD_CX = (CARD_LEFT + CARD_RIGHT) / 2;
const ZOOM = 1.7;
// Justo debajo de «Tus rutinas» (el título termina en y=445): no se parte la línea.
const FOCUS_TOP = 448;

const STATUS_DONE = "Completada · 8,0 s · 917 tokens · 0,052 US$";

type Row =
  | { at: number; kind: "body"; text: string }
  | { at: number; kind: "head"; text: string }
  | { at: number; kind: "item"; date: string; text: string };

const ROWS: Row[] = [
  {
    at: 2.8,
    kind: "body",
    text: "Voy a revisar tus entregas, exámenes y lo pendiente de la semana pasada.",
  },
  { at: 3.15, kind: "head", text: "Próximos 7 días (3–10 de diciembre)" },
  { at: 3.5, kind: "item", date: "4 dic", text: "examen del segundo parcial de Redes Neuronales" },
  { at: 3.85, kind: "item", date: "8–10 dic", text: "presentación de TT1 ante sinodales" },
  { at: 4.2, kind: "item", date: "10 dic", text: "entrega y exposición del proyecto final de PLN" },
];

/** La consola completa, y un acercamiento de 15 cuadros a la rutina del domingo. */
const Zoom: React.FC = () => {
  const frame = useCurrentFrame();
  const zoom = progress(frame, s(0.6), s(0.6) + 15, EASE_IN_OUT);
  const scale = interpolate(zoom, [0, 1], [1, ZOOM]);
  const tx = interpolate(zoom, [0, 1], [0, 960 - CARD_CX * ZOOM]);
  const ty = interpolate(zoom, [0, 1], [0, -FOCUS_TOP * ZOOM]);
  const leave = progress(frame, s(2), s(2) + 5, EASE_IN);

  return (
    <div style={{ position: "absolute", inset: 0, opacity: 1 - leave }}>
      <div
        style={{
          width: 1920,
          height: 1080,
          transform: `translate(${tx}px, ${ty}px) scale(${scale})`,
          transformOrigin: "0 0",
        }}
      >
        <Img src={staticFile("capturas/rutinas.png")} style={{ width: 1920, height: 1080, display: "block" }} />
      </div>
    </div>
  );
};

/** Reloj que entra con la notificación y se queda en Domingo 20:00. */
const Clock: React.FC = () => {
  const frame = useCurrentFrame();
  const enter = progress(frame, 0, s(0.2), EASE_OUT);
  const exit = progress(frame, s(0.6), s(0.6) + 8, EASE_IN);
  if (exit >= 1) {
    return null;
  }
  const x = interpolate(enter, [0, 1], [180, 0]) + interpolate(exit, [0, 1], [0, 240]);

  return (
    <Card
      style={{
        position: "absolute",
        top: 80,
        right: 100,
        padding: "18px 40px 22px",
        transform: `translateX(${x}px)`,
      }}
    >
      <div
        style={{
          fontFamily: FONT.serifItalic,
          fontStyle: "italic",
          fontSize: 96,
          lineHeight: 1,
          letterSpacing: "-0.03em",
          color: COLOR.ink,
          whiteSpace: "nowrap",
        }}
      >
        Domingo <span style={{ color: COLOR.iris }}>20:00</span>
      </div>
    </Card>
  );
};

const Activa: React.FC = () => (
  <div
    style={{
      display: "flex",
      alignItems: "center",
      gap: 12,
      flexShrink: 0,
      background: "#d9f0ea",
      color: "#146e5c",
      borderRadius: 999,
      padding: "8px 22px",
      fontFamily: FONT.sans,
      fontWeight: 500,
      fontSize: 40,
      lineHeight: 1.1,
    }}
  >
    <div style={{ width: 14, height: 14, borderRadius: 99, background: "#15846e" }} />
    Activa
  </div>
);

const Output: React.FC = () => {
  const frame = useCurrentFrame();

  return (
    <div style={{ display: "flex", flexDirection: "column", gap: 18, marginTop: 8 }}>
      {ROWS.map((row) => {
        if (frame < s(row.at)) {
          return null;
        }
        return (
          <div key={row.at}>
            {row.kind === "body" ? (
              <div
                style={{
                  fontFamily: FONT.sans,
                  fontWeight: 400,
                  fontSize: 40,
                  lineHeight: 1.3,
                  color: COLOR.ink,
                  marginBottom: 8,
                }}
              >
                {row.text}
              </div>
            ) : null}
            {row.kind === "head" ? (
              <div
                style={{
                  fontFamily: FONT.sans,
                  fontWeight: 700,
                  fontSize: 42,
                  lineHeight: 1.25,
                  color: COLOR.ink,
                  marginTop: 6,
                }}
              >
                {row.text}
              </div>
            ) : null}
            {row.kind === "item" ? (
              <div style={{ display: "flex", alignItems: "baseline", gap: 28 }}>
                <div
                  style={{
                    width: 250,
                    flexShrink: 0,
                    fontFamily: FONT.sans,
                    fontWeight: 700,
                    fontSize: 42,
                    lineHeight: 1.25,
                    color: COLOR.iris,
                  }}
                >
                  {row.date}:
                </div>
                <div
                  style={{
                    fontFamily: FONT.sans,
                    fontWeight: 400,
                    fontSize: 42,
                    lineHeight: 1.25,
                    color: COLOR.ink,
                  }}
                >
                  {row.text}
                </div>
              </div>
            ) : null}
          </div>
        );
      })}
    </div>
  );
};

/** La misma tarjeta, ya limpia, con el resultado de la ejecución. */
const RoutineCard: React.FC = () => {
  const frame = useCurrentFrame();
  const handoff = progress(frame, s(2) + 4, s(2) + 10, EASE_OUT);
  if (handoff <= 0) {
    return null;
  }
  const done = frame >= s(2.4);

  return (
    <Card
      style={{
        position: "absolute",
        left: 110,
        top: 180,
        width: 1700,
        padding: "48px 64px 52px",
        opacity: handoff,
      }}
    >
      <div style={{ display: "flex", alignItems: "center", justifyContent: "space-between", gap: 32 }}>
        <div
          style={{
            fontFamily: FONT.serif,
            fontWeight: 400,
            fontSize: 48,
            lineHeight: 1.15,
            letterSpacing: "-0.02em",
            color: COLOR.ink,
          }}
        >
          Resumen del domingo: pendientes de la semana
        </div>
        <Activa />
      </div>
      <div
        style={{
          marginTop: 18,
          fontFamily: FONT.sans,
          fontWeight: 500,
          fontSize: 42,
          lineHeight: 1.2,
          color: COLOR.ink,
        }}
      >
        cada domingo a las 20:00
      </div>
      <div style={{ height: 1, background: COLOR.hairline, margin: "32px 0 28px" }} />
      <div
        style={{
          fontFamily: FONT.sans,
          fontWeight: 500,
          fontSize: 42,
          lineHeight: 1.2,
          color: done ? COLOR.ink : COLOR.inkSoft,
          whiteSpace: "nowrap",
        }}
      >
        {done ? STATUS_DONE : "Ejecutando…"}
      </div>
      <Output />
    </Card>
  );
};

export const Domingo: React.FC = () => (
  <Paper>
    <Zoom />
    <Clock />
    <RoutineCard />
  </Paper>
);
