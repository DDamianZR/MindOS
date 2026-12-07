# Especificación de requerimientos — CU-01 Capturar conocimiento

> **Borrador generado con IA — pendiente de revisión y reescritura por el equipo.**
> Este archivo es un punto de partida. Antes de entregarlo, la persona responsable lo revisa contra
> el sistema, lo reescribe con sus palabras, completa los `[[PENDIENTE: …]]` y borra este aviso.

| Campo | Valor |
|---|---|
| Proyecto | MindOS |
| Disciplina | Requerimientos |
| Responsable | Aldo (con Jennifer para la GUI) |
| Revisó | [[PENDIENTE]] |

## Carátula de versiones

| Versión | Fecha | Autor | Descripción del cambio |
|---|---|---|---|
| 0.1 | [[PENDIENTE: fecha]] | Borrador con IA | Estructura inicial y primer contenido a partir del repositorio. |
| 1.0 | [[PENDIENTE]] | [[PENDIENTE]] | [[PENDIENTE: qué reescribiste, corregiste o agregaste]] |

## Contenido

El caso de uso de captura ya está dibujado en el catálogo: [diagrama de casos de uso](/diagrams?d=1.1). La secuencia de un mensaje de WhatsApp hasta la ingesta está en [diagrama de secuencia](/diagrams?d=1.3). El interior de `POST /api/v1/memory/ingest` está en [arquitectura de bajo nivel](/diagrams?d=3.6). No se redibujan aquí.

Actor del diagrama: «Dueño de MindOS». [[PENDIENTE: ¿el curso exige un nombre de persona o basta el rol del diagrama?]]

### 1. Texto de especificación

| Campo | Valor |
|---|---|
| Id | CU-01 |
| Nombre | Capturar conocimiento |
| Actor primario | Dueño de MindOS |
| Actores secundarios | Consola web (Next.js), CLI `mindos capture`, puente de WhatsApp (Baileys), canal de Telegram, cliente MCP, Gateway, Comms, Memory, Ollama (embeddings y, en el pipeline, el LLM de auto-enlace) |
| Descripción | El dueño deja un texto o un archivo en la memoria. El sistema lo guarda como un objeto cognitivo versionado, con procedencia, sin borrado físico. |
| Precondiciones | El Gateway está en marcha. El actor tiene JWT de sesión o una API key válida (`gateway/src/main.py`, `require_auth`). Para la consola, además, hay sesión iniciada en `/login`. |
| Disparador | El dueño envía una nota, un archivo, un mensaje de WhatsApp, un comando de la CLI, un pedido de «guardar» por Telegram, o un cliente MCP llama `mindos_ingest`. |
| Postcondiciones (éxito) | Existe una versión nueva de un nodo (`knowledge_node_versions`), con `author`, y, si el camino la trae, una fila en `sources`. La búsqueda por defecto no muestra versiones con `tombstoned_at`. Nada se borra: una captura repetida crea versión, enlace `DUPLICATE_OF` o nodo nuevo, según `on_duplicate`. |
| Postcondiciones (fallo) | No queda un nodo nuevo si la petición se rechaza antes de persistir, o si Comms no puede publicar el evento (503). Si el pipeline ya recibió el evento y falla la ingesta, el consumidor registra el error y no tumba el proceso (`ingestion_pipeline.py`, `_ingest`). |

#### Flujo básico

El camino común de consola, WhatsApp y CLI no escribe directo en Memory. Publica un mensaje y el pipeline lo ingiere.

