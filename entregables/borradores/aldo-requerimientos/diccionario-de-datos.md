# Diccionario de datos — versión 1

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

Versión 1 del diccionario, en el formato de Wiegers y Beatty (capítulo 13, figura 13-4): elemento, descripción, composición o tipo, longitud y valores permitidos. El dibujo de las mismas columnas está en [diagrama de diccionario de datos](/diagrams?d=2.6). No se redibuja.

Alcance de esta versión: las tablas que crean las migraciones de Memory (`memory/alembic/versions/0001` a `0004`) y de Agents (`agents/alembic/versions/0001_agent_tables.py` y `0002_usage_routine.py`), más los elementos de DTO que no tienen columna (`schemas/mindos_schemas/api/v1/`). Las aprobaciones no están en ninguna migración.

Cómo se lee la columna «Longitud»:

| Composición en el esquema | Longitud que se anota |
|---|---|
| `postgresql.UUID` | 16 bytes; 36 caracteres en la forma `8-4-4-4-12` |
| `String(n)` / `varchar(n)` | n caracteres |
| `String()` sin longitud, o `Text` | Sin tope en el esquema |
| `Integer` | Entero de 4 bytes (`int4`) |
| `Float` | Flotante de 8 bytes (`float8`); el esquema no fija decimales |
| `Boolean` | Booleano |
| `DateTime(timezone=True)` | `timestamptz` |
| `JSONB` | Variable |
| `Vector(EMBEDDING_DIM)` | 768 componentes. El default de `EMBEDDING_DIM` está en `memory/src/config.py` |

No hay `CHECK` de catálogo en las migraciones. El diagrama 2.6 lo dice: `object_type`, `relation_type` y el canal de la fuente son varchar, y el catálogo lo valida la aplicación. Los valores de abajo salen de los enums y de los `Literal` de los DTO, no de una restricción de Postgres.

[[PENDIENTE: ¿qué cambiarías de esta decisión? Dejar los catálogos en Python (`String`, no `ENUM` de Postgres) para no migrar al añadir un tipo. El comentario de `ObjectType` da esa razón.]]

### 1. Nombre de la columna del tipo de objeto

La migración `0001_initial_schema.py` crea `knowledge_nodes.entity_type`, y la migración `0002_cognitive_fields.py` la renombra a `object_type` conservando los datos. Por eso el modelo `DbCognitiveObject` (`memory/src/infrastructure/database/models.py`) y el diagrama 2.6 usan `object_type`, que es el nombre vigente.

### 2. Memory — `knowledge_nodes`

Objeto cognitivo. Una fila por nodo; el texto vive en las versiones. Clave: `id`.

| Elemento | Descripción | Composición o tipo | Longitud | Valores permitidos |
|---|---|---|---|---|
| `knowledge_nodes.id` | Identificador del nodo. El código nuevo usa UUIDv7 (`plan/README.md`, regla 7). | UUID | 16 bytes / 36 caracteres | Único. Lo asigna la aplicación |
| `knowledge_nodes.object_type` | Tipo de objeto cognitivo (renombrada desde `entity_type` en la migración 0002). | varchar | 50 | Catálogo `ObjectType` (sección 8) |
| `knowledge_nodes.created_at` | Alta del nodo, no de cada versión. | timestamptz | — | Default `now()` en el servidor. No nulo |

### 3. Memory — `knowledge_node_versions`

Una fila por versión. No se actualiza el texto viejo: la siguiente captura inserta otra fila. Único `(node_id, version)` con nombre `uidx_node_version`.

