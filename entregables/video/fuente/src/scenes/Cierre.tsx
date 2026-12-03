import React from "react";
import { Img, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { COLOR, FONT, s } from "../theme";
import { EASE_IN, Paper, progress } from "../ui";

// Golpe del sonido de subida: la terminal desaparece y entra el ícono.
const GOLPE = s(0.44);

/** Rectángulo de la terminal anterior: se encoge hacia el centro y se apaga. */
const Terminal: React.FC = () => {
  const frame = useCurrentFrame();
  const leave = progress(frame, 0, GOLPE, EASE_IN);
  if (leave >= 1) {
    return null;
  }
  return (
    <div
      style={{
        position: "absolute",
        left: "50%",
        top: "50%",
        width: 1720,
        height: 920,
        marginLeft: -860,
        marginTop: -460,
        background: "#17191c",
        borderRadius: 28,
        scale: 1 - leave * 0.6,
        opacity: 1 - leave,
      }}
    />
  );
};

/** Ícono real + palabra MindOS, ya en su sitio final. */
const Marca: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const visible = frame >= GOLPE;
  const reveal = progress(frame, s(0.6), s(1.1));
  return (
    <div style={{ display: "flex", alignItems: "center", gap: 40 }}>
      <Img
        src={staticFile("mindos-512.png")}
        style={{
          width: 240,
          height: 240,
          display: "block",
          opacity: visible ? 1 : 0,
          scale: spring({
            frame,
            fps,
            delay: GOLPE,
            config: { damping: 12 },
            from: 0.6,
            to: 1,
          }),
        }}
      />
      <div style={{ clipPath: `inset(0 ${(1 - reveal) * 100}% 0 0)` }}>
        <div
          style={{
            fontFamily: FONT.sans,
            fontWeight: 700,
            fontSize: 150,
            letterSpacing: "-0.03em",
            lineHeight: 0.9,
            color: COLOR.ink,
            whiteSpace: "nowrap",
          }}
        >
          MindOS
        </div>
      </div>
    </div>
  );
};

const Lema: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <div
      style={{
        marginTop: 36,
        fontFamily: FONT.sans,
        fontWeight: 400,
        fontSize: 52,
        lineHeight: 1.15,
        color: COLOR.inkSoft,
        whiteSpace: "nowrap",
        opacity: progress(frame, s(1.3), s(1.5)),
      }}
    >
      Tu <span style={{ color: COLOR.iris }}>agente personal</span>, con tu memoria
    </div>
  );
};

const Repo: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <div
      style={{
        marginTop: 18,
        fontFamily: FONT.mono,
        fontWeight: 400,
        fontSize: 34,
        lineHeight: 1.2,
        color: COLOR.inkSoft,
        whiteSpace: "nowrap",
        opacity: progress(frame, s(1.7), s(1.95)),
      }}
    >
      github.com/DDamianZR/MindOS
    </div>
  );
};

export const Cierre: React.FC = () => (
  <Paper>
    <Terminal />
    <div
      style={{
        position: "absolute",
        inset: 0,
        display: "flex",
        flexDirection: "column",
        alignItems: "center",
        justifyContent: "center",
        padding: "80px 100px",
      }}
    >
      <Marca />
      <Lema />
      <Repo />
    </div>
  </Paper>
);
