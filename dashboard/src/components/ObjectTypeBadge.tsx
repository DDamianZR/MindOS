import { Badge, type Tone } from "@/components/ui";

// Un color por tipo vuelve ilegible el grafo: las insignias usan las cuatro
// categorías del sistema, cada una con el mismo significado en toda la app.
const CATEGORY_TYPES: Record<Tone, readonly string[]> = {
  memoria: [
    "note",
    "document",
    "resource",
    "fact",
    "evidence",
    "concept",
    "person",
    "project",
    "technology",
    "event",
    "conversation",
  ],
  pensamiento: ["idea", "question", "hypothesis", "insight", "observation", "investigation", "experience"],
  agente: ["task", "decision", "outcome"],
  actividad: ["learning"],
};

const TONE_BY_TYPE = new Map<string, Tone>(
  (Object.entries(CATEGORY_TYPES) as Array<[Tone, readonly string[]]>).flatMap(([tone, types]) =>
    types.map((type) => [type, tone] as const),
  ),
);

const TYPE_LABELS: Record<string, string> = {
  note: "nota",
  idea: "idea",
  document: "documento",
  conversation: "conversación",
  concept: "concepto",
  person: "persona",
  project: "proyecto",
  task: "tarea",
  resource: "recurso",
  technology: "tecnología",
  event: "evento",
  observation: "observación",
  experience: "experiencia",
  question: "pregunta",
  hypothesis: "hipótesis",
  investigation: "investigación",
  evidence: "evidencia",
  decision: "decisión",
  outcome: "resultado",
  learning: "aprendizaje",
  fact: "hecho",
  insight: "hallazgo",
};

export function objectTypeCategory(objectType: string | null | undefined): Tone | undefined {
  if (!objectType) return undefined;
  return TONE_BY_TYPE.get(objectType);
}

export function ObjectTypeBadge({ objectType }: { objectType: string | null | undefined }) {
  const label = objectType ? (TYPE_LABELS[objectType] ?? objectType) : "sin tipo";
  return <Badge tone={objectTypeCategory(objectType)}>{label}</Badge>;
}