| Elemento | Descripción | Composición o tipo | Longitud | Valores permitidos |
|---|---|---|---|---|
| `knowledge_node_versions.id` | Identificador de esta versión (`version_id` en el código de ingest). | UUID | 36 caracteres | Único |
| `knowledge_node_versions.node_id` | Nodo al que pertenece. FK a `knowledge_nodes.id`, `ON DELETE CASCADE`. | UUID | 36 caracteres | Debe existir el nodo |
| `knowledge_node_versions.version` | Número de versión dentro del nodo. | entero | 4 bytes | Entero ≥ 1 en el flujo de ingest (1 si no había versión). Único junto con `node_id` |
| `knowledge_node_versions.title` | Título de esta versión. | varchar | 255 | No nulo. `save_memory` limita el título a 255; el pipeline corta el texto a 80 antes de usarlo como título |
| `knowledge_node_versions.content` | Cuerpo de esta versión. | varchar sin longitud | Sin tope | No nulo |
| `knowledge_node_versions.embedding` | Vector del contenido. Índice HNSW `ix_versions_embedding`, distancia coseno. | vector | 768 componentes | Nulo permitido. Modelo por defecto `nomic-embed-text` |
| `knowledge_node_versions.metadata` | Metadatos de la versión. En el ORM el atributo se llama `metadata_json` y la columna sigue siendo `metadata`. | jsonb | Variable | Default `{}`. En el pipeline incluye `provider` y `message_id` |
| `knowledge_node_versions.created_at` | Alta de esta versión. | timestamptz | — | Default `now()`. No nulo |
| `knowledge_node_versions.author` | Quién escribió esta versión. | varchar | 100 | No nulo. La API no recorta: un autor de más de 100 caracteres no cabe |
| `knowledge_node_versions.parent_version_id` | Versión anterior. FK a `knowledge_node_versions.id`. El código guarda el `version_id` previo, no el `node_id`. | UUID | 36 caracteres | Nulo en la versión 1 |
| `knowledge_node_versions.confidence` | Confianza de esta versión. Columna añadida en la migración 0002. | float8 | 8 bytes | No nulo. Default 0.5. Sin `CHECK`. El DTO de ingest exige 0 a 1 |
| `knowledge_node_versions.importance` | Importancia para el dueño. Migración 0002. | float8 | 8 bytes | No nulo. Default 0.5. El DTO exige 0 a 1 |
| `knowledge_node_versions.status` | Estado de ciclo de vida de la versión, distinto del tipo de objeto. | varchar | 20 | No nulo. Default `active`. Catálogo `ObjectStatus`, sección 8 |
| `knowledge_node_versions.evidence` | Citas que sostienen la versión. | jsonb | Variable | Default `[]`. Cada elemento es un `EvidenceItem`: `node_id` UUID o nulo, `url` texto o nulo, `quote` texto o nulo, `weight` número ≥ 0 default 1. El DTO no obliga a que uno de los tres esté presente |
| `knowledge_node_versions.salience` | Relevancia que el comentario del modelo atribuye a un recálculo posterior (Fase 5). | float8 | 8 bytes | No nulo. Default 0.5. Sin rango en el esquema |
| `knowledge_node_versions.tombstoned_at` | Marca de archivo. La fila permanece. | timestamptz | — | Nulo si la versión se considera visible. La búsqueda por defecto pide `include_archived=false` |
| `knowledge_node_versions.source_id` | Fuente de esta versión. FK a `sources.id`. Migración 0003. | UUID | 36 caracteres | Nulo si la captura no trajo `source` |

[[PENDIENTE: ¿qué cambiarías de esta decisión? Confianza, importancia y saliencia comparten el default 0.5 y no se distinguen en el esquema.]]

### 4. Memory — `sources`

De dónde salió una versión. Se reutiliza la fila si ya existe la misma pareja `(kind, uri)` (`memory/src/main.py`, ingest).

