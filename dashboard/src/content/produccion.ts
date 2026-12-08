// Camino a producción: los stages del plan (`plan/07-runway-a-produccion.md` y
// `plan/06-produccion-despliegue.md`) con su avance.
// Es una página pública: nada de IPs, dominios, puertos internos de la LAN ni secretos.

export type ProductionState = "hecho" | "en_curso" | "pendiente";

export interface ProductionStage {
  id: string;
  title: string;
  state: ProductionState;
  /** Qué demuestra la puerta del stage, en una frase. */
  gate: string;
}

export const PRODUCTION_STAGES: ProductionStage[] = [
  { id: "0", title: "Arranque en el servidor", state: "en_curso", gate: "El stack levanta sano con Docker en el servidor." },
  { id: "1", title: "Knowledge Core", state: "en_curso", gate: "Ingesta, búsqueda y versiones contra Postgres real." },
  { id: "2", title: "Thinking Graph", state: "en_curso", gate: "El razonamiento se reconstruye y se explica." },
  { id: "3", title: "Expuesto y seguro", state: "pendiente", gate: "Solo el 443 abierto, TLS y restore probado." },
  { id: "4", title: "Interfaces", state: "en_curso", gate: "Consola, MCP y PWA, con métricas y alertas." },
  { id: "5", title: "Automatización", state: "pendiente", gate: "Consolidación, resurfacing e investigación en horario." },
  { id: "6", title: "Go-live", state: "pendiente", gate: "Smoke verde, runbook, respaldos y tag de release." },
];