1. El actor entrega texto (y, si el canal lo permite, un archivo) por una de las vías de la sección 1.1.
2. El cliente llama `POST /api/v1/comms/inbound` a través del Gateway, con el cuerpo `InboundMessageRequest` (`comms/src/main.py`).
3. Comms asigna `message_id` (el del canal, o un UUIDv7 si falta) y publica `MessageReceivedEvent` en Redis. Si Redis no responde, responde **503** con el detalle «No se pudo capturar el mensaje (event bus no disponible). Intenta de nuevo.»
4. Si el bus acepta el mensaje, Comms responde **201** con `status="received"`, `message_id` y `provider`.
5. `IngestionPipelineService.handle_event` (`memory/src/application/services/ingestion_pipeline.py`) lee el evento.
6. Si hay `metadata.media_base64`, guarda el binario y extrae texto: OCR para imagen o PDF (`mimetype == "application/pdf"`), transcripción para audio. El texto final es la nota más el texto extraído.
7. Si el texto queda vacío, el mensaje se descarta y no hay nodo. La consola avisa, para un archivo que no es imagen, audio ni PDF: «Este tipo de archivo no se transcribe solo. Añade una nota en el texto. Si llega vacío, se descarta.» (`dashboard/src/app/(dashboard)/capture/page.tsx`).
8. El pipeline llama `POST /api/v1/memory/ingest` con `object_type="note"`, título = los primeros 80 caracteres del texto (o `Captura de {provider}`), `author` = `sender_id`, y `source` con el `kind` de la tabla de vías.
9. Memory calcula el embedding una vez (`embedding_provider.embed_query`).
10. Si no viene `node_id` y `on_duplicate` no es `force_new`, busca el vecino más cercano. Si su score es mayor o igual que `DEDUP_SIMILARITY_THRESHOLD` (0.92 en `memory/src/config.py`) y el nodo sigue activo, lo marca como casi-duplicado.
11. Asigna `node_id`: el pedido, el del duplicado si `on_duplicate="new_version"`, o un UUIDv7 nuevo. El pipeline y el MCP no envían `on_duplicate`, así que rige el default `"link"`.
12. Inserta el nodo si no existe y una versión nueva: `version` = última + 1, o 1. El padre de la versión es el `version_id` anterior, no el `node_id`.
13. Reutiliza `sources` si ya hay la misma pareja `(kind, uri)`; si no, crea la fuente.
14. Guarda el embedding con payload `title` y `type`.
15. Escribe en `knowledge_event_log` el evento `com.mindos.memory.knowledge.created` (versión 1) o `com.mindos.memory.knowledge.updated` (versión posterior) y, si `DATABASE_TYPE == "postgres"`, hace commit.
16. Publica el evento en el bus. Si `on_duplicate="link"` y hubo casi-duplicado, crea la relación `DUPLICATE_OF` con `metadata.similarity`.
17. Si `object_type` es `fact` o `hypothesis` (`CONTRADICTABLE_TYPES` en `contradiction_detector.py`), corre la detección con `CONTRADICTION_TOP_K` (5) y `CONTRADICTION_SIMILARITY_THRESHOLD` (0.65). El pipeline siempre manda `note`, así que **esta detección no corre en consola, WhatsApp ni CLI**. Sí puede correr en MCP y en `save_memory` si el tipo es `fact` o `hypothesis`.
18. Responde **201** con `IngestKnowledgeResponse`: `node_id`, `version`, `duplicate_of` y `duplicate_score` si los hubo.
19. El pipeline, solo él, busca hasta `AUTO_LINK_TOP_K + 1` vecinos (3 + 1). Si el score llega a `AUTO_LINK_SIMILARITY_THRESHOLD` (0.65) y el LLM confirma una etiqueta de `AUTO_LINK_RELATION_TYPES` (`RELATED_TO`, `PART_OF`, `MENTIONS`, `CAUSED_BY`, `DERIVED_FROM`, `LEADS_TO`), crea la relación. MCP y `save_memory` no pasan por este paso (nota del diagrama 1.1).
20. Si el LLM clasifica el texto como pregunta, el pipeline llama `POST /api/v1/agents/execute`. En CLI no manda `reply_to` (`provider == "cli"`). Un fallo aquí se registra y no deshace la captura.

[[PENDIENTE: ¿qué cambiarías de esta decisión? El pipeline guarda todo como `note` y deja la contradicción y el tipo fino para MCP y el asistente.]]

#### 1.1 Vías reales