| Elemento | Descripción | Composición o tipo | Longitud | Valores permitidos |
|---|---|---|---|---|
| `sources.id` | Identificador de la fuente. | UUID | 36 caracteres | Único |
| `sources.kind` | Clase de origen. | varchar | 30 | No nulo. `SourceKind`: `whatsapp`, `pdf`, `image`, `audio`, `web`, `cli`, `api`, `agent`. No existe el valor `telegram` ni `dashboard` |
| `sources.uri` | Localización estable. El pipeline usa `source_uri` del archivo o `{provider}:{message_id}`. | varchar sin longitud | Sin tope | Nulo permitido |
| `sources.raw_ref` | Referencia cruda (id de mensaje, nota libre del MCP). | varchar sin longitud | Sin tope | Nulo permitido |
| `sources.captured_at` | Momento en que se registró la fuente. | timestamptz | — | Default `now()`. No nulo |
| `sources.metadata` | Datos del canal. Atributo ORM: `metadata_json`. | jsonb | Variable | Default `{}`. En el asistente, `save_memory` manda `captured_via: "assistant"` |

### 5. Memory — `relations`

Arista del grafo. Clave compuesta: `source_id`, `target_id`, `relation_type`, `valid_from`. Índice parcial `ix_relations_source_active` sobre `source_id` donde `valid_to` es nulo.

| Elemento | Descripción | Composición o tipo | Longitud | Valores permitidos |
|---|---|---|---|---|
| `relations.source_id` | Nodo origen. FK a `knowledge_nodes.id`, `ON DELETE CASCADE`. | UUID | 36 caracteres | Parte de la clave |
| `relations.target_id` | Nodo destino. Misma FK. | UUID | 36 caracteres | Parte de la clave |
| `relations.relation_type` | Tipo de la arista. | varchar | 50 | Parte de la clave. Si el texto no está en `RelationType`, ingest de relaciones lo guarda como `CUSTOM` y el original va a `metadata.custom_relation_type` (`memory/src/main.py`, `_normalize_relation_type`) |
| `relations.valid_from` | Inicio de vigencia. | timestamptz | — | Parte de la clave. Default `now()` |
| `relations.valid_to` | Fin de vigencia. | timestamptz | — | Nulo mientras la relación se trata como activa |
| `relations.metadata` | Datos de la arista. | jsonb | Variable | Default `{}`. En un casi-duplicado, `similarity` con el score |

### 6. Memory — `knowledge_event_log`

Registro del cambio en la misma transacción que el nodo, cuando `DATABASE_TYPE` es `postgres`.

| Elemento | Descripción | Composición o tipo | Longitud | Valores permitidos |
|---|---|---|---|---|
| `knowledge_event_log.event_id` | Identificador del evento. | UUID | 36 caracteres | Único |
| `knowledge_event_log.event_type` | Nombre del evento. | varchar | 100 | No nulo. En ingest aparecen `com.mindos.memory.knowledge.created`, `com.mindos.memory.knowledge.updated`, `com.mindos.memory.relation.created`, `com.mindos.memory.contradiction.detected`. Archivar y restaurar usan `com.mindos.memory.knowledge.archived` y `com.mindos.memory.knowledge.restored` |
| `knowledge_event_log.payload` | Cuerpo del evento. | jsonb | Variable | Default `{}` |
| `knowledge_event_log.logged_at` | Momento del registro. | timestamptz | — | Default `now()`. No nulo |

### 7. Memory — episodios de razonamiento

Migración `0004_thinking_graph.py`. El episodio es el proceso; el nodo es el resultado. El comentario del modelo dice que el `id` del episodio coincide, por convención, con el `correlation_id` de la ejecución.

`reasoning_episodes`:

