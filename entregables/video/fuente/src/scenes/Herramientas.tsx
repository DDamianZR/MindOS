import React from "react";
import { Img, interpolate, staticFile, useCurrentFrame } from "remotion";
import { COLOR, FONT, s } from "../theme";
import { Caption, Card, EASE_IN_OUT, EASE_OUT, Paper, progress } from "../ui";

const CX = 960;
const CY = 540;

type Box = { left: number; top: number; width: number; height: number };
type Point = { x: number; y: number };

// Medido sobre el fotograma del logo: el filete tapa el tramo de línea que cruzaría el ícono.
const HUB: Box = { left: 710, top: 436, width: 500, height: 206 };

const TELEGRAM: Box = { left: 100, top: 80, width: 580, height: 292 };
const WHATSAPP: Box = { left: 100, top: 748, width: 660, height: 252 };
const CONSOLA: Box = { left: 1280, top: 80, width: 540, height: 320 };
const MCP: Box = { left: 1060, top: 700, width: 760, height: 300 };

const GATHER_START = s(7.1);
const GATHER_END = s(7.7);
const EXIT_START = s(7.28);
const EXIT_END = s(7.55);
const TERM_FADE_START = s(7.52);
const TERM_FADE_END = s(7.62);
const TERM_SETTLE_END = s(8.02);

const ENTER = 12;

const TELEGRAM_AT = s(0.4);
const WHATSAPP_AT = s(2.1);
const CONSOLA_AT = s(3.0);
const MCP_AT = s(4.1);

const MCP_JSON = [
  '"mcpServers": { "mindos": {',
  '  "command": "python",',
  '  "args": ["-m", "mindos_mcp.main",',
  '    "--transport", "stdio"] } }',
].join("\n");

const TOOLS = ["search", "ingest", "context", "explain"];

const TERMINAL_LINES = [
  "PS C:\\MindOS> python scripts/dev_stack.py",
  "INFO:     Uvicorn running on http://127.0.0.1:8001 (Press CTRL+C to quit)",
  "INFO:     Uvicorn running on http://127.0.0.1:8002 (Press CTRL+C to quit)",
  "INFO:     Uvicorn running on http://127.0.0.1:8003 (Press CTRL+C to quit)",
  "INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)",
  "",
  "MindOS local: Gateway en http://localhost:8000",
  "Canal de Telegram: en marcha.",
  "[info] Canal de Telegram en marcha  bot=@mindos_bot  authorized_users=1",
];

const edgePoint = (box: Box, towardX: number, towardY: number): Point => {
  const cx = box.left + box.width / 2;
  const cy = box.top + box.height / 2;
  const dx = towardX - cx;
  const dy = towardY - cy;
  if (Math.abs(dx) < 0.001 && Math.abs(dy) < 0.001) return { x: cx, y: cy };
  const scale = Math.min(box.width / 2 / Math.abs(dx), box.height / 2 / Math.abs(dy));
  return { x: cx + dx * scale, y: cy + dy * scale };
};

const nudge = (from: Point, toward: Point, distance: number): Point => {
  const dx = toward.x - from.x;
  const dy = toward.y - from.y;
  const length = Math.hypot(dx, dy) || 1;
  return { x: from.x + (dx / length) * distance, y: from.y + (dy / length) * distance };
};

