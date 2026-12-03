# Modelo de robustez

> **Borrador generado con IA — pendiente de revisión y reescritura por el equipo.**
> Este archivo es un punto de partida. Antes de entregarlo, la persona responsable lo revisa contra
> el sistema, lo reescribe con sus palabras, completa los `[[PENDIENTE: …]]` y borra este aviso.

| Campo | Valor |
|---|---|
| Proyecto | MindOS |
| Disciplina | Análisis |
| Responsable | Diego |
| Revisó | [[PENDIENTE]] |

## Carátula de versiones

| Versión | Fecha | Autor | Descripción del cambio |
|---|---|---|---|
| 0.1 | [[PENDIENTE: fecha]] | Borrador con IA | Estructura inicial y primer contenido a partir del repositorio. |
| 1.0 | [[PENDIENTE]] | [[PENDIENTE]] | [[PENDIENTE: qué reescribiste, corregiste o agregaste]] |

## Contenido

Análisis de robustez de tres casos, con las reglas de Doug Rosenberg y Matt Stephens y del Module 10 del curso de Sun (análisis de robustez): el actor solo habla con un objeto frontera; la frontera habla con actores y con controles; el control habla con fronteras, con entidades y con otros controles; la entidad solo habla con controles. Una frontera no toca a otra frontera ni a una entidad.

Los identificadores CU-01, CU-03 y CU-04 son los que pide este borrador. CU-02 y CU-05 están en el artefacto de pruebas. El diagrama de casos de uso del repositorio no los numera así: está en [/diagrams?d=1.1](/diagrams?d=1.1).

[[PENDIENTE: si el catálogo de casos del equipo ya fijó otros números o nombres, cambia los títulos de estas tres secciones y no dejes los míos.]]

### Reglas que cumplen los tres dibujos

| De | Puede conectarse con |
|---|---|
| Actor | Frontera |
| Frontera | Actor, control |
| Control | Frontera, control, entidad |
| Entidad | Control |

La flecha del dibujo significa «le habla» o «lo usa» en el caso de uso. El orden de los mensajes no vive aquí: vive en la secuencia.

[[PENDIENTE: ¿qué cambiarías de esta decisión? ¿Partirías cada control de análisis en más de uno, o los dejarías gruesos porque el código ya los agrupa?]]

### CU-01 Capturar

El dueño manda una nota por WhatsApp, por la consola, por CLI o por REST. Los cuatro canales publican el mismo `MessageReceivedEvent`. El control de captura es `IngestionPipelineService`. La ingesta de verdad es la función `ingest_knowledge`: en el dibujo es un control distinto porque concentra el deduplicado y la versión, aunque en el código es una ruta de `memory/src/main.py` y no una clase.

El MCP no pasa por el pipeline. `mindos_ingest` llama directo a `POST /api/v1/memory/ingest` con `source.kind = "agent"` (`mcp_server/mindos_mcp/mindos_client.py`). Ese camino sí deduplica y, si el tipo es `fact` o `hypothesis`, sí busca contradicciones. No auto-enlaza ni dispara al agente: eso solo lo hace el pipeline.

La captura por canal guarda siempre `object_type: "note"` (`ingestion_pipeline.py`, `_ingest`). El detector de contradicciones no entra en este caso.

```plantuml
@startuml CU-01 Capturar
title CU-01 Capturar — robustez
allowmixing
left to right direction
skinparam linetype ortho

actor "Dueño de MindOS" as dueno
actor "WhatsApp" as wa

boundary "Canal de captura\n(puente, consola, CLI o REST)" as canal
control "IngestionPipelineService\nhandle_event" as pipe
boundary "Blobs, OCR y STT" as media
boundary "API de memoria\n/ingest, /search, /relation" as api
control "ingest_knowledge\ndedup y versión" as ingest
boundary "Puerto de embeddings" as emb
entity "Objeto cognitivo,\nversión y fuente" as nodo
entity "Evento de conocimiento" as evento
control "Auto-enlace y\n¿es pregunta?" as enlace
boundary "API de agentes\n/execute" as agentes

wa --> canal
dueno --> canal
canal --> pipe
pipe --> media
pipe --> api
pipe --> enlace
api --> ingest
ingest --> emb
ingest --> nodo
ingest --> evento
enlace --> api
enlace --> emb
enlace --> agentes
@enduml
```