| Elemento | Descripción | Composición o tipo | Longitud | Valores permitidos |
|---|---|---|---|---|
| `reasoning_episodes.id` | Identificador del episodio. | UUID | 36 caracteres | Único |
| `reasoning_episodes.goal` | Meta pedida. | varchar sin longitud | Sin tope | No nulo |
| `reasoning_episodes.correlation_id` | Correlación de la corrida. Índice `ix_reasoning_episodes_correlation`. | UUID | 36 caracteres | No nulo |
| `reasoning_episodes.agent` | Nombre del agente que ejecuta. | varchar | 100 | No nulo |
| `reasoning_episodes.status` | Estado del episodio. | varchar | 20 | No nulo. Default `running`. `EpisodeStatus`: `running`, `completed`, `failed`, `pending_approval`, `rejected`. `pending_approval` cabe en 20 caracteres |
| `reasoning_episodes.started_at` | Inicio. | timestamptz | — | Default `now()`. No nulo |
| `reasoning_episodes.ended_at` | Cierre. | timestamptz | — | Nulo mientras sigue abierto |
| `reasoning_episodes.final_output` | Texto final. | varchar sin longitud | Sin tope | Nulo hasta el cierre |

`reasoning_steps`. Índice por `episode_id`. Índice GIN `ix_reasoning_steps_knowledge_refs` sobre el jsonb.

| Elemento | Descripción | Composición o tipo | Longitud | Valores permitidos |
|---|---|---|---|---|
| `reasoning_steps.id` | Identificador del paso. | UUID | 36 caracteres | Único |
| `reasoning_steps.episode_id` | Episodio. FK a `reasoning_episodes.id`, `ON DELETE CASCADE`. | UUID | 36 caracteres | Debe existir |
| `reasoning_steps.step_index` | Orden dentro del episodio. | entero | 4 bytes | No nulo. Al resolver una aprobación se usa el máximo existente + 1 |
| `reasoning_steps.kind` | Clase de paso. | varchar | 20 | No nulo. `StepKind`: `plan`, `execute`, `review`, `replan`, `conclude`. El comentario del modelo lista los cuatro primeros; el DTO añade `conclude` |
| `reasoning_steps.input` | Entrada del paso. | varchar sin longitud | Sin tope | Nulo permitido |
| `reasoning_steps.output` | Salida del paso. | varchar sin longitud | Sin tope | Nulo permitido |
| `reasoning_steps.capability_name` | Capacidad usada. | varchar | 100 | Nulo si el paso no ejecuta una capacidad |
| `reasoning_steps.approved` | Resultado de revisión o de la resolución humana. | booleano | — | Nulo si no aplica. El comentario del modelo: nulo en un paso `plan` |
| `reasoning_steps.feedback` | Comentario de la revisión. | varchar sin longitud | Sin tope | Nulo permitido |
| `reasoning_steps.created_at` | Alta del paso. | timestamptz | — | Default `now()`. No nulo |
| `reasoning_steps.knowledge_refs` | Nodos citados o creados. | jsonb | Variable | Default `[]`. Lista de UUID. Sin FK, como dice el diagrama 2.6 |

[[PENDIENTE: ¿qué cambiarías de esta decisión? El paso de una aprobación guarda `approved` en un paso `execute`, y el DTO de `AppendStepRequest` describe `approved` como resultado de la revisión.]]

### 8. Catálogos que validan esas columnas

Salen de `schemas/mindos_schemas/domain/` y de `thinking_dto.py`. No son tablas.

