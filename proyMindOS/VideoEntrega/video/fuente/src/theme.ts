import { loadFont as loadInter } from "@remotion/google-fonts/Inter";
import { loadFont as loadNewsreader } from "@remotion/google-fonts/Newsreader";
import { loadFont as loadMono } from "@remotion/google-fonts/JetBrainsMono";

// Las mismas tipografías y colores que la consola de MindOS (dashboard/src/app/globals.css).
const inter = loadInter("normal", { weights: ["400", "500", "700"], subsets: ["latin", "latin-ext"] });
const newsreader = loadNewsreader("normal", { weights: ["400"], subsets: ["latin", "latin-ext"] });
const newsreaderItalic = loadNewsreader("italic", { weights: ["400"], subsets: ["latin", "latin-ext"] });
const mono = loadMono("normal", { weights: ["400"], subsets: ["latin"] });

export const FONT = {
  sans: inter.fontFamily,
  serif: newsreader.fontFamily,
  serifItalic: newsreaderItalic.fontFamily,
  mono: mono.fontFamily,
};

export const COLOR = {
  paper: "#ffffff",
  band: "#fafafb",
  hairline: "#e1e2e6",
  ink: "#17191c",
  inkSoft: "#5f636e",
  iris: "#8052ff",
  irisSoft: "#efeaff",
  peach: "#fbe3d6",
  night: "#14151a",
};

export const FPS = 30;
export const WIDTH = 1920;
export const HEIGHT = 1080;

// Tiempos en segundos de la raíz (la voz marca el reloj; ver GUION.md).
export const SCENES = {
  domingo: { from: 0, duration: 6.2 },
  falta: { from: 6.2, duration: 9.2 },
  planifica: { from: 15.4, duration: 9.8 },
  herramientas: { from: 25.2, duration: 10 },
  cierre: { from: 35.2, duration: 4.8 },
} as const;

export const TOTAL_SECONDS = 40;

export const s = (seconds: number) => Math.round(seconds * FPS);