| Objeto | Tipo | Qué hace en este caso | Dónde está |
|---|---|---|---|
| Canal de captura | Frontera | Recibe la nota del dueño o el mensaje que entrega WhatsApp y la convierte en un evento del bus. | Puente en `whatsapp/`; entrada `POST /api/v1/comms/inbound` |
| `IngestionPipelineService` | Control | Valida el evento, resuelve texto y medios, y llama a la API de memoria. | `memory/src/application/services/ingestion_pipeline.py` |
| Blobs, OCR y STT | Frontera | Guardan el binario y devuelven texto si hay imagen, PDF o audio. | `StoragePort`, `OcrPort`, `SttPort` |
| API de memoria | Frontera | Recibe ingest, búsqueda y alta de relación. | Rutas de `memory/src/main.py` |
| `ingest_knowledge` | Control | Embedding único, vecino ≥ 0,92, versión nueva, fuente y evento. | `memory/src/main.py` |
| Puerto de embeddings | Frontera | Devuelve el vector (768 dimensiones con `nomic-embed-text`). | `EmbeddingPort`; `memory/src/config.py` |
| Objeto, versión y fuente | Entidad | Lo que se persiste. Nada se borra: archivar es otra operación. | `save_node`, `save_node_version`, `save_source` |
| Evento de conocimiento | Entidad | `knowledge.created` o `knowledge.updated`, más `relation.created` si el modo es `link`. | `event_log` y el bus |
| Auto-enlace y clasificación | Control | Hasta 3 vecinos con puntuación ≥ 0,65 y, si el texto es pregunta y el canal no es CLI, `POST /execute` con `reply_to`. | Métodos `_auto_link` y `_maybe_dispatch_agent` |
| API de agentes | Frontera | Recibe la meta cuando el mensaje era una pregunta. | `POST /api/v1/agents/execute` |

Umbrales usados en el dibujo: deduplicado 0,92 (`DEDUP_SIMILARITY_THRESHOLD`); auto-enlace 0,65 y tope 3 (`AUTO_LINK_SIMILARITY_THRESHOLD`, `AUTO_LINK_TOP_K`). La búsqueda pide `limit = 4` porque suma uno para poder saltarse a sí misma.

[[PENDIENTE: ¿qué cambiarías de esta decisión? El dibujo separa el pipeline de `ingest_knowledge`. En el código uno llama al otro por HTTP de loopback. ¿Los fusionarías en un solo control?]]

### CU-03 Preguntar al asistente

El dueño escribe en la consola o en Telegram. Los dos son fronteras distintas: no se hablan entre sí. Las dos llegan al mismo control de turno.

Telegram no llama a Agents en directo. `TelegramConversationService` habla con el puerto del asistente, y el adaptador de ese puerto pega al Gateway (`telegram/tests/test_gateway_assistant.py` cubre 404, 409, 401 y 502). En análisis, ese HTTP es la frontera «Gateway». La consola también entra por el Gateway; aquí el control del proxy es quien autentica y reenvía el SSE.

Un segundo mensaje de la misma conversación, mientras el primero sigue en curso, no llega al modelo: `assistant_chat` responde 409 (`agents/src/api/assistant_router.py`).