| Elemento | Descripción | Composición o tipo | Longitud | Valores permitidos |
|---|---|---|---|---|
| `ObjectType` | Tipo de objeto cognitivo. Se persiste como texto para no alterar un tipo nativo al crecer. | enumeración de textos | Cada valor cabe en varchar(50) | `note`, `idea`, `document`, `conversation`, `concept`, `person`, `project`, `task`, `resource`, `technology`, `event`, `observation`, `experience`, `question`, `hypothesis`, `investigation`, `evidence`, `decision`, `outcome`, `learning`, `fact`, `insight` |
| `ObjectStatus` | Estado de la versión. Independiente del tipo: el comentario del enum dice que una hipótesis puede seguir siendo `object_type=hypothesis` y pasar `status` a `fact`. | enumeración de textos | Cabe en varchar(20) | `draft`, `active`, `hypothesis`, `fact`, `superseded`, `archived` |
| `SourceKind` | Canal de la fuente. | enumeración de textos | Cabe en varchar(30) | `whatsapp`, `pdf`, `image`, `audio`, `web`, `cli`, `api`, `agent` |
| `RelationType` | Catálogo de aristas. | enumeración de textos | Cabe en varchar(50) | `PART_OF`, `RELATED_TO`, `DERIVED_FROM`, `SUPPORTS`, `CONTRADICTS`, `CAUSED_BY`, `DUPLICATE_OF`, `MENTIONS`, `ANSWERS`, `EVIDENCES`, `DECIDES`, `LEADS_TO`, `CUSTOM` |
| `StepKind` | Clase de paso de razonamiento. | literal | Cabe en varchar(20) | `plan`, `execute`, `review`, `replan`, `conclude` |
| `EpisodeStatus` | Estado del episodio. | literal | Cabe en varchar(20) | `running`, `completed`, `failed`, `pending_approval`, `rejected` |

`SAVEABLE_TYPES` (lo que `save_memory` acepta) es un subconjunto de `ObjectType`: `note`, `idea`, `decision`, `learning`, `fact`, `task`, `question`, `hypothesis`, `observation`, `experience`, `person`, `project`, `event`, `resource`, `concept`. La herramienta MCP documenta otro subconjunto: `note`, `idea`, `fact`, `hypothesis`, `decision`, `document`, `concept`. [[PENDIENTE: ¿el diccionario debe dejar los dos subconjuntos o el equipo unifica el catálogo de captura?]]

### 9. Agents — conversaciones, rutinas y uso

Migración `0001_agent_tables.py`. Los id son `String(36)`, no el tipo UUID de Postgres: el diagrama 2.6 los llama «UUID versión 7 en 36 caracteres».

`agent_conversations`:

| Elemento | Descripción | Composición o tipo | Longitud | Valores permitidos |
|---|---|---|---|---|
| `agent_conversations.id` | Conversación del asistente. | varchar | 36 | Clave |
| `agent_conversations.started_at_label` | Etiqueta legible del inicio. | text | Sin tope | No nulo |
| `agent_conversations.messages` | Historial en el formato que consume la API del modelo. | jsonb | Variable | Default `[]` |
| `agent_conversations.transcript` | Historial que restaura la interfaz. Cada mensaje del DTO: `role` `user` o `assistant`, `text`, `tools`, `stop_reason`. | jsonb | Variable | Default `[]` |
| `agent_conversations.created_at` | Alta. | timestamptz | — | Default `now()`. No nulo |
| `agent_conversations.updated_at` | Última escritura. | timestamptz | — | Default `now()`. No nulo |

`agent_routines`. Índice `ix_agent_routines_status_next_run` sobre `(status, next_run_at)`.

| Elemento | Descripción | Composición o tipo | Longitud | Valores permitidos |
|---|---|---|---|---|
| `agent_routines.id` | Identificador. | varchar | 36 | Clave |
| `agent_routines.title` | Nombre corto. | varchar | 120 | No nulo. El DTO `CreateRoutineRequest` exige 1 a 120 |
| `agent_routines.prompt` | Texto que el asistente ejecuta en cada corrida. | text | Sin tope en la tabla | No nulo. El DTO exige 1 a 4000 |
| `agent_routines.schedule` | Expresión cron ya normalizada (espacios simples, 5 campos). | varchar | 100 | No nulo. Tiene que pasar `croniter.is_valid`. No hay `CHECK` |
| `agent_routines.schedule_description` | La misma programación en español, o «según la expresión cron …» si no hay frase hecha. | text | Sin tope | No nulo |
| `agent_routines.timezone` | Zona IANA en la que se lee el cron. | varchar | 64 | No nulo. `ZoneInfo` tiene que reconocerla |
| `agent_routines.status` | Estado operativo. | varchar | 30 | No nulo. `RoutineStatus`: `pending_activation`, `active`, `paused`, `archived`. Alta de la API de la persona: `active`. Alta de `create_routine`: `pending_activation` |
| `agent_routines.created_by` | Quién la registró. | varchar | 20 | No nulo. `assistant` o `user` |
| `agent_routines.created_at` | Alta. La pone la aplicación; la migración no declara default. | timestamptz | — | No nulo |
| `agent_routines.next_run_at` | Siguiente instante. | timestamptz | — | Nulo si no hay hora |
| `agent_routines.last_run_at` | Última corrida. | timestamptz | — | Nulo si no ha corrido |
| `agent_routines.runs_count` | Corridas acumuladas. | entero | 4 bytes | No nulo. Default 0 |

