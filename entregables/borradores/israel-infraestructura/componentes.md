# Definición de componentes de software

> **Borrador generado con IA — pendiente de revisión y reescritura por el equipo.**
> Este archivo es un punto de partida. Antes de entregarlo, la persona responsable lo revisa contra
> el sistema, lo reescribe con sus palabras, completa los `[[PENDIENTE: …]]` y borra este aviso.

| Campo | Valor |
|---|---|
| Proyecto | MindOS |
| Disciplina | Diseño |
| Responsable | Israel |
| Revisó | [[PENDIENTE]] |

## Carátula de versiones

| Versión | Fecha | Autor | Descripción del cambio |
|---|---|---|---|
| 0.1 | [[PENDIENTE: fecha]] | Borrador con IA | Estructura inicial y primer contenido a partir del repositorio. |
| 1.0 | [[PENDIENTE]] | [[PENDIENTE]] | [[PENDIENTE: qué reescribiste, corregiste o agregaste]] |

## Contenido

Un componente, en el sentido de este artefacto, es una parte del sistema con una interfaz y una implementación reemplazable. En MindOS la interfaz es un puerto (`application/ports/`, clase abstracta) y la implementación es un adaptador. La regla está en `plan/README.md`: `domain/` y `application/` no importan `infrastructure/`.

Dos diagramas del catálogo ya muestran el corte grueso y el interior de Memory. No se redibujan aquí:

- Servicios visibles y despiece de Memory: [/diagrams?d=1.6](/diagrams?d=1.6) (`docs/uml/src/estructura/componentes.puml` y `docs/uml/src/estructura/c4-componentes-memory.puml`).
- Componentes C4 de Memory, el único de ese nivel en el repositorio: [/diagrams?d=3.3](/diagrams?d=3.3).

Las clases generadas desde el código están en [/diagrams?d=3.4](/diagrams?d=3.4).

### 1. Componentes por servicio

`main.py` (o el módulo de arranque) es la composición: elige adaptadores y monta las rutas. No es un puerto.

| Servicio | Componentes de aplicación y de dominio | Rutas que exponen | Arranque |
|---|---|---|---|
| Memory | `IngestionPipelineService`, `ContradictionDetectorService`, `CognitiveQueryService`, `ContextBuilderService`, `ExplainabilityService`, `StatsService` (`memory/src/application/services/`). No hay paquete `domain/`: los tipos compartidos viven en `schemas/mindos_schemas/domain/`. | En `memory/src/main.py`: `POST /api/v1/memory/ingest`, archivo y restauración, búsqueda, historia, procedencia, viaje en el tiempo, relaciones, vecinos, contexto y barrido de contradicciones. `memory/src/api/thinking_router.py` bajo `/api/v1/thinking`. `memory/src/api/cognitive_router.py` bajo `/api/v1/cognitive`. `memory/src/api/stats_router.py`: `GET /api/v1/memory/stats`. | `memory/src/main.py` |
| Agents | Dominio: `Planner`, `LlmPlanner`, `Executor`, `CapabilityExecutor`, `Reviewer`, `LlmReviewer`, `PlannerExecutorReviewerGraph` (`agents/src/domain/`). Aplicación: `AssistantToolbox`, `RoutineRunner`. | `assistant_router` (`/api/v1/agents/assistant`), `approvals_router` (`/api/v1/approvals`), `routines_router` (`/api/v1/agents/routines`). | `agents/src/main.py` |
| Gateway | `gateway/src/application/services/security.py` (hash de contraseña, JWT y API key). El proxy y el login están en `gateway/src/main.py`. No hay paquete `domain/`. | `GET/POST/PUT/PATCH/DELETE /api/v1/{service_key}/...` según `SERVICE_ROUTES` en `gateway/src/config.py`. | `gateway/src/main.py` |
| Comms | Los dos puertos de `comms/src/application/ports/communication.py`. No hay paquete `domain/` ni carpeta `application/services/`. | `POST /api/v1/comms/inbound` y `POST /api/v1/comms/outbound` (`comms/src/main.py`). | `comms/src/main.py` |
| Telegram | `TelegramConversationService` (`telegram/src/application/services/conversation_service.py`). | No abre HTTP de entrada. El ciclo de `telegram/src/main.py` llama a `receive` del canal. | `telegram/src/main.py` |
| WhatsApp | Proceso Node. Módulos: `index.js`, `app.js`, `baileys_client.js`, `comms_client.js`, `message_utils.js`. No usa `application/ports/`. | Escucha el puerto 8004 dentro de la red del compose y llama a Comms. | `whatsapp/src/index.js` |
| Servidor MCP | `FastMCP`, `MindOSClient` y las herramientas de `mcp_server/mindos_mcp/tools.py`. No hay carpeta de puertos: el cliente HTTP es la frontera con el Gateway. | Herramientas `mindos_search`, `mindos_ingest`, `mindos_context`, `mindos_ask_cognitive`, `mindos_explain`. HTTP en `/api/v1/mcp/mcp` (`mcp_server/mindos_mcp/server.py`). | `mcp_server/mindos_mcp/main.py` |
| Consola | Aplicación Next.js. No tiene puertos Python. Llama al Gateway desde el navegador. | Páginas de `dashboard/src/app/`, incluida la pública `/produccion`. | `dashboard/package.json` (`next dev`) |