| Vía | Entrada que ve el usuario | Llamada | `provider` / herramienta | `SourceKind` que queda | Qué no hace |
|---|---|---|---|---|---|
| Consola | Ruta `/capture`. Nota y archivo `image/*`, `audio/*` o `.pdf`. Botón «Guardar». | `sendInbound` → `POST /api/v1/comms/inbound` (`dashboard/src/lib/api-client.ts`) | `provider: "dashboard"`, `sender_id` = usuario de la sesión o `"dashboard-user"`, `recipient_id: "mindos"` | `api`. `_determine_source_kind` solo distingue `cli` y `whatsapp`; el resto cae en `SourceKind.API` | No llama a ingest en el clic. El id que muestra es el `message_id` recortado a 8 caracteres, no el `node_id`. |
| Consola sin red | Misma pantalla. Si `fetch` no completa, `enqueueCapture` guarda en IndexedDB y el aviso dice que se enviará al volver la red. Botón «Reintentar ahora». | El mismo `sendInbound`, al reconectar o al pulsar reintento | Igual que la consola | `api` | Un `ApiError` (el Gateway sí respondió) no entra a la cola. |
| Compartir (PWA) | `?shared=1` lee la caché `mindos-share-target-v1`. `?texto=` precarga la nota. | Igual que la consola, cuando el dueño pulsa Guardar | `dashboard` | `api` | El archivo compartido no cabe en el `<input type="file">`; la pantalla muestra «Adjunto compartido». |
| WhatsApp | Mensaje de texto, imagen, documento o audio (Baileys) | `POST /api/v1/comms/inbound` (`whatsapp/src/comms_client.js`, payload en `message_utils.js`) | `provider: "whatsapp"`, `sender_id` = JID sin dominio, `message_id` = id de Baileys | `whatsapp`; si hay medio: `image`, `audio`, o `pdf` cuando el documento es `application/pdf` | El puente no descarga bytes en `toInboundPayload`; el comentario del código deja la descarga para el pipeline. |
| CLI | `python -m comms.src.cli capture "texto"` | El mismo `POST /api/v1/comms/inbound`, con `X-Api-Key` si hay `MINDOS_API_KEY` | `provider: "cli"`, `sender_id` por defecto `"cli-local"`, `recipient_id` `"mindos"` | `cli` | Solo texto. Timeout del cliente: 10 s. Si HTTP falla, sale con código 1 y «Error al capturar». No hay canal de respuesta (`outbound` no registra `cli`). |
| Telegram | Texto al bot. El mensaje de bienvenida dice que se puede pedir «guarda que…». Comandos: `/start`, `/ayuda`, `/help`, `/nueva`. | No usa Comms. `TelegramConversationService` llama al asistente por el Gateway. Si el modelo usa la herramienta `save_memory`, esa herramienta hace ingest. | Herramienta `save_memory` (`agents/src/application/assistant/toolbox.py`) | `agent`, con `metadata.captured_via = "assistant"` | Solo texto (`ONLY_TEXT`: «Por ahora solo leo mensajes de texto.»). No hay `SourceKind` telegram. Quien no esté en `TELEGRAM_ALLOWED_USER_IDS` recibe el aviso de cuenta no autorizada, con su id numérico. |
| MCP | Un asistente externo llama `mindos_ingest(title, content, object_type="note", source=None)` | `MindOSClient.ingest` → `POST /api/v1/memory/ingest` con `X-Api-Key`, `author` por defecto `"mcp-client"` | Herramienta `mindos_ingest` | `agent`; `raw_ref` = el argumento `source` si vino | Sin auto-enlace y sin clasificar si es pregunta (nota de `casos-de-uso-captura.puml`). `object_type` documentado en la herramienta: `note`, `idea`, `fact`, `hypothesis`, `decision`, `document`, `concept`. |

`SourceKind` completo (`schemas/mindos_schemas/domain/source.py`): `whatsapp`, `pdf`, `image`, `audio`, `web`, `cli`, `api`, `agent`. `web` existe en el catálogo; ninguna de estas cinco vías lo asigna en el código leído. [[PENDIENTE: ¿lo usan en una captura futura o lo dejan solo para investigación web?]]

#### Flujos alternos