`agent_routine_runs`. Índice por `(routine_id, started_at)`. Único parcial `uq_agent_routine_runs_one_running`: un solo `status = 'running'` por `routine_id`.

| Elemento | Descripción | Composición o tipo | Longitud | Valores permitidos |
|---|---|---|---|---|
| `agent_routine_runs.id` | Identificador de la corrida. | varchar | 36 | Clave |
| `agent_routine_runs.routine_id` | Rutina. FK a `agent_routines.id`. | varchar | 36 | Debe existir |
| `agent_routine_runs.started_at` | Inicio. | timestamptz | — | No nulo |
| `agent_routine_runs.finished_at` | Fin. | timestamptz | — | Nulo mientras `running` |
| `agent_routine_runs.status` | Resultado de esta corrida. | varchar | 20 | No nulo. `running`, `ok`, `error` |
| `agent_routine_runs.output` | Texto del asistente, o el error legible. Si falla antes de texto, el runner guarda «No se pudo completar la rutina.» | text | Sin tope | No nulo. Default cadena vacía |

`agent_usage_turns`. La migración 0002 añade `routine_id` y `run_id`. Índice `ix_agent_usage_turns_at` y `ix_agent_usage_turns_routine_id`. Esas dos columnas nuevas no tienen FK.

| Elemento | Descripción | Composición o tipo | Longitud | Valores permitidos |
|---|---|---|---|---|
| `agent_usage_turns.id` | Identificador del turno. | varchar | 36 | Clave |
| `agent_usage_turns.conversation_id` | Conversación del turno. Sin FK. | varchar | 36 | No nulo |
| `agent_usage_turns.at` | Cierre del turno. | timestamptz | — | No nulo |
| `agent_usage_turns.ok` | Si el turno terminó bien. | booleano | — | No nulo |
| `agent_usage_turns.duration_seconds` | Duración. | float8 | 8 bytes | No nulo |
| `agent_usage_turns.tools` | Nombres de herramientas usadas. | jsonb | Variable | Default `[]` |
| `agent_usage_turns.input_tokens` | Tokens de entrada. | entero | 4 bytes | No nulo. Default 0 |
| `agent_usage_turns.output_tokens` | Tokens de salida. | entero | 4 bytes | No nulo. Default 0 |
| `agent_usage_turns.cache_read_input_tokens` | Tokens leídos de caché. | entero | 4 bytes | No nulo. Default 0 |
| `agent_usage_turns.cache_creation_input_tokens` | Tokens escritos en caché. | entero | 4 bytes | No nulo. Default 0 |
| `agent_usage_turns.routine_id` | Rutina, si el turno fue una corrida. | varchar | 36 | Nulo en el chat |
| `agent_usage_turns.run_id` | Corrida. | varchar | 36 | Nulo en el chat |

Campos que el `RoutineDto` calcula y no están en `agent_routines`: `cost_usd` (número, default 0), `costed_runs` (entero, default 0), `runs_per_month` (número o nulo; disparos en 30 días, corte de cálculo en 2000), `estimated_monthly_usd` (número o nulo; nulo en demo, sin corridas con costo, o si no hubo tasa). `RoutineRunDto` añade `duration_seconds`, `input_tokens`, `output_tokens` y `cost_usd`, nulos si esa corrida no tiene uso registrado.

