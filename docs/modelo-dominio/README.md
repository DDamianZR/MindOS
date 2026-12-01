# Modelo de dominio y diagramas de actividades de MindOS (UML)

Diagramas **como código** (PlantUML), derivados de la lectura del código real de `schemas/`, `memory/`,
`agents/` y `comms/` — no de la visión original. Los SVG renderizados están en [`out/`](out/).

```bash
python docs/modelo-dominio/render.py          # regenera out/*.svg (requiere Java 11+)
python docs/modelo-dominio/render.py check    # solo valida la sintaxis
```

## 1. Modelo de dominio. Diagramas de clases

| Diagrama | Qué muestra |
|---|---|
| [00. Vista integrada](out/00-modelo-dominio.svg) | Entidades de los cuatro contextos y sus asociaciones. Archivar marca la versión vigente; no borra el nodo. |
| [01. Conocimiento](out/01-conocimiento.svg) | `ObjetoCognitivo` y sus `VersionObjeto` inmutables, `Relacion` temporal, `Fuente`, `Evidencia`, `EventoLog` y los catálogos `ObjectType`, `ObjectStatus`, `RelationType` y `SourceKind`. |
| [02. Razonamiento y agentes](out/02-razonamiento-agentes.svg) | Episodio y pasos de razonamiento, `Plan`, `Capacidad`, `SolicitudAprobacion` y el grafo Planner, Executor y Reviewer. |
| [03. Comunicación y eventos](out/03-comunicacion-eventos.svg) | Mensajes entrantes y salientes, canales CLI, REST y WhatsApp, `CloudEvent<T>` y los eventos de dominio de cada stream. |
| [04. Servicios y puertos](out/04-servicios-ia-puertos.svg) | Servicios de ingesta, contradicciones, GraphRAG, explicabilidad y consultas cognitivas, con sus puertos y adaptadores. |

Decisiones de modelado visibles en los diagramas: nada se borra (archivar = *tombstone*); actualizar =
nueva versión con `parentVersionId`; el catálogo de tipos se guarda como texto (no ENUM de BD); el
episodio de razonamiento registra el *proceso* y los objetos cognitivos el *resultado*, unidos por
`nodosCitados`.

## 2. Diagramas de actividades

Hay dos grupos. Los procesos de negocio recorren un caso de uso con un carril por componente. Los algoritmos detallan el flujo interno, con los umbrales y los fallos que el código aplica.

| Diagrama | Tipo | Caso de uso o algoritmo | Código de referencia |
|---|---|---|---|
| [A1. Captura multimodal](out/A1-captura-multimodal.svg) | Negocio | Recibe un mensaje por CLI, REST o WhatsApp, extrae texto con OCR o STT y lo ingiere como nota. Si el LLM lo clasifica como pregunta, dispara un agente y la respuesta sale por el mismo canal, salvo en CLI. | `memory/src/application/services/ingestion_pipeline.py` |
| [A2. Ingesta, deduplicación y versionado](out/A2-ingesta-dedup-versionado.svg) | Algoritmo | Deduplica por similitud de embedding con umbral 0,92, crea una versión nueva y publica el evento después de guardarlo. No hay borrado físico. | `memory/src/main.py` (`POST /api/v1/memory/ingest`) |
| [A3. Contradicciones](out/A3-deteccion-contradicciones.svg) | Algoritmo | Crea `CONTRADICTS` entre un `fact` o `hypothesis` y un vecino solo si la similitud es al menos 0,65 y el LLM confirma el conflicto. Si el LLM falla, no crea la arista. | `memory/src/application/services/contradiction_detector.py` |
| [A4. Auto-enlazado](out/A4-auto-enlazado.svg) | Algoritmo | Propone una relación hacia hasta 3 vecinos con similitud de al menos 0,65, si el LLM devuelve una etiqueta del catálogo permitido. Un fallo del LLM o de la búsqueda deja el nodo sin ese enlace. | `memory/src/application/services/ingestion_pipeline.py` |
| [A5. Contexto GraphRAG](out/A5-graphrag-contexto.svg) | Algoritmo | Parte de semillas vectoriales, expande el grafo con decaimiento 0,7 y reordena con pesos 0,50, 0,20, 0,15 y 0,15. Cada fragmento lleva una cita y la línea temporal muestra como máximo 5 hitos. | `memory/src/application/services/context_builder.py` |
| [A6. Ciclo Planner, Executor y Reviewer](out/A6-ciclo-planner-executor-reviewer.svg) | Algoritmo | Ejecuta la meta, replanifica hasta 3 veces y registra el episodio. Si la planificación falla y no hay pasos, el grafo igual intenta ejecutar y la petición termina en HTTP 500. | `agents/src/domain/planner/agent_graph.py`, `agents/src/main.py` |
| [A7. Aprobación humana](out/A7-aprobacion-humana.svg) | Negocio | Pausa una capacidad marcada como sensible hasta que el usuario la aprueba o la rechaza. Al aprobar, la ejecuta con las entradas originales y cierra el episodio. | `agents/src/domain/executor/capability_executor.py`, `agents/src/api/approvals_router.py` |
| [A8. Explicabilidad](out/A8-explicabilidad.svg) | Algoritmo | Recorre hacia atrás, hasta profundidad 3, las aristas que sustentan un nodo y adjunta los episodios que lo citan. Omite un origen ya visitado. La narración de un episodio no recorre el grafo. | `memory/src/application/services/explainability.py` |

## 3. Alcance y límites

- El modelo cubre lo que el código hace hoy. La consolidación nocturna, el resurfacing y el paso
  de `hypothesis` a `fact` están descritos en `plan/05-automatizacion.md` y no se dibujan como si
  existieran.
- `PlannerExecutorReviewerGraph` no tiene arista condicional tras `plan_step`. Si el planificador
  falla, el grafo avanza a `execute_step` con `steps = []` y `state["steps"][idx]` lanza `IndexError`
  fuera del `try`, así que la petición termina en HTTP 500. El diagrama A6 lo anota. El código no
  se modificó.
- Los nombres de clases y atributos están en español para el documento; los del código (inglés) se
  indican en las tablas de referencia.
- Complementa el diagrama C4 ([`docs/c4`](../c4)), que cubre contexto y contenedores.
