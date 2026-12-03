import React from "react";
import { Img, interpolate, staticFile, useCurrentFrame } from "remotion";
import { COLOR, FONT, s } from "../theme";
import { EASE_IN_OUT, EASE_OUT, Paper, progress } from "../ui";

// La voz de Jenifer marca los cortes: el título se queda quieto mientras se lee,
// la lista entra al empezar el detalle y la contradicción cae con el golpe (5,95 s).
const HANDOFF_START = s(1.4);
const HANDOFF_END = s(1.8);
const SWAP_START = s(5.7);
const SWAP_END = SWAP_START + 15;
const HIT = s(5.95);
const TRAVEL = 2000;

const MISSING = [
  { text: "Capítulo de resultados preliminares", at: s(1.9) },
  { text: "Firma de la Dra. Ríos", at: s(3.9) },
  { text: "Presentación de 15 minutos", at: s(4.9) },
] as const;

const slide = (frame: number, from: number, to: number) =>
  progress(frame, from, to, EASE_IN_OUT);

const TitleCard: React.FC = () => {
  const frame = useCurrentFrame();
  const handoff = slide(frame, HANDOFF_START, HANDOFF_END);
  const settle = interpolate(frame, [0, s(0.4)], [0.975, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: EASE_OUT,
  });

  return (
    <div
      style={{
        position: "absolute",
        inset: 0,
        translate: `${interpolate(handoff, [0, 1], [0, -TRAVEL])}px 0px`,
      }}
    >
      <div
        style={{
          position: "absolute",
          left: 100,
          right: 100,
          top: 80,
          bottom: 80,
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
          scale: String(settle),
        }}
      >
        <div
          style={{
            fontFamily: FONT.sans,
            fontWeight: 700,
            fontSize: 84,
            letterSpacing: "-0.035em",
            lineHeight: 1.02,
            color: COLOR.ink,
            whiteSpace: "nowrap",
          }}
        >
          Lo que <span style={{ color: COLOR.iris }}>te falta</span>
        </div>
      </div>
    </div>
  );
};

const MissingBox: React.FC<{ at: number }> = ({ at }) => {
  const frame = useCurrentFrame();
  const scale = interpolate(frame, [at, at + 8], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: EASE_OUT,
  });

  return (
    <div
      style={{
        width: 52,
        height: 52,
        borderRadius: 12,
        border: `3px solid ${COLOR.iris}`,
        boxSizing: "border-box",
        flexShrink: 0,
        scale: String(scale),
      }}
    />
  );
};

