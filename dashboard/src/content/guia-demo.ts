// Guía interactiva de la demo: recorre la consola con la memoria del estudiante de la ESCOM
// (scripts/demo_escom.py). Se abre con `?guia=1` en cualquier vista. El texto largo para leer
// antes de presentar está en docs/demo/guia-demo.md.

/** Un nodo de la demo que hay que localizar en vivo: sus identificadores cambian en cada carga. */
export interface GuideNodeLookup {
  /** Parámetro de la URL que recibe el identificador encontrado. */
  param: string;
  /** Búsqueda que lo trae entre los primeros resultados. */
  search: string;
  /** Comienzo del título que lo distingue. */
  titleStartsWith: string;
}

export interface GuideLink {
  label: string;
  route: string;
  query: Record<string, string>;
}

export interface GuideStep {
  id: string;
  /** Sección de la consola, como en la navegación. */
  section: string;
  title: string;
  route: string;
  query?: Record<string, string>;
  lookup?: GuideNodeLookup;
  /** Valor de `data-guia` del elemento que se resalta en la vista. */
  target?: string;
  /** Qué hacer en pantalla. */
  steps: string[];
  /** Qué decir mientras se muestra. */
  say: string;
  /** Variantes para seguir mostrando sin salir del paso. */
  more?: { label: string; links: GuideLink[] };
  /**
   * Dónde va el panel cuando taparía lo que se muestra: arriba si lo importante queda abajo (el
   * campo del asistente), a la izquierda si queda a la derecha (el detalle de una nota).
   */
  placement?: "top" | "left";
}