```plantuml
@startuml CU-03 Preguntar al asistente
title CU-03 Preguntar al asistente — robustez
allowmixing
left to right direction
skinparam linetype ortho

actor "Dueño de MindOS" as dueno

boundary "Consola\n(vista Asistente)" as consola
boundary "Chat de Telegram" as tg
control "TelegramConversationService" as tgSvc
boundary "Gateway HTTP" as gwHttp
control "require_auth y\nproxy del chat" as gw
control "assistant_chat" as chat
entity "Conversación" as conv
control "ClaudePersonalAgent" as agente
boundary "API de Claude" as claude
control "AssistantToolbox" as caja
control "ContextBuilderService" as ctx
entity "ContextBundle" as bundle

dueno --> consola
dueno --> tg
consola --> gw
tg --> tgSvc
tgSvc --> gwHttp
gwHttp --> chat
gw --> chat
chat --> conv
chat --> agente
agente --> claude
agente --> caja
caja --> ctx
ctx --> bundle
@enduml
```

| Objeto | Tipo | Qué hace en este caso | Dónde está |
|---|---|---|---|
| Consola | Frontera | El dueño escribe y lee el SSE. | `dashboard/src/lib/assistant-client.ts` |
| Chat de Telegram | Frontera | Recibe texto, comandos y el aviso de «escribiendo…». | `ChatChannelPort` |
| `TelegramConversationService` | Control | Autoriza el `user_id`, serializa el chat, traduce 409 y parte el HTML. | `telegram/src/application/services/conversation_service.py` |
| Gateway HTTP | Frontera | Lo que el canal de Telegram llama. | Adaptador hacia el Gateway |
| `require_auth` y el proxy | Control | API key o JWT. Límite 120/60 s por IP; si el limitador falla, deja pasar. Reenvía `text/event-stream` evento a evento. | `gateway/src/main.py` |
| `assistant_chat` | Control | Crea o carga la conversación, rechaza la ocupada con 409 y guarda al cerrar el turno. | `agents/src/api/assistant_router.py` |
| Conversación | Entidad | Historial del proveedor y transcripción. | `ConversationStorePort` |
| `ClaudePersonalAgent` | Control | Bucle de rondas, reintento de JSON (máximo 2) y reversión del turno. | `claude_personal_agent.py` |
| API de Claude | Frontera | `beta.messages.stream`. También ejecuta `web_search` y `web_fetch` en sus servidores (5 usos cada una). | Cliente Anthropic |
| `AssistantToolbox` | Control | Nueve herramientas locales. Un fallo vuelve como `tool_result` de error. | `toolbox.py` |
| `ContextBuilderService` | Control | Arma el contexto cuando la herramienta es `search_memory` (`depth=1`). | `context_builder.py` |
| `ContextBundle` | Entidad | Fragmentos citados, relaciones y como máximo 5 hitos. | `schemas/.../memory_dto.py` |

`search_memory` en código no llama a `ContextBuilderService` por su nombre: llama a `MemoryGatewayPort.search_context`, que hace `POST /api/v1/memory/context`. En el dibujo ese salto es control → control. El diagrama de comunicación es el que muestra el HTTP.

[[PENDIENTE: ¿qué cambiarías de esta decisión? ¿Dibujarías el Gateway una sola vez, como control, también para Telegram, y dejarías el HTTP solo en la secuencia?]]

### CU-04 Resolver aprobación

El dueño abre la bandeja y aprueba o rechaza. La capacidad sensible no se ejecutó cuando el grafo se pausó: `CapabilityExecutor.execute_step` solo persistió el `ApprovalRequest` (`capability_executor.py`). Resolver llama a `execute_capability_by_name`, que ya no vuelve a pedir aprobación.

Una API key no puede hacer este `POST`. `_requires_human` responde 403 y el proxy no reenvía (`gateway/src/main.py`, `_HUMAN_ONLY_ROUTES`). Hace falta el JWT de la sesión.

