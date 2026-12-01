// Cómo funciona MindOS, en un solo lugar: lo usan la página pública /como-funciona y la guía
// paso a paso dentro de la consola, para que las dos expliquen lo mismo con las mismas palabras.

import type { Tone } from "@/components/ui";

export interface Pillar {
  id: "captura" | "memoria" | "pensamiento" | "agente";
  tone: Tone;
  title: string;
  /** La idea en una frase. */
  summary: string;
  /** Qué pasa por dentro, en 2-3 frases sin jerga. */
  detail: string;
  /** Dónde se ve en la consola. */
  where: Array<{ label: string; href: string }>;
}

export const PILLARS: Pillar[] = [
  {
    id: "captura",
    tone: "actividad",
    title: "Capturas",
    summary: "Le das a MindOS lo que piensas, decides o lees, por donde te quede más cómodo.",
    detail:
      "Una nota escrita, un PDF, una imagen, un audio o un mensaje de WhatsApp. MindOS extrae el texto, lo clasifica (idea, decisión, tarea, hipótesis…) y guarda de dónde salió.",
    where: [{ label: "Capturar", href: "/capture" }],
  },
  {
    id: "memoria",
    tone: "memoria",
    title: "Se guarda como un grafo",
    summary: "Cada cosa que guardas es un nodo con versiones, fuentes y relaciones con lo demás.",
    detail:
      "Nada se sobrescribe: si cambias de opinión queda la versión anterior con su fecha. Los nodos se enlazan solos con lo que ya sabías, así que puedes buscar por significado y ver cómo se conecta todo.",
    where: [
      { label: "Buscar", href: "/search" },
      { label: "Grafo", href: "/graph" },
      { label: "Línea de tiempo", href: "/timeline" },
    ],
  },
  {
    id: "pensamiento",
    tone: "pensamiento",
    title: "Razona con lo que sabes",
    summary: "MindOS explica de dónde sale cada conclusión y te avisa cuando te contradices.",
    detail:
      "Cada respuesta cita las notas en las que se apoya y puedes abrir su razonamiento paso a paso. Si una decisión nueva choca con una anterior, aparece en Contradicciones para que decidas cuál vale.",
    where: [
      { label: "Razonamiento", href: "/explain" },
      { label: "Siete preguntas", href: "/cognitive" },
      { label: "Contradicciones", href: "/contradictions" },
    ],
  },
  {
    id: "agente",
    tone: "agente",
    title: "Un agente que trabaja por ti",
    summary: "Conversas con tu memoria y el agente puede investigar, proponer rutinas y actuar con tu permiso.",
    detail:
      "El asistente busca en tu memoria y en la web, y responde citando. Puede programar rutinas (por ejemplo, un resumen cada lunes), pero las que propone no corren hasta que las actives, y las acciones delicadas esperan tu aprobación.",
    where: [
      { label: "Asistente", href: "/assistant" },
      { label: "Rutinas", href: "/routines" },
      { label: "Aprobaciones", href: "/approvals" },
    ],
  },
];

/** Las reglas que hacen que MindOS sea de fiar, en una línea cada una. */
export const PRINCIPLES: Array<{ title: string; body: string }> = [
  { title: "Tus datos son tuyos", body: "La memoria vive en tu servidor. La consola publicada no guarda nada." },
  { title: "Todo tiene fuente", body: "Cada respuesta dice de qué notas sale; si no lo sabe, lo dice." },
  { title: "Tú decides", body: "Rutinas propuestas y acciones delicadas esperan tu visto bueno." },
  { title: "Sabes lo que cuesta", body: "La consola muestra el gasto del asistente y avisa si una rutina se dispara." },
];

/** Pasos de la guía dentro de la consola. `target` es el valor de `data-tour` en la interfaz. */
export interface TourStep {
  target: string;
  title: string;
  body: string;
}

export const TOUR_STEPS: TourStep[] = [
  {
    target: "inicio",
    title: "Tu portada",
    body: "Aquí ves de un vistazo qué hay en tu memoria, lo que pensaste hace poco y cuánto lleva gastado el asistente.",
  },
  {
    target: "capturar",
    title: "Captura algo",
    body: "Empieza por aquí: una nota, un PDF, una foto o un audio. MindOS lo clasifica y lo enlaza con lo que ya sabías.",
  },
  {
    target: "memoria",
    title: "Tu memoria",
    body: "Busca por significado, recorre el grafo de relaciones o mira la línea de tiempo de cómo cambiaron tus ideas.",
  },
  {
    target: "pensamiento",
    title: "Pensamiento",
    body: "Abre el razonamiento detrás de una conclusión, hazte las siete preguntas clave y resuelve contradicciones.",
  },
  {
    target: "preguntar",
    title: "Pregúntale a tu memoria",
    body: "El asistente responde con lo que guardaste y cita sus fuentes. También puede buscar en la web si se lo pides.",
  },
  {
    target: "agentes",
    title: "Agentes",
    body: "Rutinas que corren solas a la hora que digas y aprobaciones pendientes. Nada de lo que propone el agente corre sin tu permiso.",
  },
  {
    target: "diagramas",
    title: "Cómo está hecho",
    body: "El catálogo de diagramas del sistema y el camino a producción, por si quieres ver qué hay debajo.",
  },
  {
    target: "cuenta",
    title: "Vuelve cuando quieras",
    body: "Esta guía queda en el menú de tu cuenta, en «Ver la guía». Ya puedes empezar.",
  },
];
