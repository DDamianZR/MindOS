import React from "react";
import { Img, interpolate, staticFile, useCurrentFrame } from "remotion";
import { COLOR, FONT, HEIGHT, WIDTH, s } from "../theme";
import { Caption, Card, Cursor, EASE_IN_OUT, Paper, progress } from "../ui";

const WEB_ZOOM = { scale: 1.7, x: -731, y: -102 };
const RUTINA_ZOOM = { scale: 1.7, x: -680, y: -900 };
const PENDIENTE_ZOOM = { scale: 1.5, x: -468.75, y: -391 };

// Centro del botón «Activar» en la captura, llevado al cuadro con la escala final.
const ACTIVAR_X = 442 * PENDIENTE_ZOOM.scale + PENDIENTE_ZOOM.x;
const ACTIVAR_Y = 837 * PENDIENTE_ZOOM.scale + PENDIENTE_ZOOM.y;

const ARTICLES = [
  {
    title: "YOLOv8-Based Visual Detection of Road Hazards: Potholes, Sewer Covers, and Manholes",
    year: "2023",
    domain: "arxiv.org/pdf/2311.00073",
  },
  {
    title: "Improved Pothole Detection Using YOLOv7 and ESRGAN",
    year: "2024",
    domain: "arxiv.org/pdf/2401.08588",
  },
  {
    title: "Pothole detection using YOLOv8 and CNN",
    year: "2024",
    domain: "semanticscholar.org",
  },
];

const camera = (frame: number, start: number, zoom: { scale: number; x: number; y: number }) => {
  const t = progress(frame, start, start + 15, EASE_IN_OUT);
  return {
    scale: interpolate(t, [0, 1], [1, zoom.scale]),
    x: interpolate(t, [0, 1], [0, zoom.x]),
    y: interpolate(t, [0, 1], [0, zoom.y]),
  };
};

const Capture: React.FC<{ src: string; scale: number; x: number; y: number; coverFooter?: boolean }> = ({
  src,
  scale,
  x,
  y,
  coverFooter,
}) => (
  <div
    style={{
      position: "absolute",
      inset: 0,
      transformOrigin: "0 0",
      transform: `translate(${x}px, ${y}px) scale(${scale})`,
    }}
  >
    <Img src={staticFile(src)} width={WIDTH} height={HEIGHT} style={{ display: "block" }} />
    {coverFooter ? (
      <div style={{ position: "absolute", left: 0, top: 1028, width: WIDTH, height: 52, background: COLOR.paper }} />
    ) : null}
    <div style={{ position: "absolute", top: 0, bottom: 0, left: 1884, width: 36, background: COLOR.paper }} />
  </div>
);

const ArticleList: React.FC = () => (
  <div style={{ position: "absolute", left: 100, top: 96, width: 1140, zIndex: 2 }}>
    <Card style={{ padding: "8px 40px" }}>
      {ARTICLES.map((article, index) => (
        <div
          key={article.domain}
          style={{
            display: "flex",
            gap: 24,
            padding: "26px 0",
            borderTop: index === 0 ? "none" : `1px solid ${COLOR.hairline}`,
          }}
        >
          <div
            style={{
              width: 36,
              flexShrink: 0,
              fontFamily: FONT.mono,
              fontSize: 40,
              lineHeight: 1.15,
              color: COLOR.inkSoft,
            }}
          >
            {index + 1}
          </div>
          <div style={{ flex: 1 }}>
            <div
              style={{
                fontFamily: FONT.sans,
                fontWeight: 700,
                fontSize: 42,
                lineHeight: 1.18,
                letterSpacing: "-0.02em",
                color: COLOR.ink,
              }}
            >
              {article.title}
            </div>
            <div
              style={{
                marginTop: 10,
                fontFamily: FONT.sans,
                fontSize: 40,
                lineHeight: 1.2,
                color: COLOR.inkSoft,
              }}
            >
              {article.year}
              <span style={{ margin: "0 12px" }}>·</span>
              <span style={{ fontFamily: FONT.mono }}>{article.domain}</span>
            </div>
          </div>
        </div>
      ))}
    </Card>
  </div>
);

export const Planifica: React.FC = () => {
  const frame = useCurrentFrame();
  const web = frame < s(4.2);
  const rutina = frame >= s(4.2) && frame < s(6.6);
  const pendiente = frame >= s(6.6);
  const webCam = camera(frame, s(0.6), WEB_ZOOM);
  const rutinaCam = camera(frame, s(4.2), RUTINA_ZOOM);
  const pendienteCam = camera(frame, s(6.6), PENDIENTE_ZOOM);
  const listReady = frame >= s(0.6) + 15;

  return (
    <Paper>
      {web ? <Capture src="capturas/asistente-web.png" {...webCam} coverFooter /> : null}
      {web && listReady ? (
        <div style={{ position: "absolute", left: 0, top: 0, bottom: 0, width: 1272, background: COLOR.paper, zIndex: 1 }} />
      ) : null}
      {web && listReady ? (
        <div style={{ position: "absolute", left: 1272, right: 0, top: 0, height: 58, background: COLOR.paper, zIndex: 2 }} />
      ) : null}
      {web && listReady ? <ArticleList /> : null}
      {web ? (
        <Caption
          text="Investiga en la web"
          accent="web"
          style={{ position: "absolute", left: 100, top: 820, zIndex: 3, background: COLOR.paper, padding: "8px 0" }}
        />
      ) : null}

      {rutina ? <Capture src="capturas/asistente-rutina.png" {...rutinaCam} coverFooter /> : null}

      {pendiente ? <Capture src="capturas/rutina-pendiente.png" {...pendienteCam} /> : null}
      {pendiente ? (
        <div style={{ position: "absolute", left: 0, right: 0, top: 0, height: 184, background: COLOR.paper, zIndex: 2 }} />
      ) : null}
      {pendiente ? (
        <Caption
          text="Nada corre sin tu visto bueno"
          accent="visto bueno"
          style={{ position: "absolute", left: 100, top: 84, zIndex: 3 }}
        />
      ) : null}
      {pendiente && frame >= s(6.9) ? (
        <Cursor
          path={[
            [s(6.9), 1660, 1010],
            [s(8.2), ACTIVAR_X, ACTIVAR_Y],
            [s(9.8), ACTIVAR_X, ACTIVAR_Y],
          ]}
          clickAt={s(8.6)}
        />
      ) : null}
    </Paper>
  );
};