[[PENDIENTE: ¿qué cambiarías de esta decisión? El costo vive en la respuesta y en `agent_usage_turns`, no en la fila de la rutina. Quien lea solo la tabla no ve el costo.]]

### 10. Elementos de la API que no tienen columna

Hace falta listarlos porque los casos de uso los mandan y no están en Alembic.

Petición de captura por canal, `InboundMessageRequest` (`comms/src/main.py`). El evento en Redis es el registro; no hay tabla de mensajes.

| Elemento | Descripción | Composición o tipo | Longitud | Valores permitidos |
|---|---|---|---|---|
| `inbound.provider` | Canal que publica. | texto | Sin tope en el DTO | En el código leído: `dashboard`, `cli`, `whatsapp`. No es el mismo catálogo que `SourceKind` |
| `inbound.sender_id` | Remitente en su canal. | texto | Sin tope | Obligatorio. Pasa a `author` de la versión, y esa columna sí corta en 100 |
| `inbound.recipient_id` | Destinatario. | texto | Sin tope | Default `mindos` |
| `inbound.text` | Cuerpo. | texto | Sin tope en el DTO | Obligatorio; puede ir vacío si el medio aporta el texto después |
| `inbound.message_id` | Id del canal. | texto | Sin tope | Nulo: Comms genera un UUIDv7 |
| `inbound.media_url` | URL de un adjunto ya subido. | texto | Sin tope | Nulo. El pipeline que se leyó usa `metadata.media_base64`, no este campo |
| `inbound.metadata.media_kind` | Clase de adjunto. | texto | — | `image`, `audio`, `document` en la consola y en Baileys |
| `inbound.metadata.mimetype` | Tipo MIME. | texto | — | PDF tratado aparte cuando es `application/pdf` |
| `inbound.metadata.media_base64` | Bytes del archivo. | texto base64 | El Gateway rechaza el cuerpo por encima de 10 MiB | Ausente si no hay archivo |

Petición de ingest que no es columna suelta: `on_duplicate` es `link` (default), `new_version` o `force_new`. No se persiste. `node_id` opcional elige el nodo a versionar. `duplicate_of` y `duplicate_score` solo viajan en la respuesta.

Aprobación. Almacén `InMemoryApprovalStore`. Se pierde al reiniciar el proceso. El episodio sí queda en `reasoning_episodes`.

| Elemento | Descripción | Composición o tipo | Longitud | Valores permitidos |
|---|---|---|---|---|
| `approval.id` | Solicitud. | UUID | 36 caracteres | Único en el proceso |
| `approval.episode_id` | Episodio que quedó en pausa. | UUID | 36 caracteres | Debe poder leerse en Memory al cerrar; si Memory no responde, el índice de paso cae a 0 |
| `approval.step_id` | `PlanStep.step_id`. El DTO avisa que es un índice, no un UUID. | entero | 4 bytes | Distinto de `reasoning_steps.id`, que sí es UUID |
| `approval.capability_name` | Capacidad que no se ejecutó. | texto | Sin tope en el DTO | Nombre registrado |
| `approval.inputs` | Parámetros guardados para el despacho posterior. | objeto | Variable | Cualquier JSON |
| `approval.status` | Estado de la solicitud. | texto | — | `pending`, `approved`, `rejected` |
| `approval.reply_to` | A dónde avisar. | objeto o nulo | — | Claves usadas en el código: `provider`, `sender_id` |
| `approval.created_at` | Alta. | timestamptz | — | La pone el almacén |
| `approval.resolved_at` | Cierre. | timestamptz | — | Nulo mientras `pending` |
| `approval.result_output` | Salida o el texto fijo de rechazo. | texto | Sin tope | Nulo antes de resolver. Rechazo: «Rechazada por el usuario; la capacidad no se ejecutó.» |
| `approval.resolved_by` | Quién pulsó, en la petición. | texto | Sin tope | Opcional. La consola manda el usuario de la sesión. No hay columna |
| `approval.executed` | Si el despacho quedó `completed`. | booleano | — | Solo en la respuesta. Falso al rechazar |