const cardMotion = (frame: number, box: Box, start: number) => {
  const gather = progress(frame, GATHER_START, GATHER_END, EASE_IN_OUT);
  const shrink = progress(frame, GATHER_START, s(7.42), EASE_OUT);
  const enter = progress(frame, start, start + ENTER, EASE_OUT);
  const fadeIn = progress(frame, start, start + 6, EASE_OUT);
  const exit = progress(frame, EXIT_START, EXIT_END, EASE_OUT);
  const cx = box.left + box.width / 2;
  const cy = box.top + box.height / 2;
  const dx = (CX - cx) * gather;
  const dy = (CY - cy) * gather;
  const scale =
    interpolate(enter, [0, 1], [0.92, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }) *
    interpolate(shrink, [0, 1], [1, 0.36], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const opacity = fadeIn * (1 - exit);
  const layoutEdge = edgePoint(box, CX, CY);
  const origin =
    gather > 0
      ? "center"
      : `${((layoutEdge.x - box.left) / box.width) * 100}% ${((layoutEdge.y - box.top) / box.height) * 100}%`;
  const visual: Box = {
    left: cx + dx - (box.width * scale) / 2,
    top: cy + dy - (box.height * scale) / 2,
    width: box.width * scale,
    height: box.height * scale,
  };
  const edge = gather > 0 ? edgePoint(visual, CX, CY) : layoutEdge;
  const center = gather > 0 ? { x: cx + dx, y: cy + dy } : { x: cx, y: cy };
  return { dx, dy, scale, opacity, origin, edge, center, draw: enter, visible: frame >= start };
};

const channelTitle: React.CSSProperties = {
  fontFamily: FONT.sans,
  fontWeight: 700,
  fontSize: 44,
  lineHeight: 1,
  letterSpacing: "-0.02em",
  color: COLOR.ink,
};

const bodyText: React.CSSProperties = {
  fontFamily: FONT.sans,
  fontWeight: 400,
  fontSize: 40,
  lineHeight: 1.2,
  letterSpacing: "-0.011em",
  color: COLOR.ink,
};

const Hub: React.FC = () => {
  const frame = useCurrentFrame();
  const leave = progress(frame, s(7.4), s(7.52), EASE_OUT);
  return (
    <div
      style={{
        position: "absolute",
        left: HUB.left,
        top: HUB.top,
        width: HUB.width,
        height: HUB.height,
        display: "flex",
        alignItems: "center",
        justifyContent: "center",
        gap: 28,
        background: COLOR.paper,
        zIndex: 3,
        opacity: 1 - leave,
      }}
    >
      <Img src={staticFile("mindos-512.png")} style={{ width: 200, height: 200, display: "block", flexShrink: 0 }} />
      <div
        style={{
          fontFamily: FONT.sans,
          fontWeight: 700,
          fontSize: 72,
          lineHeight: 1,
          letterSpacing: "-0.03em",
          color: COLOR.ink,
          whiteSpace: "nowrap",
          flexShrink: 0,
        }}
      >
        MindOS
      </div>
    </div>
  );
};

const Connector: React.FC<{ box: Box; start: number }> = ({ box, start }) => {
  const frame = useCurrentFrame();
  const motion = cardMotion(frame, box, start);
  if (!motion.visible) return null;
  const from = nudge(motion.edge, motion.center, 14);
  const length = Math.hypot(CX - from.x, CY - from.y);
  if (length < 2) return null;
  const exit = progress(frame, EXIT_START, EXIT_END, EASE_OUT);
  return (
    <line
      x1={from.x}
      y1={from.y}
      x2={CX}
      y2={CY}
      stroke={COLOR.inkSoft}
      strokeWidth={2}
      strokeLinecap="round"
      strokeDasharray={length}
      strokeDashoffset={length * (1 - motion.draw)}
      opacity={1 - exit}
    />
  );
};

const Channel: React.FC<{ box: Box; start: number; children: React.ReactNode }> = ({ box, start, children }) => {
  const frame = useCurrentFrame();
  const motion = cardMotion(frame, box, start);
  return (
    <Card
      style={{
        position: "absolute",
        left: box.left,
        top: box.top,
        width: box.width,
        height: box.height,
        padding: 20,
        boxSizing: "border-box",
        display: "flex",
        flexDirection: "column",
        gap: 12,
        transform: `translate(${motion.dx}px, ${motion.dy}px) scale(${motion.scale})`,
        transformOrigin: motion.origin,
        opacity: motion.opacity,
        zIndex: 4,
      }}
    >
      {children}
    </Card>
  );
};

const TelegramCard: React.FC = () => (
  <Channel box={TELEGRAM} start={TELEGRAM_AT}>
    <div style={channelTitle}>Telegram</div>
    <div
      style={{
        background: COLOR.band,
        borderRadius: 18,
        padding: "14px 18px",
        ...bodyText,
        fontSize: 38,
        lineHeight: 1.2,
      }}
    >
      Hola. Soy MindOS: escríbeme y te respondo con lo que hay en tu memoria.
    </div>
  </Channel>
);

const WhatsAppCard: React.FC = () => (
  <Channel box={WHATSAPP} start={WHATSAPP_AT}>
    <div style={channelTitle}>WhatsApp</div>
    <div style={bodyText}>Captura notas, fotos y notas de voz que mandas al número del sistema.</div>
  </Channel>
);

const ConsolaCard: React.FC = () => (
  <Channel box={CONSOLA} start={CONSOLA_AT}>
    <div style={channelTitle}>Consola</div>
    <div style={{ flex: 1, minHeight: 0, borderRadius: 14, overflow: "hidden", border: `1px solid ${COLOR.hairline}` }}>
      <Img
        src={staticFile("capturas/01-inicio.png")}
        style={{ width: "100%", height: "100%", objectFit: "cover", objectPosition: "center top", display: "block" }}
      />
    </div>
  </Channel>
);

const McpCard: React.FC = () => (
  <Channel box={MCP} start={MCP_AT}>
    <div style={channelTitle}>MCP</div>
    <div
      style={{
        background: COLOR.band,
        border: `1px solid ${COLOR.hairline}`,
        borderRadius: 14,
        padding: "10px 14px",
        fontFamily: FONT.mono,
        fontWeight: 400,
        fontSize: 26,
        lineHeight: 1.22,
        color: COLOR.ink,
        whiteSpace: "pre",
      }}
    >
      {MCP_JSON}
    </div>
    <div style={{ display: "flex", flexWrap: "wrap", gap: 8 }}>
      {TOOLS.map((tool) => (
        <span
          key={tool}
          style={{
            fontFamily: FONT.sans,
            fontWeight: 700,
            fontSize: 32,
            lineHeight: 1,
            color: COLOR.ink,
            background: COLOR.paper,
            border: `1px solid ${COLOR.hairline}`,
            borderRadius: 999,
            padding: "7px 12px",
          }}
        >
          {tool}
        </span>
      ))}
    </div>
  </Channel>
);

const withPorts = (line: string) => {
  const bits = line.split(/(8000|8001|8002|8003)/g);
  return bits.map((bit, index) =>
    bit === "8000" || bit === "8001" || bit === "8002" || bit === "8003" ? (
      <span key={index} style={{ color: COLOR.iris }}>
        {bit}
      </span>
    ) : (
      <span key={index}>{bit}</span>
    ),
  );
};

const Terminal: React.FC = () => {
  const frame = useCurrentFrame();
  const term = progress(frame, TERM_FADE_START, TERM_FADE_END, EASE_OUT);
  const settle = progress(frame, TERM_FADE_START, TERM_SETTLE_END, EASE_OUT);
  const scale = interpolate(settle, [0, 1], [0.97, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const width = 1680;
  const height = 580;
  return (
    <>
      <div
        style={{
          position: "absolute",
          top: 142,
          left: 100,
          right: 100,
          zIndex: 6,
          opacity: term,
          textAlign: "center",
        }}
      >
        <Caption text="Todo en tu laptop" accent="tu laptop" style={{ fontSize: 72, textAlign: "center" }} />
      </div>
      <div
        style={{
          position: "absolute",
          left: (1920 - width) / 2,
          top: (1080 - height) / 2 + 28,
          width,
          height,
          boxSizing: "border-box",
          background: "#17191c",
          borderRadius: 24,
          boxShadow: "0 24px 60px rgba(23,25,28,0.16)",
          padding: "42px 56px",
          display: "flex",
          flexDirection: "column",
          justifyContent: "center",
          zIndex: 5,
          opacity: term,
          transform: `scale(${scale})`,
          transformOrigin: "center center",
        }}
      >
        <div
          style={{
            fontFamily: FONT.mono,
            fontWeight: 400,
            fontSize: 28,
            lineHeight: 1.5,
            color: "#e1e2e6",
            whiteSpace: "pre",
          }}
        >
          {TERMINAL_LINES.map((line, index) => (
            <div key={index} style={{ minHeight: "1.5em" }}>
              {withPorts(line)}
            </div>
          ))}
        </div>
      </div>
    </>
  );
};

export const Herramientas: React.FC = () => (
  <Paper>
    <svg width={1920} height={1080} viewBox="0 0 1920 1080" style={{ position: "absolute", left: 0, top: 0, zIndex: 1 }}>
      <Connector box={TELEGRAM} start={TELEGRAM_AT} />
      <Connector box={WHATSAPP} start={WHATSAPP_AT} />
      <Connector box={CONSOLA} start={CONSOLA_AT} />
      <Connector box={MCP} start={MCP_AT} />
    </svg>
    <TelegramCard />
    <WhatsAppCard />
    <ConsolaCard />
    <McpCard />
    <Hub />
    <Terminal />
  </Paper>
);