[[PENDIENTE: ¿qué cambiarías de esta decisión?]]

### 2. Puertos y adaptadores

El puerto está en `application/ports/`, salvo `CapabilityRegistryPort`, que está en `agents/src/application/registry/capability_registry_port.py`. Varias implementaciones de PostgreSQL no viven en `infrastructure/adapters/`: están en `infrastructure/database/` o `infrastructure/vector/` e igual implementan el puerto. La tabla las separa para no decir que están donde no están.

#### Memory

| Puerto | Lo que el núcleo pide | Adaptadores en `infrastructure/adapters/` | Otra implementación del mismo puerto |
|---|---|---|---|
| `DatabasePort` | Nodos, versiones, relaciones y `event_log` | `InMemoryDatabase` | `PgDatabaseRepository` en `memory/src/infrastructure/database/repositories.py` |
| `VectorStorePort` | Búsqueda por vector | `InMemoryVectorStore` | `PgVectorStoreRepository` en `memory/src/infrastructure/vector/pgvector.py` |
| `ThinkingGraphPort` | Episodios y pasos de razonamiento | `InMemoryThinkingGraph` | `PgThinkingGraphRepository` en `memory/src/infrastructure/database/thinking_graph_repository.py` |
| `EmbeddingPort` | Vector del texto. Dimensión por defecto 768 | `OllamaEmbedding`, `LexicalEmbedding`, `MockEmbedding` | — |
| `LlmPort` | Modelo para contradicciones y clasificación | `OllamaLlm`, `MockLlm` | — |
| `OcrPort` | Texto de una imagen | `TesseractOcr`, `MockOcr` | — |
| `SttPort` | Transcripción de audio | `FasterWhisperStt`, `MockStt` | — |
| `StoragePort` | Archivo original | `LocalFsStorage`, `MinioStorage`, `InMemoryStorage` | — |

`memory/src/main.py` elige con la configuración. El compose pone `DATABASE_TYPE=postgres`, `EMBEDDING_PROVIDER` por defecto `ollama` y `STORAGE_TYPE=local_fs`. `scripts/dev_stack.py` pone `in_memory`, embeddings `lexical`, LLM `mock`, OCR `mock` y STT `mock`.

#### Agents