- **A1. Casi-duplicado con `on_duplicate="link"` (default).** Se crea un nodo nuevo y una relación `DUPLICATE_OF`. La respuesta trae `duplicate_of` y `duplicate_score`. En `save_memory` el resumen añade «(enlazado a uno casi idéntico)».
- **A2. `on_duplicate="new_version"`.** No nace otro nodo: la versión siguiente cuelga del nodo parecido. No hay relación `DUPLICATE_OF`.
- **A3. `on_duplicate="force_new"` o `node_id` explícito.** No se consulta el vecino. Con `node_id`, la versión se suma a ese nodo.
- **A4. Misma fuente.** Si `source.uri` ya existe para ese `kind`, se reutiliza `sources.id`.
- **A5. Consola sin red.** La captura queda en cola. Al volver `online` o al pulsar «Reintentar ahora», `flushQueuedCaptures` reintenta. El aviso de éxito cuenta cuántas se sincronizaron.
- **A6. Telegram pide guardar.** El turno del asistente es el de CU-03. La persistencia ocurre solo si el modelo llama `save_memory`. Tipos que esa herramienta acepta (`SAVEABLE_TYPES`): `note`, `idea`, `decision`, `learning`, `fact`, `task`, `question`, `hypothesis`, `observation`, `experience`, `person`, `project`, `event`, `resource`, `concept`. Título 1–255 caracteres. `importance` de 0 a 1, default 0.5. Autor: `MINDOS_OWNER_NAME`, o `"usuario"` si viene vacío (`toolbox.py`, `author or "usuario"`).
- **A7. La captura es una pregunta (solo pipeline).** Además del nodo `note`, se dispara el agente de ejecución. No sustituye al asistente de CU-03.

#### Flujos de excepción

Todos los que entran por el Gateway pasan antes por el middleware: correlation id y cupo por IP. Cupo por defecto: 120 peticiones en 60 segundos (`gateway/src/config.py`). Si Redis del limitador falla, la petición sigue (el comentario del código lo llama fail-open).

| Código | Cuándo | Detalle que devuelve el código |
|---|---|---|
| 401 | Sin `X-Api-Key` válida ni `Authorization: Bearer` con JWT | «Credenciales inválidas o ausentes.» |
| 401 | `POST /api/v1/auth/login` con usuario o contraseña que no coinciden | «Usuario o contraseña incorrectos.» La consola no captura sin esa sesión. |
| 413 | `Content-Length` o cuerpo leído mayor que `MAX_BODY_BYTES` (10 MiB) | «Cuerpo de la petición demasiado grande.» |
| 429 | La IP superó el cupo | «Demasiadas peticiones. Intenta de nuevo más tarde.» |
| 404 | `service_key` del proxy no está en `SERVICE_ROUTES` | «Servicio desconocido: '{service_key}'.» |
| 502 | El downstream no contesta | «No se pudo contactar al servicio '{service_key}'.» |
| 503 | Comms no publica en Redis | «No se pudo capturar el mensaje (event bus no disponible). Intenta de nuevo.» |
| 422 | El cuerpo no cumple el DTO (falta `title`, `content` o `author` en ingest; `provider`, `sender_id` o `text` en inbound; tipo fuera de `ObjectType`) | Validación de FastAPI/Pydantic. No hay un `HTTPException(422)` escrito a mano en estos módulos. |

Telegram, sin HTTP hacia el usuario del chat: mensaje vacío → «Por ahora solo leo mensajes de texto.» Comando distinto de los cuatro conocidos → «No conozco ese comando. Usa /nueva o /ayuda, o escríbeme sin barra.» Asistente ocupado en ese chat → «Sigo respondiendo tu mensaje anterior…» Gateway caído → «No pude comunicarme con MindOS…»

La ingesta directa no responde 404 si el texto es nuevo. Archivar un nodo que no existe sí es 404 («Nodo {id} no encontrado en memoria.»), pero archivar no es este caso de uso.

#### Reglas de negocio relacionadas

Los números no existen todavía en `reglas-de-negocio.md`. Quedan provisionales.