const Checklist: React.FC = () => {
  const frame = useCurrentFrame();
  const handoff = slide(frame, HANDOFF_START, HANDOFF_END);
  const swap = slide(frame, SWAP_START, SWAP_END);
  const x = interpolate(handoff, [0, 1], [TRAVEL, 0]) + interpolate(swap, [0, 1], [0, -TRAVEL]);

  return (
    <div style={{ position: "absolute", inset: 0, translate: `${x}px 0px` }}>
      <div
        style={{
          position: "absolute",
          left: 100,
          right: 100,
          top: 80,
          bottom: 80,
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
        }}
      >
        <div>
          <div
            style={{
              fontFamily: FONT.serif,
              fontSize: 44,
              lineHeight: 1.15,
              color: COLOR.ink,
            }}
          >
            Entregar documento de TT1 a la CATT
          </div>
          <div style={{ height: 1, background: COLOR.hairline, margin: "28px 0 48px" }} />
          <div style={{ display: "flex", flexDirection: "column", gap: 42 }}>
            {MISSING.map((row) => (
              <div key={row.text} style={{ display: "flex", alignItems: "center", gap: 32, height: 96 }}>
                <MissingBox at={row.at} />
                <div
                  style={{
                    fontFamily: FONT.sans,
                    fontWeight: 500,
                    fontSize: 48,
                    letterSpacing: "-0.02em",
                    lineHeight: 1.1,
                    color: COLOR.ink,
                    whiteSpace: "nowrap",
                  }}
                >
                  {row.text}
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
};

const ConflictMark: React.FC = () => {
  const frame = useCurrentFrame();
  const punch = interpolate(frame, [HIT, HIT + 3, HIT + 11], [1, 1.16, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  return (
    <div
      style={{
        width: 88,
        height: 96,
        display: "flex",
        alignItems: "center",
        justifyContent: "center",
        background: COLOR.paper,
        position: "relative",
        zIndex: 1,
        scale: String(punch),
      }}
    >
      <svg width={52} height={52} viewBox="0 0 52 52">
        <path d="M15 15 L37 37 M37 15 L15 37" stroke={COLOR.iris} strokeWidth={4.5} strokeLinecap="round" />
      </svg>
    </div>
  );
};

const DatePole: React.FC<{
  date: string;
  note: string;
  confidence: string;
  color: string;
  align: "left" | "right";
}> = ({ date, note, confidence, color, align }) => (
  <div style={{ textAlign: align, position: "relative", zIndex: 1 }}>
    <div style={{ display: "inline-block", background: COLOR.paper, maxWidth: 760 }}>
      <div
        style={{
          fontFamily: FONT.sans,
          fontWeight: 700,
          fontSize: 96,
          letterSpacing: "-0.045em",
          lineHeight: 0.95,
          color,
          whiteSpace: "nowrap",
        }}
      >
        {date}
      </div>
      <div
        style={{
          marginTop: 22,
          fontFamily: FONT.sans,
          fontWeight: 500,
          fontSize: 42,
          letterSpacing: "-0.02em",
          lineHeight: 1.2,
          color,
          whiteSpace: "nowrap",
        }}
      >
        {note}
      </div>
      <div
        style={{
          marginTop: 8,
          fontFamily: FONT.sans,
          fontWeight: 500,
          fontSize: 42,
          lineHeight: 1.2,
          color,
          whiteSpace: "nowrap",
        }}
      >
        {confidence}
      </div>
    </div>
  </div>
);

const Contradiction: React.FC = () => {
  const frame = useCurrentFrame();
  const swap = slide(frame, SWAP_START, SWAP_END);

  return (
    <div
      style={{
        position: "absolute",
        inset: 0,
        translate: `${interpolate(swap, [0, 1], [TRAVEL, 0])}px 0px`,
      }}
    >
      {/* Solo la tarjeta real de contradicción de la consola, recortada a su caja (sin barra ni bordes ajenos). */}
      <div style={{ position: "absolute", left: 370, top: 792, width: 1166, height: 258, overflow: "hidden", opacity: 0.5 }}>
        <Img
          src={staticFile("capturas/07-contradicciones.png")}
          style={{ position: "absolute", left: -370, top: -792, width: 1920, height: 1080 }}
        />
      </div>
      <div
        style={{
          position: "absolute",
          left: 100,
          right: 100,
          top: 72,
          height: 660,
          display: "flex",
          flexDirection: "column",
          justifyContent: "center",
        }}
      >
        <div style={{ position: "relative" }}>
          <div
            style={{
              position: "absolute",
              left: 0,
              right: 0,
              top: 46,
              height: 2,
              background: COLOR.hairline,
            }}
          />
          <div
            style={{
              display: "grid",
              gridTemplateColumns: "1fr auto 1fr",
              alignItems: "start",
              columnGap: 8,
            }}
          >
            <DatePole date="12 dic" note="tu nota" confidence="confianza 0.6" color={COLOR.inkSoft} align="left" />
            <ConflictMark />
            <DatePole
              date="8–10 dic"
              note="correo oficial de la CATT"
              confidence="confianza 0.95"
              color={COLOR.ink}
              align="right"
            />
          </div>
        </div>
        <div
          style={{
            marginTop: 56,
            textAlign: "center",
            fontFamily: FONT.serifItalic,
            fontSize: 44,
            lineHeight: 1.2,
            color: COLOR.ink,
            whiteSpace: "nowrap",
          }}
        >
          Me guiaría por el correo oficial.
        </div>
      </div>
    </div>
  );
};

export const Falta: React.FC = () => (
  <Paper>
    <TitleCard />
    <Checklist />
    <Contradiction />
  </Paper>
);