| Puerto | Lo que el núcleo pide | Adaptadores en `infrastructure/adapters/` |
|---|---|---|
| `LlmPort` | Planner y Reviewer | `AnthropicLlm`, `OllamaLlm`, `MockLlm` |
| `PersonalAgentPort` | Asistente con herramientas y stream | `ClaudePersonalAgent`, `DemoPersonalAgent` |
| `ConversationStorePort` | Conversaciones | `PgConversationStore`, `InMemoryConversationStore` |
| `RoutineStorePort` | Rutinas programadas | `PgRoutineStore`, `InMemoryRoutineStore` |
| `UsageRecorderPort` | Uso y costo del asistente | `PgUsageRecorder`, `InMemoryUsageRecorder` |
| `MemoryGatewayPort` | Contexto y captura en Memory | `HttpMemoryGateway` |
| `ReasoningRecorderPort` | Traza del episodio | `HttpReasoningRecorder`, `NoOpReasoningRecorder` |
| `ApprovalPort` | Aprobación pendiente de una persona | `InMemoryApprovalStore` |
| `CapabilityRegistryPort` | Registro de capacidades del grafo. El puerto no está en `ports/` | `InMemoryCapabilityRegistry` |

`resolve_llm_provider` en `agents/src/main.py`: con `LLM_PROVIDER=auto`, hay Claude si existe credencial; si no, Ollama cuando `MINDOS_ENV` es `production` y mock en desarrollo. El asistente personal solo es `ClaudePersonalAgent` en el caso Anthropic; Ollama no implementa `PersonalAgentPort`. `AGENTS_STORE` vale `in_memory` por defecto (`agents/src/config.py`) y `postgres` en el compose. Las tablas son `DbConversation`, `DbRoutine`, `DbRoutineRun` y `DbUsageTurn`.

#### Gateway, Comms y Telegram

| Servicio | Puerto | Adaptadores |
|---|---|---|
| Gateway | `RateLimiterPort` | `RedisRateLimiter` (compose, `RATE_LIMITER_TYPE: redis`) e `InMemoryRateLimiter` (desarrollo y pruebas) |
| Comms | `CommunicationInboundPort` | `EventBusInboundHandler`: publica en el stream `mindos.comms` |
| Comms | `CommunicationOutboundPort` | `WhatsAppOutboundAdapter`: `POST /send` al adaptador de WhatsApp |
| Telegram | `ChatChannelPort` | `TelegramBotApi`: `getUpdates` con long polling |
| Telegram | `AssistantPort` | `GatewayAssistant`: llama al Gateway con la API key de servicio |

[[PENDIENTE: ¿qué cambiarías de esta decisión?]]

### 3. Diagrama de componentes

El interior completo de Memory está en [/diagrams?d=1.6](/diagrams?d=1.6) y [/diagrams?d=3.3](/diagrams?d=3.3). Este diagrama solo muestra el patrón que se repite: la ruta depende del puerto, el adaptador implementa el puerto, y `main.py` une los dos.

```mermaid
flowchart LR
  subgraph memory ["Memory"]
    rutasM["Rutas ingest, thinking, cognitive, stats"]
    serviciosM["Servicios de aplicación"]
    puertosM["Puertos<br/>Database, Vector, Thinking, Embedding, Llm, Ocr, Stt, Storage"]
    adaptM["Adaptadores en memoria, léxicos y mock"]
    pgM["PgDatabaseRepository, PgVectorStoreRepository, PgThinkingGraphRepository"]
    rutasM --> serviciosM
    serviciosM --> puertosM
    adaptM --> puertosM
    pgM --> puertosM
  end
  subgraph agents ["Agents"]
    rutasA["assistant, approvals, routines"]
    dominioA["Planner, Executor, Reviewer"]
    puertosA["Puertos Llm, PersonalAgent, almacenes, Memory, traza, aprobación"]
    adaptA["Claude, Ollama, HTTP, Postgres o memoria"]
    rutasA --> dominioA
    dominioA --> puertosA
    rutasA --> puertosA
    adaptA --> puertosA
  end
  subgraph borde ["Borde sin carpeta de puertos"]
    gateway["Gateway<br/>RateLimiterPort"]
    comms["Comms<br/>Inbound y Outbound"]
    telegram["Telegram<br/>ChatChannel y Assistant"]
    whatsapp["WhatsApp Node"]
    mcp["Servidor MCP<br/>MindOSClient"]
  end
  gateway --> rutasM
  gateway --> rutasA
  gateway --> comms
  mcp --> gateway
  telegram --> gateway
  whatsapp --> comms
  comms --> memory
```