| Id provisional | Regla que sí está en el código | Dónde |
|---|---|---|
| RN-01 [[PENDIENTE: confirmar número con reglas-de-negocio.md]] | No hay borrado físico del conocimiento. Archivar solo pone `tombstoned_at`. | `plan/README.md` regla 6; `memory/src/main.py`, `_set_node_tombstone` |
| RN-02 [[PENDIENTE: confirmar número con reglas-de-negocio.md]] | Cada cambio es una versión. La primera emite `knowledge.created`; la siguiente, `knowledge.updated`. | `memory/src/main.py`, ingest |
| RN-03 [[PENDIENTE: confirmar número con reglas-de-negocio.md]] | Casi-duplicado a partir de similitud 0.92, solo si el candidato no está archivado y no viene `node_id`. Default: enlazar con `DUPLICATE_OF`. | `memory/src/config.py`; ingest |
| RN-04 [[PENDIENTE: confirmar número con reglas-de-negocio.md]] | La procedencia se reutiliza por `(kind, uri)`. | ingest, `find_source_by_kind_uri` |
| RN-05 [[PENDIENTE: confirmar número con reglas-de-negocio.md]] | Contradicción al ingerir solo si el tipo es `fact` o `hypothesis`, con umbral 0.65 y 5 vecinos. | `contradiction_detector.py`; `config.py` |
| RN-06 [[PENDIENTE: confirmar número con reglas-de-negocio.md]] | El único ingreso externo autenticado es el Gateway. | `gateway/src/main.py`, proxy |

[[PENDIENTE: ¿qué cambiarías de esta decisión? El umbral 0.92 y el default `link` están en configuración, no en una regla escrita por el equipo.]]

### 2. Historias de usuario

| Id | Historia | Criterios de aceptación |
|---|---|---|
| HU-01.1 | Como dueño, quiero escribir una nota en `/capture` y guardarla, para no perder una idea que acabo de tener. | Dado un texto no vacío y sesión válida, cuando pulso «Guardar», entonces veo «Capturado (id …). Se procesará en segundo plano.» y Comms respondió 201. El botón está deshabilitado si no hay texto ni archivo. |
| HU-01.2 | Como dueño, quiero adjuntar foto, PDF o audio, para capturar algo que no está escrito. | El input acepta `image/*`, `audio/*` y `.pdf`. Un archivo de otro tipo exige nota; si el texto extraído y la nota quedan vacíos, no nace nodo. |
| HU-01.3 | Como dueño, quiero que la nota espere si no hay red, para enviarla al reconectar. | Si `fetch` no completa, el aviso dice que se guardó y se enviará sola. Un error HTTP del Gateway se muestra y no entra a la cola. |
| HU-01.4 | Como dueño, quiero capturar con `mindos capture` y que el evento sea el mismo que el de la consola. | El CLI y la consola llaman `POST /api/v1/comms/inbound`. El CLI imprime `Capturado (message_id=…)`. |
| HU-01.5 | Como dueño, quiero mandar un mensaje de WhatsApp y que quede en la memoria con el canal de origen. | El payload lleva `provider: "whatsapp"`. La fuente queda `whatsapp`, o `image` / `audio` / `pdf` según el medio. |
| HU-01.6 | Como dueño, quiero decirle al bot de Telegram que guarde un dato, para capturar desde el chat. | Solo entra texto de un `user_id` de `TELEGRAM_ALLOWED_USER_IDS`. El nodo nace si `save_memory` corre, con origen `agent`. |
| HU-01.7 | Como cliente MCP, quiero `mindos_ingest` para dejar conocimiento sin pasar por el bus de mensajes. | La llamada pega a `/api/v1/memory/ingest` con `author` `"mcp-client"` y `source.kind` `"agent"`. No hay auto-enlace del pipeline. |

[[PENDIENTE: prioridad de las siete historias para la entrega del curso, y si Telegram cuenta como captura o solo como charla con el asistente.]]

[[PENDIENTE: ¿qué cambiarías de esta decisión? Partir CU-01 por canal, en vez de un solo caso con extensiones, como hace el diagrama 1.1.]]

### 3. Pruebas de aceptación

