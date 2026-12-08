// Diagramas de la consola: los mismos del documento de entregables, como capturas de draw.io.
// Los archivos editables y sus capturas están en la subcarpeta `diagramas/` de cada artefacto.
// Si cambia un diagrama, se vuelve a capturar ahí y se copia a `public/diagrams/` con el nombre
// de su `slug`.

export interface Diagram {
  slug: string;
  /** Sección del documento de entregables donde aparece. */
  section: string;
  title: string;
  description: string;
  image: string;
  width: number;
  height: number;
  /** Ruta del archivo editable desde la raíz del repositorio. */
  drawio: string;
}

export interface DiagramPhase {
  id: string;
  title: string;
  /** Primer número de sección del documento que le corresponde. */
  chapter: string;
}

export const DIAGRAM_PHASES: DiagramPhase[] = [
  { id: "requerimientos", title: "Requerimientos", chapter: "2" },
  { id: "analisis", title: "Análisis", chapter: "3" },
  { id: "diseno", title: "Diseño", chapter: "4" },
  { id: "implementacion", title: "Implementación", chapter: "5" },
];

export const DIAGRAMS: Diagram[] = [
  {"slug": "actores", "section": "2.3", "title": "Actores de sistema", "description": "Actores de sistema y lo que piden a MindOS.", "image": "/diagrams/actores.png", "width": 1920, "height": 893, "drawio": "entregables/2-requerimientos/2.03-actores/diagramas/mindos-actores-1.drawio"},
  {"slug": "mapa-de-caracteristicas", "section": "2.6", "title": "Mapa de características", "description": "Mapa de características de MindOS.", "image": "/diagrams/mapa-de-caracteristicas.png", "width": 1920, "height": 760, "drawio": "entregables/2-requerimientos/2.06-mapa-de-caracteristicas/diagramas/mindos-mapa-de-caracteristicas-1.drawio"},
  {"slug": "modelo-de-ambiente", "section": "3.1", "title": "Modelo de ambiente", "description": "Modelo de ambiente (System Landscape de MindOS).", "image": "/diagrams/modelo-de-ambiente.png", "width": 1920, "height": 1500, "drawio": "entregables/3-analisis/3.01-modelo-de-ambiente/diagramas/mindos-modelo-de-ambiente-1.drawio"},
  {"slug": "contexto-c4", "section": "3.2", "title": "Contexto C4", "description": "Diagrama de contexto C4 de MindOS.", "image": "/diagrams/contexto-c4.png", "width": 1920, "height": 1472, "drawio": "entregables/3-analisis/3.02-modelo-de-contexto/diagramas/mindos-contexto-c4.drawio"},
  {"slug": "casos-de-uso", "section": "3.3", "title": "Casos de uso", "description": "Diagrama de casos de uso de captura de conocimiento.", "image": "/diagrams/casos-de-uso.png", "width": 1920, "height": 1045, "drawio": "entregables/3-analisis/3.03-casos-de-uso/diagramas/mindos-casos-de-uso.drawio"},
  {"slug": "clases", "section": "3.5", "title": "Modelo de dominio", "description": "Diagrama de clases del modelo de dominio.", "image": "/diagrams/clases.png", "width": 1920, "height": 760, "drawio": "entregables/3-analisis/3.05-modelo-de-dominio/diagramas/mindos-clases.drawio"},
  {"slug": "diccionario", "section": "3.6", "title": "Diccionario de datos", "description": "Diagrama del diccionario de datos.", "image": "/diagrams/diccionario.png", "width": 1920, "height": 1500, "drawio": "entregables/3-analisis/3.06-diccionario-de-datos/diagramas/mindos-diccionario.drawio"},
  {"slug": "estados", "section": "3.8", "title": "Estados del objeto cognitivo", "description": "Máquina de estados del ciclo de vida de un objeto cognitivo.", "image": "/diagrams/estados.png", "width": 1920, "height": 891, "drawio": "entregables/3-analisis/3.08-modelo-de-comportamiento/diagramas/mindos-estados.drawio"},
  {"slug": "algoritmo", "section": "3.9", "title": "Flujo del turno del asistente", "description": "Diagrama de flujo del turno del asistente.", "image": "/diagrams/algoritmo.png", "width": 1920, "height": 1359, "drawio": "entregables/3-analisis/3.09-algoritmos/diagramas/mindos-algoritmo.drawio"},
  {"slug": "navegacion", "section": "3.10", "title": "Navegación de la consola", "description": "Flujo de navegación de la consola.", "image": "/diagrams/navegacion.png", "width": 1920, "height": 956, "drawio": "entregables/3-analisis/3.10-flujo-de-navegacion/diagramas/mindos-navegacion.drawio"},
  {"slug": "storyboard", "section": "3.11", "title": "Storyboard", "description": "Storyboard: capturar y recuperar.", "image": "/diagrams/storyboard.png", "width": 1920, "height": 790, "drawio": "entregables/3-analisis/3.11-storyboard/diagramas/mindos-storyboard.drawio"},
  {"slug": "estilo-arquitectonico", "section": "4.1", "title": "Estilo arquitectónico", "description": "Estilo arquitectónico: clientes, Gateway, microservicios y adaptadores.", "image": "/diagrams/estilo-arquitectonico.png", "width": 1920, "height": 1500, "drawio": "entregables/4-diseno/4.01-estilo-arquitectonico/diagramas/mindos-estilo-arquitectonico-1.drawio"},
  {"slug": "arquitectura", "section": "4.1", "title": "Microservicios", "description": "Diagrama de microservicios (estilo arquitectónico).", "image": "/diagrams/arquitectura.png", "width": 1920, "height": 1500, "drawio": "entregables/4-diseno/4.01-estilo-arquitectonico/diagramas/mindos-arquitectura.drawio"},
  {"slug": "objetos", "section": "4.2", "title": "Objetos de una decisión", "description": "Diagrama de objetos de una decisión con versiones.", "image": "/diagrams/objetos.png", "width": 1920, "height": 1500, "drawio": "entregables/4-diseno/4.02-modelo-de-objetos/diagramas/mindos-objetos.drawio"},
  {"slug": "robustez-cu-01", "section": "4.3", "title": "Robustez de CU-01 Capturar", "description": "Diagrama de robustez de CU-01 Capturar.", "image": "/diagrams/robustez-cu-01.png", "width": 1920, "height": 866, "drawio": "entregables/4-diseno/4.03-modelo-de-robustez/diagramas/mindos-modelo-de-robustez-1.drawio"},
  {"slug": "robustez-cu-03", "section": "4.3", "title": "Robustez de CU-03 Preguntar", "description": "Diagrama de robustez de CU-03 Preguntar al asistente.", "image": "/diagrams/robustez-cu-03.png", "width": 1920, "height": 797, "drawio": "entregables/4-diseno/4.03-modelo-de-robustez/diagramas/mindos-modelo-de-robustez-2.drawio"},
  {"slug": "robustez-cu-04", "section": "4.3", "title": "Robustez de CU-04 Aprobar", "description": "Diagrama de robustez de CU-04 Resolver una aprobación.", "image": "/diagrams/robustez-cu-04.png", "width": 1920, "height": 844, "drawio": "entregables/4-diseno/4.03-modelo-de-robustez/diagramas/mindos-modelo-de-robustez-3.drawio"},
  {"slug": "secuencia", "section": "4.4", "title": "Secuencia del Gateway", "description": "Diagrama de secuencia de autenticación y proxy en el Gateway.", "image": "/diagrams/secuencia.png", "width": 1920, "height": 1477, "drawio": "entregables/4-diseno/4.04-modelo-de-interaccion/diagramas/mindos-secuencia.drawio"},
  {"slug": "comunicacion", "section": "4.4", "title": "Comunicación de un turno", "description": "Diagrama de comunicación de un turno del asistente.", "image": "/diagrams/comunicacion.png", "width": 1920, "height": 1250, "drawio": "entregables/4-diseno/4.04-modelo-de-interaccion/diagramas/mindos-comunicacion.drawio"},
  {"slug": "componentes-c4", "section": "4.5", "title": "Componentes C4 de Memory", "description": "Diagrama de componentes C4 del servicio Memory.", "image": "/diagrams/componentes-c4.png", "width": 1920, "height": 1347, "drawio": "entregables/4-diseno/4.05-componentes/diagramas/mindos-componentes-c4.drawio"},
  {"slug": "componentes", "section": "4.5", "title": "Componentes UML", "description": "Diagrama de componentes UML del sistema.", "image": "/diagrams/componentes.png", "width": 1920, "height": 1138, "drawio": "entregables/4-diseno/4.05-componentes/diagramas/mindos-componentes.drawio"},
  {"slug": "componentes-memory-agents", "section": "4.5", "title": "Componentes de Memory y Agents", "description": "Componentes de Memory, Agents y el borde del sistema.", "image": "/diagrams/componentes-memory-agents.png", "width": 1920, "height": 1433, "drawio": "entregables/4-diseno/4.05-componentes/diagramas/mindos-componentes-1.drawio"},
  {"slug": "despliegue", "section": "4.6", "title": "Despliegue", "description": "Diagrama de despliegue.", "image": "/diagrams/despliegue.png", "width": 1920, "height": 1127, "drawio": "entregables/4-diseno/4.06-modelo-de-despliegue/diagramas/mindos-despliegue.drawio"},
  {"slug": "despliegue-nodos", "section": "4.6", "title": "Nodos de presentación y objetivo", "description": "Despliegue: nodo de presentación y nodo objetivo.", "image": "/diagrams/despliegue-nodos.png", "width": 1920, "height": 1500, "drawio": "entregables/4-diseno/4.06-modelo-de-despliegue/diagramas/mindos-modelo-de-despliegue-1.drawio"},
  {"slug": "clases-capturar", "section": "5.1", "title": "Clases de capturar", "description": "Clases que participan en capturar: petición, puertos y respuesta.", "image": "/diagrams/clases-capturar.png", "width": 1920, "height": 1500, "drawio": "entregables/5-implementacion-y-pruebas/5.01-codigo/diagramas/mindos-clases-de-codigo-1.drawio"},
  {"slug": "clases-contexto", "section": "5.1", "title": "Clases del constructor de contexto", "description": "Clases del constructor de contexto.", "image": "/diagrams/clases-contexto.png", "width": 1920, "height": 1150, "drawio": "entregables/5-implementacion-y-pruebas/5.01-codigo/diagramas/mindos-clases-de-codigo-2.drawio"},
  {"slug": "clases-asistente", "section": "5.1", "title": "Clases del asistente", "description": "Clases del asistente personal.", "image": "/diagrams/clases-asistente.png", "width": 1920, "height": 988, "drawio": "entregables/5-implementacion-y-pruebas/5.01-codigo/diagramas/mindos-clases-de-codigo-3.drawio"},
];

export function phaseOf(diagram: Diagram): DiagramPhase | undefined {
  const chapter = diagram.section.split(".")[0];
  return DIAGRAM_PHASES.find((phase) => phase.chapter === chapter);
}