[[PENDIENTE: ¿qué cambiarías de esta decisión?]]

### 4. Huecos que el equipo tiene que nombrar en la entrega

- Memory concentra muchas rutas en `memory/src/main.py`. Thinking, cognitive y stats ya salieron a routers. [[PENDIENTE: ¿dejar el resto en `main.py` o partirlo, y por qué?]]
- `ApprovalPort` y `CapabilityRegistryPort` solo tienen adaptador en memoria. Al recrear el proceso se pierden ([/diagrams?d=6.7](/diagrams?d=6.7)). [[PENDIENTE: ¿hace falta un adaptador durable antes de la entrega del curso, o se documenta como límite conocido?]]
- WhatsApp y el servidor MCP no siguen la carpeta hexagonal. [[PENDIENTE: ¿el equipo los llama adaptadores de canal igual, o reserva «puerto y adaptador» para los servicios Python que sí tienen la carpeta?]]

[[PENDIENTE: ¿qué cambiarías de esta decisión?]]

## Referencias

- Bruegge, B. y Dutoit, A. H. *Object-Oriented Software Engineering: Using UML, Patterns, and Java*. Capítulo 6: subsistemas, servicios e interfaces de subsistema, acoplamiento y cohesión. [[PENDIENTE: edición, año y páginas del PDF del curso]]
- Brown, S. *The C4 model*. Nivel 3, diagrama de componentes. <https://c4model.com/>. El único componente C4 del repositorio es Memory: [/diagrams?d=3.3](/diagrams?d=3.3).
- UML de componentes: [/diagrams?d=1.6](/diagrams?d=1.6), fuentes `docs/uml/src/estructura/componentes.puml` y `docs/uml/src/estructura/c4-componentes-memory.puml`.
- Archivos del repositorio: `plan/README.md`, `memory/src/main.py`, `memory/src/config.py`, `memory/src/application/ports/`, `memory/src/application/services/`, `memory/src/infrastructure/adapters/`, `memory/src/infrastructure/database/repositories.py`, `memory/src/infrastructure/database/thinking_graph_repository.py`, `memory/src/infrastructure/vector/pgvector.py`, `memory/src/api/thinking_router.py`, `memory/src/api/cognitive_router.py`, `memory/src/api/stats_router.py`, `agents/src/main.py`, `agents/src/config.py`, `agents/src/application/ports/`, `agents/src/application/registry/capability_registry_port.py`, `agents/src/domain/`, `agents/src/api/`, `agents/src/infrastructure/adapters/`, `gateway/src/main.py`, `gateway/src/config.py`, `gateway/src/application/ports/rate_limiter.py`, `gateway/src/application/services/security.py`, `comms/src/main.py`, `comms/src/application/ports/communication.py`, `comms/src/infrastructure/adapters/`, `telegram/src/main.py`, `telegram/src/application/ports/`, `telegram/src/infrastructure/adapters/`, `whatsapp/src/`, `mcp_server/mindos_mcp/server.py`, `mcp_server/mindos_mcp/tools.py`, `scripts/dev_stack.py`, `infra/docker-compose.yml`, `dashboard/src/content/diagrams/uml.ts`, `dashboard/src/content/diagrams/arquitectura.ts`.

## Uso de IA

| Pregunta | Respuesta |
|---|---|
| ¿Qué herramienta se usó? | [[PENDIENTE: herramienta y modelo]] |
| ¿Para qué? | Generar la estructura y un primer borrador a partir del código y la documentación del repositorio. |
| ¿Qué cambió el equipo? | [[PENDIENTE: qué partes reescribiste, qué estaba mal o faltaba, qué decidiste distinto]] |
| ¿Quién lo revisó? | [[PENDIENTE: responsable]] lo reescribió; [[PENDIENTE: otra persona]] lo revisó. |
| ¿Qué partes son 100 % del equipo? | [[PENDIENTE]] |