export const GUIDE_STEPS: GuideStep[] = [
  {
    id: "bienvenida",
    section: "Inicio",
    title: "El semestre de Damián",
    route: "/inicio",
    steps: [
      "Presenta el personaje: 7.º semestre de Ingeniería en IA en la ESCOM, a fin de semestre.",
      "Esta semana tiene la evaluación de TT1, el parcial de Redes Neuronales y la exposición de PLN.",
    ],
    say: "MindOS no guarda notas: guarda cómo pienso. De dónde vino cada dato, por qué decidí algo, cómo cambió una idea y dónde me contradigo.",
  },
  {
    id: "cifras",
    section: "Inicio",
    title: "Todo mi semestre de un vistazo",
    route: "/inicio",
    target: "inicio-cifras",
    steps: [
      "Señala cuántos objetos hay y las dos contradicciones detectadas.",
      "Baja a «Qué hay en tu memoria»: proyectos, decisiones, tareas, hipótesis… y de qué canal llegaron.",
    ],
    say: "No son archivos sueltos. Cada cosa tiene un tipo, una importancia y una confianza: una hipótesis no vale lo mismo que un aviso oficial.",
  },
  {
    id: "buscar",
    section: "Memoria",
    title: "Buscar en lo que guardé",
    route: "/search",
    query: { q: "examen redes neuronales" },
    target: "buscar-resultados",
    steps: [
      "La búsqueda ya está hecha: «examen redes neuronales».",
      "Lee el resultado de lo que entra en el parcial: lo dicté en el Metro como nota de voz.",
    ],
    say: "Busco como recuerdo las cosas, con mis palabras, y aparece lo que guardé sin importar por dónde llegó.",
    more: {
      label: "Otras búsquedas",
      links: [
        { label: "baches noche charcos", route: "/search", query: { q: "baches noche charcos" } },
        { label: "beca", route: "/search", query: { q: "beca" } },
        { label: "yolov8 fps", route: "/search", query: { q: "yolov8 fps" } },
      ],
    },
  },
  {
    id: "origen",
    section: "Memoria",
    title: "De dónde salió cada dato",
    route: "/search",
    query: { q: "baches noche charcos" },
    lookup: { param: "nodo", search: "falsos positivos noche charcos", titleStartsWith: "Los falsos positivos de noche" },
    target: "detalle-nota",
    placement: "left",
    steps: [
      "El panel de la derecha muestra la nota abierta.",
      "Enseña su origen (un mensaje de Andrea en el grupo de WhatsApp del TT) y sus conexiones: respalda la hipótesis de la lluvia sintética.",
    ],
    say: "Si mañana dudo de un dato, sé exactamente de dónde salió y con qué se conecta.",
  },
  {
    id: "grafo",
    section: "Memoria",
    title: "El Trabajo Terminal como red",
    route: "/graph",
    lookup: { param: "node_id", search: "Trabajo Terminal detectar clasificar baches", titleStartsWith: "Trabajo Terminal:" },
    target: "grafo-lienzo",
    steps: [
      "El grafo parte del proyecto del TT.",
      "Muestra el equipo, la directora, la pregunta de qué detector usar, las pruebas, las decisiones y la idea que salió del hackathon.",
      "Toca un nodo para leer su detalle.",
    ],
    say: "Las relaciones tienen significado: esto responde a aquello, esto respalda lo otro, esto decide sobre el proyecto.",
  },
  {
    id: "tiempo",
    section: "Memoria",
    title: "Cómo cambió una idea",
    route: "/timeline",
    lookup: { param: "node_id", search: "objetivo trabajo terminal", titleStartsWith: "Objetivo general del Trabajo Terminal" },
    target: "linea-momento",
    steps: [
      "El objetivo del TT tiene tres versiones: agosto, septiembre y noviembre (el mes va en el texto).",
      "Arrastra el control «Momento» hacia la izquierda para ver qué pensaba antes de la asesoría.",
    ],
    say: "MindOS no sobrescribe. Puedo preguntar qué pensaba antes de que la directora me hiciera cambiar el enfoque.",
  },
  {
    id: "contradicciones",
    section: "Pensamiento",
    title: "Dónde mi memoria no cuadra",
    route: "/contradictions",
    query: { tema: "TT1 diciembre" },
    target: "contradicciones-resultados",
    steps: [
      "Primera: el grupo de WhatsApp dice que TT1 es el 12 de diciembre; el correo oficial de la CATT dice del 8 al 10.",
      "Segunda: el protocolo promete un dataset 100 % propio, pero en noviembre decidí preentrenar con RDD2022.",
    ],
    say: "Esto es lo que un cuaderno nunca te avisa: la entrega puede ser cuatro días antes de lo que tenía anotado.",
  },
  {
    id: "razonamiento",
    section: "Pensamiento",
    title: "Por qué elegí YOLOv8",
    route: "/explain",
    lookup: { param: "node_id", search: "YOLOv8s detector TFLite prototipo", titleStartsWith: "Decisión: YOLOv8s" },
    target: "razonamiento-resultado",
    steps: [
      "La decisión trae su evidencia: las dos pruebas (23 FPS contra 4 FPS) y la ficha de YOLOv8.",
      "Baja al episodio del agente: planeó, buscó en la memoria, revisó que la comparación fuera justa y concluyó.",
    ],
    say: "Dentro de seis meses, cuando un sinodal me pregunte por qué YOLO, la respuesta y sus pruebas están aquí.",
  },
  {
    id: "asistente",
    section: "Asistente",
    title: "Preguntarle a mi propia memoria",
    route: "/assistant",
    query: { pregunta: "¿Qué tengo que entregar antes del 10 de diciembre?" },
    target: "asistente-composer",
    placement: "top",
    steps: [
      "La pregunta ya está escrita: envíala.",
      "Mientras responde, señala al margen las notas que va consultando; cada afirmación cita su fuente.",
    ],
    say: "El asistente no inventa: responde con lo que yo guardé y me dice de dónde lo sacó.",
    more: {
      label: "Otras preguntas",
      links: [
        { label: "Preguntas tipo examen", route: "/assistant", query: { pregunta: "Hazme tres preguntas tipo examen con lo que entra en el parcial de Redes Neuronales." } },
        { label: "¿Por qué YOLOv8s?", route: "/assistant", query: { pregunta: "¿Por qué elegimos YOLOv8s y qué riesgo queda pendiente?" } },
        { label: "¿Maestría o trabajar?", route: "/assistant", query: { pregunta: "¿Me conviene más la maestría en el CIC o trabajar? Usa lo que tengo anotado." } },
      ],
    },
  },
  {
    id: "capturar",
    section: "Memoria",
    title: "Capturar algo en vivo",
    route: "/capture",
    query: { texto: "La Dra. Ríos pidió agregar una sección de trabajos relacionados con al menos 10 artículos de 2023 en adelante." },
    target: "capturar-nota",
    placement: "top",
    steps: [
      "La nota ya está escrita, como si viniera de la asesoría: guárdala.",
      "Tarda unos segundos. Después búscala con «trabajos relacionados artículos».",
    ],
    say: "Capturo en segundos, desde aquí o desde WhatsApp, y queda conectado con lo demás.",
    more: {
      label: "Comprobar",
      links: [{ label: "Buscar la nota nueva", route: "/search", query: { q: "trabajos relacionados artículos" } }],
    },
  },
  {
    id: "rutinas",
    section: "Agentes",
    title: "Que trabaje por mí",
    route: "/routines",
    target: "rutinas-lista",
    steps: [
      "Resumen del domingo: cada domingo a las 20:00 arma las entregas y exámenes de la semana.",
      "Repaso antes del parcial: el 3 de diciembre a las 21:00 me hace preguntas tipo examen.",
      "«Ejecutar ahora» usa la API de Claude y gasta saldo: úsalo solo si sobra tiempo.",
    ],
    say: "No solo recuerda: trabaja por mí cuando se lo pido, y nada corre sin que yo lo active.",
  },
  {
    id: "cierre",
    section: "Cierre",
    title: "Lo que sigue",
    route: "/inicio",
    steps: [
      "Resume: qué sé, de dónde lo saqué, qué decidí y por qué, y dónde me contradigo.",
      "Si hay tiempo, abre «Camino a producción» para mostrar el plan.",
    ],
    say: "Lo que vieron es mi semestre. Lo siguiente es llevarlo a un servidor en casa con Postgres para que viva 24/7.",
    more: {
      label: "Para cerrar",
      links: [{ label: "Camino a producción", route: "/produccion", query: {} }],
    },
  },
];