```plantuml
@startuml CU-04 Resolver aprobación
title CU-04 Resolver aprobación — robustez
allowmixing
left to right direction
skinparam linetype ortho

actor "Dueño de MindOS" as dueno

boundary "Bandeja\n/approvals" as bandeja
control "Gateway\nrequire_auth y _requires_human" as gw
control "resolve_approval" as resolver
entity "ApprovalRequest" as solicitud
control "CapabilityExecutor\nexecute_capability_by_name" as exec
boundary "Servicio proveedor\nde la capacidad" as proveedor
control "HttpReasoningRecorder" as traza
entity "Episodio de razonamiento" as episodio

dueno --> bandeja
bandeja --> gw
gw --> resolver
resolver --> solicitud
resolver --> exec
exec --> proveedor
resolver --> traza
traza --> episodio
@enduml
```

| Objeto | Tipo | Qué hace en este caso | Dónde está |
|---|---|---|---|
| Bandeja | Frontera | Lista las pendientes y manda `{approved, resolved_by}`. | Consola, ruta de aprobaciones |
| Gateway | Control | 401 sin credencial. 403 si la identidad es `"service"`. Con JWT, hace de proxy. | `require_auth`, `_requires_human` |
| `resolve_approval` | Control | 404 si no existe. 409 si `status` ya no es `pending`. Si `approved` es falso, no despacha y el texto queda «Rechazada por el usuario; la capacidad no se ejecutó.» Si es verdadero, ejecuta y marca `executed` solo cuando el resultado es `completed`. | `agents/src/api/approvals_router.py` |
| `ApprovalRequest` | Entidad | Guarda capacidad, inputs, episodio, paso y `reply_to`. | `ApprovalPort` |
| `CapabilityExecutor` | Control | Despacha por el nombre ya guardado. Sin URL, simula. | `execute_capability_by_name` |
| Servicio proveedor | Frontera | El `POST` al `endpoint_path` de la capacidad. | `service_url_resolver` |
| `HttpReasoningRecorder` | Control | Pide el siguiente `step_index` y, si Memory no responde, usa 0. Graba el paso y cierra el episodio: `rejected`, `completed` o `failed`. | `approvals_router.py` |
| Episodio | Entidad | Deja de quedar congelado en `pending_approval`. | Thinking Graph, `memory/src/api/thinking_router.py` |

[[PENDIENTE: ¿qué cambiarías de esta decisión? Al rechazar, el episodio se cierra. ¿Querrías poder reabrir la misma meta sin volver a planificar?]]

### Cómo se convierten estos dibujos en secuencia y en comunicación

La robustez dice quién existe y quién puede hablar con quién. No dice el orden. La secuencia ordena esas mismas conversaciones en el tiempo. El diagrama de comunicación conserva los enlaces y los numera, sin línea de vida.

| Caso | Robustez | Secuencia en [/diagrams?d=1.3](/diagrams?d=1.3) | Qué se pliega |
|---|---|---|---|
| CU-01 | Canal, pipeline, API de memoria, entidades | «Un mensaje de WhatsApp hasta la ingesta y el auto-enlace» (`docs/uml/src/interaccion/secuencia-captura-whatsapp.puml`) | La frontera del canal se parte en WhatsApp, el puente Baileys y Comms. Redis aparece como cola. Postgres concentra las entidades. Ollama concentra el puerto de embeddings y el LLM del auto-enlace. |
| CU-03 | Consola o Telegram, Gateway, `assistant_chat`, Claude, toolbox, contexto | La secuencia de meta (`secuencia-ejecucion-agente.puml`) es el otro camino, el de `POST /execute`. El turno del asistente está numerado en [/diagrams?d=1.12](/diagrams?d=1.12) | 1.12 funde `require_auth` y el proxy en Gateway, funde `assistant_chat` y `ClaudePersonalAgent` en Agents, y muestra el `POST /api/v1/memory/context` que en robustez es el enlace toolbox → `ContextBuilderService`. Telegram no está en 1.12: ese dibujo sale de la consola. |
| CU-04 | Bandeja, Gateway, `resolve_approval`, solicitud, ejecutor, episodio | «Una aprobación pendiente que se resuelve desde el Dashboard» (`docs/uml/src/interaccion/secuencia-aprobacion.puml`) | La frontera de bandeja es el Dashboard. `ApprovalRequest` es el participante `ApprovalPort`. El proveedor y Memory (Thinking Graph) son las dos fronteras que el control toca al final. |