| Id | Dado | Cuando | Entonces |
|---|---|---|---|
| PA-01.1 | Sesión válida y el texto «Idea de prueba» | El dueño pulsa «Guardar» en `/capture` | HTTP 201 de `/api/v1/comms/inbound`, `provider` `"dashboard"`, y el aviso «Capturado (id …). Se procesará en segundo plano.» |
| PA-01.2 | El mismo formulario sin texto y sin archivo | Se intenta enviar | El botón «Guardar» permanece deshabilitado |
| PA-01.3 | Sin red, el `fetch` no completa | El dueño guarda una nota | Aviso de captura en cola; al volver la red, «Se sincronizaron N captura(s) pendiente(s).» si N > 0 |
| PA-01.4 | El Gateway responde 401 | El dueño guarda | Mensaje de error en pantalla; la nota no entra a IndexedDB |
| PA-01.5 | API key válida | Se ejecuta `python -m comms.src.cli capture "cachear reportes"` | Salida `Capturado (message_id=…)` y el mismo contrato que PA-01.1 con `provider` `"cli"` |
| PA-01.6 | Redis de Comms caído | Llega un inbound | HTTP 503 y el detalle de event bus no disponible |
| PA-01.7 | Cuerpo mayor a 10 MiB en el Gateway | Cualquier POST autenticado | HTTP 413, «Cuerpo de la petición demasiado grande.» |
| PA-01.8 | Más de 120 peticiones en 60 s desde la misma IP | La siguiente petición | HTTP 429, «Demasiadas peticiones. Intenta de nuevo más tarde.» |
| PA-01.9 | Un PDF con texto extraíble entra por el pipeline | El pipeline resuelve el medio | El nodo es `note`, la fuente es `pdf` y el contenido junta caption y texto OCR |
| PA-01.10 | `mindos_ingest` con `object_type="fact"` y un vecino a similitud ≥ 0.92 activo | El cliente MCP ingiere | HTTP 201, `duplicate_of` informado, relación `DUPLICATE_OF` si no se forzó otro modo |
| PA-01.11 | Usuario de Telegram fuera de la lista | Escribe cualquier texto | El bot responde con el id y pide agregarlo a `TELEGRAM_ALLOWED_USER_IDS` |
| PA-01.12 | Nota ingerida por el pipeline | Se revisa el tipo y las relaciones | El objeto es `note`. La contradicción de ingest no corre. El auto-enlace solo aparece si el LLM confirma una etiqueta de la lista y el score ≥ 0.65 |

[[PENDIENTE: ¿qué cambiarías de esta decisión? Estas pruebas miran HTTP y textos de la interfaz. Falta decir cuáles se ejecutan a mano en la demo y cuáles ya están en pytest.]]

### 4. Diseño de la GUI

Pantalla: «Capturar», continuación «una idea, un archivo, una nota de voz». Ruta `/capture`, menú Memoria (`dashboard/src/components/TopNav.tsx`). Ancho máximo 40 rem.

| Elemento | Comportamiento en el código |
|---|---|
| Etiqueta «Nota» | `textarea`, 8 filas, mínimo 200 px, placeholder «Una idea, una cita, algo que no quieres olvidar» |
| Etiqueta «Archivo» | `input type="file"`, accept `image/*,audio/*,.pdf` |
| «Guardar» / «Guardando…» | `submit`; deshabilitado si está enviando o si no hay texto ni archivo |
| Banda de pendientes | Solo si la cola tiene elementos. Texto «N captura(s) esperando conexión para sincronizar.» y botón «Reintentar ahora» |
| Éxito | `role="status"`. Texto de capturado, o el de sin conexión, o el de sincronizadas |
| Error | `ErrorNotice` con el `detail` del `ApiError` más «Revisa la conexión y vuelve a intentarlo.» |

[[PENDIENTE: wireframe o captura de Jennifer]]

[[PENDIENTE: ¿qué cambiarías de esta decisión? La pantalla no muestra `node_id`, tipo ni procedencia; solo el id del mensaje.]]

### 5. Diseño de los datos

La consola y los canales de mensaje usan `InboundMessageRequest` (`comms/src/main.py`): `provider`, `sender_id`, `recipient_id` (default `"mindos"`), `text`, `message_id` opcional, `media_url` opcional, `metadata`. La respuesta es `status`, `message_id`, `provider`.