Chat del asistente, `AssistantChatRequest`: `message` texto de 1 a 50 000 caracteres; `conversation_id` texto o nulo. `AssistantStatusResponse.provider`: `anthropic` o `demo`. `AssistantSourceDto.kind`: `memory` o `web`.

[[PENDIENTE: ¿qué cambiarías de esta decisión? La bandeja de aprobaciones no está en el diagrama 2.6 porque no es una tabla. La versión 1 del diccionario la incluye igual, como dato del requerimiento CU-04.]]

### 11. Qué no entra en esta versión

- Secretos y configuración (`MINDOS_API_KEY`, hash de contraseña, `JWT_SECRET`). No son datos de negocio del diccionario.
- El cupo del Gateway (120 peticiones, 60 segundos, cuerpo de 10 MiB) es regla de interfaz, no una columna.
- Umbrales 0.92 (dedup), 0.65 (auto-enlace y contradicción) y los pesos 0.5 / 0.2 / 0.15 / 0.15 del contexto están en `memory/src/config.py`. [[PENDIENTE: ¿el equipo los quiere como filas del diccionario o solo en las reglas de negocio?]]

[[PENDIENTE: ¿qué cambiarías de esta decisión? Parar la versión 1 en estas tablas y dejar fuera colas de Redis, IndexedDB de la captura sin red y el grafo en memoria del vector store cuando `DATABASE_TYPE` no es postgres.]]

## Referencias

- Wiegers, Karl y Beatty, Joy. *Software Requirements*, capítulo 13, figura 13-4. El diccionario de esta versión usa sus cinco columnas: elemento, descripción, composición o tipo, longitud y valores permitidos.
- [[PENDIENTE: edición y páginas del PDF del curso]]
- Archivos del repositorio: `memory/alembic/versions/0001_initial_schema.py`; `memory/alembic/versions/0002_cognitive_fields.py`; `memory/alembic/versions/0003_provenance.py`; `memory/alembic/versions/0004_thinking_graph.py`; `agents/alembic/versions/0001_agent_tables.py`; `agents/alembic/versions/0002_usage_routine.py`; `memory/src/infrastructure/database/models.py`; `memory/src/config.py`; `schemas/mindos_schemas/domain/object_type.py`; `schemas/mindos_schemas/domain/source.py`; `schemas/mindos_schemas/domain/relation_type.py`; `schemas/mindos_schemas/api/v1/memory_dto.py`; `schemas/mindos_schemas/api/v1/thinking_dto.py`; `schemas/mindos_schemas/api/v1/approval_dto.py`; `schemas/mindos_schemas/api/v1/assistant_dto.py`; `schemas/mindos_schemas/api/v1/routine_dto.py`; `comms/src/main.py`; `agents/src/infrastructure/adapters/in_memory_approval_store.py`; `dashboard/src/content/diagrams/bases-de-datos.ts` (id 2.6).

## Uso de IA

| Pregunta | Respuesta |
|---|---|
| ¿Qué herramienta se usó? | [[PENDIENTE: herramienta y modelo]] |
| ¿Para qué? | Generar la estructura y un primer borrador a partir del código y la documentación del repositorio. |
| ¿Qué cambió el equipo? | [[PENDIENTE: qué partes reescribiste, qué estaba mal o faltaba, qué decidiste distinto]] |
| ¿Quién lo revisó? | [[PENDIENTE: responsable]] lo reescribió; [[PENDIENTE: otra persona]] lo revisó. |
| ¿Qué partes son 100 % del equipo? | [[PENDIENTE]] |