Regla práctica para no romper el análisis al pasar al diseño:

1. Cada frontera que ve el actor se vuelve el primer participante (consola, puente, bandeja).
2. Cada control se vuelve un participante o un método de ese participante. Si dos controles viven en el mismo proceso y se llaman por HTTP de loopback (pipeline → ingest), la secuencia puede mostrar los dos, como ya hace 1.3.
3. La entidad no gana una flecha propia hacia una frontera. En la secuencia la toca el control que la guarda (el API de memoria escribe en PostgreSQL; `resolve_approval` escribe el episodio a través del recorder).
4. El diagrama de comunicación 1.12 no añade objetos: numera el mismo turno de CU-03. Los doce mensajes de ese dibujo (del `POST` del chat al `done` del SSE, pasando por `search_memory` y el `ContextBundle`) son el orden que la robustez se negó a dibujar.

[/diagrams?d=1.12](/diagrams?d=1.12) anota además que, si la conversación ya tiene un turno en curso, Agents responde 409. Ese rechazo es el control `assistant_chat` cortando antes de hablar con Claude. En robustez no hace falta otro objeto.

[[PENDIENTE: ¿qué cambiarías de esta decisión? ¿Añadirías a Telegram como participante de 1.12 o lo dejarías solo en la secuencia del canal?]]

## Referencias

- Rosenberg, Doug y Stephens, Matt. *Use Case Driven Object Modeling with UML: Theory and Practice*. Apress. Capítulo de robustness analysis (reglas actor–frontera–control–entidad).
- Sun Microsystems. *Object-Oriented Analysis and Design Using UML*, Module 10: Robustness Analysis. [[PENDIENTE: completa la ficha bibliográfica con la edición que usa el PDF del curso]]
- Diagramas ya publicados: [/diagrams?d=1.1](/diagrams?d=1.1), [/diagrams?d=1.3](/diagrams?d=1.3), [/diagrams?d=1.12](/diagrams?d=1.12).
- Archivos del repositorio en los que se basa: `docs/uml/src/comportamiento/casos-de-uso-captura.puml`, `docs/uml/src/comportamiento/casos-de-uso-consulta.puml`, `docs/uml/src/interaccion/secuencia-captura-whatsapp.puml`, `docs/uml/src/interaccion/secuencia-aprobacion.puml`, `docs/uml/src/interaccion/secuencia-ejecucion-agente.puml`, `memory/src/application/services/ingestion_pipeline.py`, `memory/src/main.py`, `memory/src/config.py`, `memory/src/application/services/context_builder.py`, `mcp_server/mindos_mcp/mindos_client.py`, `agents/src/api/assistant_router.py`, `agents/src/infrastructure/adapters/claude_personal_agent.py`, `agents/src/application/assistant/toolbox.py`, `agents/src/api/approvals_router.py`, `agents/src/domain/executor/capability_executor.py`, `gateway/src/main.py`, `telegram/src/application/services/conversation_service.py`, `dashboard/src/content/diagrams/uml.ts`.

## Uso de IA

| Pregunta | Respuesta |
|---|---|
| ¿Qué herramienta se usó? | [[PENDIENTE: herramienta y modelo]] |
| ¿Para qué? | Generar la estructura y un primer borrador a partir del código y la documentación del repositorio. |
| ¿Qué cambió el equipo? | [[PENDIENTE: qué partes reescribiste, qué estaba mal o faltaba, qué decidiste distinto]] |
| ¿Quién lo revisó? | [[PENDIENTE: responsable]] lo reescribió; [[PENDIENTE: otra persona]] lo revisó. |
| ¿Qué partes son 100 % del equipo? | [[PENDIENTE]] |