El pipeline y MCP persisten con `IngestKnowledgeRequest` / `IngestKnowledgeResponse` (`schemas/mindos_schemas/api/v1/memory_dto.py`).

| Dato | Obligatorio | Restricción que está en el DTO o en el código |
|---|---|---|
| `object_type` | Sí en ingest | Catálogo `ObjectType`. El pipeline fija `note`. |
| `title` | Sí | En pipeline, corte a 80 caracteres. En `save_memory`, 1–255, que coincide con `String(255)` de la columna. |
| `content` | Sí | Texto. En pipeline es nota + extracción. |
| `author` | Sí | Columna `String(100)`. Pipeline: `sender_id`. MCP: `"mcp-client"`. Asistente: nombre del dueño o `"usuario"`. |
| `confidence`, `importance` | No | 0 a 1, default 0.5 |
| `status` | No | `ObjectStatus`, default `active`: `draft`, `active`, `hypothesis`, `fact`, `superseded`, `archived` |
| `evidence` | No | Lista de `EvidenceItem`: `node_id`, `url`, `quote`, `weight` ≥ 0 default 1 |
| `source` | No | `SourceInput`: `kind`, `uri`, `raw_ref`, `metadata` |
| `on_duplicate` | No | `link` (default), `new_version`, `force_new` |
| `node_id` | No | Si viene, es actualización de ese nodo |

Tablas: `knowledge_nodes`, `knowledge_node_versions`, `sources`, `relations` (si hay `DUPLICATE_OF` o auto-enlace), `knowledge_event_log`. El diccionario de columnas está en el borrador del diccionario de datos. Diagrama: [diccionario de datos](/diagrams?d=2.6).

[[PENDIENTE: ¿qué cambiarías de esta decisión? `author` cabe en 100 caracteres y un JID o un nombre largo puede no caber; el código no lo recorta.]]

## Referencias

- Cockburn, Alistair. *Writing Effective Use Cases*. El texto de la sección 1 sigue ese esquema (actor, precondiciones, disparador, flujo básico, extensiones, postcondiciones).
- Wiegers, Karl y Beatty, Joy. *Software Requirements*. Historias, criterios de aceptación y pruebas de aceptación.
- [[PENDIENTE: página o edición del PDF del curso que pide esta especificación]]
- Archivos del repositorio: `docs/uml/src/comportamiento/casos-de-uso-captura.puml`; `dashboard/src/content/diagrams/uml.ts` (id 1.1 y 1.3); `dashboard/src/content/diagrams/arquitectura.ts` (id 3.6); `comms/src/main.py`; `comms/src/cli.py`; `whatsapp/src/message_utils.js`; `telegram/src/application/services/conversation_service.py`; `mcp_server/mindos_mcp/server.py`; `mcp_server/mindos_mcp/mindos_client.py`; `memory/src/main.py`; `memory/src/application/services/ingestion_pipeline.py`; `memory/src/config.py`; `memory/src/application/services/contradiction_detector.py`; `gateway/src/main.py`; `gateway/src/config.py`; `agents/src/application/assistant/toolbox.py`; `schemas/mindos_schemas/api/v1/memory_dto.py`; `schemas/mindos_schemas/domain/source.py`; `schemas/mindos_schemas/domain/object_type.py`; `dashboard/src/app/(dashboard)/capture/page.tsx`; `dashboard/src/lib/api-client.ts`.

## Uso de IA

| Pregunta | Respuesta |
|---|---|
| ¿Qué herramienta se usó? | [[PENDIENTE: herramienta y modelo]] |
| ¿Para qué? | Generar la estructura y un primer borrador a partir del código y la documentación del repositorio. |
| ¿Qué cambió el equipo? | [[PENDIENTE: qué partes reescribiste, qué estaba mal o faltaba, qué decidiste distinto]] |
| ¿Quién lo revisó? | [[PENDIENTE: responsable]] lo reescribió; [[PENDIENTE: otra persona]] lo revisó. |
| ¿Qué partes son 100 % del equipo? | [[PENDIENTE]] |
