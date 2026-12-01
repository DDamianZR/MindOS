# Modelo CRC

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

Doce tarjetas en el formato de Scott Ambler (Agile Modeling): una clase o unidad cohesiva, sus responsabilidades y los colaboradores con los que cumple esas responsabilidades. Cada dato sale del código citado. Donde el código no usa una clase (una función de ruta o un módulo de funciones), la tarjeta lo dice.

El catálogo de clases del dominio y de los servicios ya está dibujado en [/diagrams?d=1.2](/diagrams?d=1.2). Estas tarjetas no lo repiten: bajan a las unidades que ejecutan la captura, la contradicción, el contexto, la explicación, el asistente y la aprobación.

[[PENDIENTE: ¿qué clases quitarías de este juego de doce y cuáles del diagrama 1.2 meterías en su lugar?]]

### 1. IngestionPipelineService

| Clase | Responsabilidades | Colaboradores |
|---|---|---|
| `IngestionPipelineService` | Consumir cada `MessageReceivedEvent` del bus `mindos.comms`. Descartar el evento si el JSON no valida o si, tras resolver medios, el texto queda vacío. Decidir el `SourceKind` según `provider`, `media_kind` y el MIME. Guardar el binario y extraer texto (OCR en imagen o PDF; STT en audio). Ingirir siempre como `object_type: "note"` vía `POST /api/v1/memory/ingest`. Proponer hasta 3 relaciones si la búsqueda devuelve un vecino distinto con puntuación ≥ 0,65 y el LLM confirma una etiqueta del catálogo `RELATED_TO`, `PART_OF`, `MENTIONS`, `CAUSED_BY`, `DERIVED_FROM`, `LEADS_TO`. Si el LLM clasifica el texto como pregunta, llamar a `POST /api/v1/agents/execute`. En CLI no manda `reply_to`. Un fallo de ingesta, de búsqueda, del LLM o del agente se registra y el consumidor sigue. | `MessageReceivedEventData`; `StoragePort`; `OcrPort`; `SttPort`; `LlmPort`; cliente HTTP hacia Memory; cliente HTTP hacia Agents; `_determine_source_kind` |

Fuente: `memory/src/application/services/ingestion_pipeline.py` (constantes en las líneas 21-24; clase desde la línea 41). El pipeline fija `"object_type": "note"` en `_ingest`. Por eso esta tarjeta no detecta contradicciones: ese chequeo vive en la ingesta y solo corre para `fact` o `hypothesis`.

[[PENDIENTE: ¿qué cambiarías de esta decisión? El canal siempre guarda una nota y deja la contradicción para quien ingiere un hecho. ¿Te parece el corte correcto o querrías que una nota también se contrastara?]]

### 2. ingest_knowledge

| Unidad | Responsabilidades | Colaboradores |
|---|---|---|
| `ingest_knowledge` (función de ruta, no una clase) | Atender `POST /api/v1/memory/ingest`. Calcular el embedding una sola vez y reutilizarlo en el deduplicado y en el `upsert`. Si no viene `node_id` y `on_duplicate` no es `force_new`, tratar como casi-duplicado al vecino más cercano con puntuación ≥ `DEDUP_SIMILARITY_THRESHOLD` (0,92) cuya versión vigente no esté archivada. Con el valor por defecto `link`, crear un nodo nuevo y una relación `DUPLICATE_OF`. Con `new_version`, reutilizar el `node_id` del duplicado y subir el número de versión. Con `force_new`, o si el llamador ya mandó `node_id`, no aplicar el deduplicado. La versión nueva apunta a `parent_version_id` de la versión anterior (su `version_id`, no el `node_id`). Reutilizar la fuente si ya existe el par `(kind, uri)`; si no, crear una. Publicar `knowledge.created` en la versión 1 y `knowledge.updated` a partir de la 2, después de guardar el `event_log`. Si el tipo es `fact` o `hypothesis`, pedir el chequeo de contradicciones. | `IngestKnowledgeRequest` (`on_duplicate` por defecto `"link"`); `EmbeddingPort`; `VectorStorePort`; `DatabasePort`; `ContradictionDetectorService`; bus de eventos |

Fuente: `memory/src/main.py`, función `ingest_knowledge` (el bloque de deduplicado y versión empieza hacia la línea 370). Umbral: `memory/src/config.py`, `DEDUP_SIMILARITY_THRESHOLD = 0.92`. Contrato: `schemas/mindos_schemas/api/v1/memory_dto.py`, campo `on_duplicate`.

[[PENDIENTE: ¿qué cambiarías de esta decisión? `link` deja dos nodos unidos y `new_version` funde el texto en el nodo viejo. ¿Cuál debe ser el default para una captura de WhatsApp y por qué?]]

### 3. ContradictionDetectorService

| Clase | Responsabilidades | Colaboradores |
|---|---|---|
| `ContradictionDetectorService` | Comparar un nodo con sus vecinos semánticos (`top_k` por defecto 5, más uno por si la búsqueda se incluye a sí misma). Ignorar al propio nodo, a quien quede bajo el umbral (por defecto 0,65) y a quien no sea `fact` o `hypothesis`. Preguntar al LLM si las dos afirmaciones no pueden ser ciertas a la vez. Solo si responde `contradicts: true`, guardar una arista `CONTRADICTS` con `rationale` y `confidence`. Si el LLM falla o el JSON no sirve, no crear la arista. `run_batch` recorre hasta 200 versiones recientes y repite el mismo chequeo. | `DatabasePort`; `VectorStorePort`; `EmbeddingPort`; `LlmPort`; `ObjectType.FACT`; `ObjectType.HYPOTHESIS` |

Fuente: `memory/src/application/services/contradiction_detector.py`. Lo dispara `ingest_knowledge` cuando `request.object_type in CONTRADICTABLE_TYPES` (`memory/src/main.py`, hacia la línea 494). Umbrales de configuración: `CONTRADICTION_SIMILARITY_THRESHOLD = 0.65` y `CONTRADICTION_TOP_K = 5` en `memory/src/config.py`.

[[PENDIENTE: ¿qué cambiarías de esta decisión? Ante un fallo del modelo el sistema prefiere no marcar nada. ¿Aceptas ese falso negativo o querrías una cola de revisión humana?]]

### 4. ContextBuilderService

| Clase | Responsabilidades | Colaboradores |
|---|---|---|
| `ContextBuilderService` | Armar el `ContextBundle` que cita nodos. Tomar las semillas vectoriales (`limit` por defecto 5). Expandir el grafo hasta `depth` (por defecto 1) heredando la similitud multiplicada por `graph_expansion_decay` (0,7). Una semilla hallada por vector sigue con `via_graph = false` aunque el grafo también la toque. Reordenar con la suma `0,50·similitud + 0,20·importance + 0,15·recencia + 0,15·confidence`. La recencia vale 1,0 al crearse y 0,5 a los 30 días. Excluir el nodo cuya versión vigente no aparece (archivado). Etiquetar citas `n1`, `n2`, … Truncar la línea temporal a 5 hitos. Resumir solo las aristas con un extremo entre los fragmentos finales. | `VectorStorePort`; `DatabasePort` (`query_relations_recursive`, `get_latest_node_version`); `EmbeddingPort`; `ContextBundle`; `ContextFragment`; `ContextTimelineEntry` |

Fuente: `memory/src/application/services/context_builder.py`. Los pesos por defecto también están en `memory/src/config.py` (`CONTEXT_WEIGHT_*`). El recorrido de negocio está en [/diagrams?d=1.4](/diagrams?d=1.4) (actividad A5).

[[PENDIENTE: ¿qué cambiarías de esta decisión? Los cuatro pesos suman 1,0 y el código no lo valida. ¿Los dejarías así o le darías más peso a la recencia o a la confianza?]]

### 5. ExplainabilityService

| Clase | Responsabilidades | Colaboradores |
|---|---|---|
| `ExplainabilityService` | Responder «¿cómo llegué a esto?». `explain_node` recorre hacia atrás, hasta profundidad 3, las aristas `DECIDES`, `EVIDENCES`, `DERIVED_FROM` y `ANSWERS`, arma el árbol de evidencia con la fuente de cada nivel y adjunta los episodios que citan el nodo. Omite un origen ya visitado. `explain_episode` no recorre el grafo: narra meta, pasos (`plan`, `replan`, `execute`, `review`, `conclude`) y el resultado. Si el nodo o el episodio no existen, la ruta responde 404. | `build_evidence_tree`; `DatabasePort`; `ThinkingGraphPort`; `episode_dict_to_dto`; `SourceDto` |

Fuente: `memory/src/application/services/explainability.py`. Rutas: `GET /api/v1/thinking/explain/{node_id}` y `GET /api/v1/thinking/explain/episode/{episode_id}` en `memory/src/api/thinking_router.py`. El conjunto más estrecho `SUPPORTS` y `EVIDENCES` lo usa el apoyo de una recomendación, no esta tarjeta.

[[PENDIENTE: ¿qué cambiarías de esta decisión? La narración del episodio y el árbol del nodo son dos respuestas distintas. ¿El usuario debería verlas juntas en la consola?]]

### 6. ClaudePersonalAgent

| Clase | Responsabilidades | Colaboradores |
|---|---|---|
| `ClaudePersonalAgent` | Implementar `PersonalAgentPort`. Abrir un turno con `beta.messages.stream` (modelo por defecto `claude-sonnet-5-5`), pensamiento adaptativo y el prompt de sistema. Anunciar herramientas del servidor `web_search` y `web_fetch` (máximo 5 usos cada una) sin ejecutarlas en el toolbox. Ejecutar las herramientas locales en paralelo, en un solo mensaje `tool_result`. Reintentar hasta 2 veces (`_MAX_JSON_RETRIES = 2`) un JSON de herramienta que el SDK no pudo leer. Ante error de API, rechazo (`refusal`), `tool_use` cortado por `max_tokens`, demasiadas rondas (`ASSISTANT_MAX_TOOL_ROUNDS`, por defecto 10) o un generador que se cierra a medias, borrar los mensajes añadidos desde el checkpoint. `pause_turn` continúa sin cerrar el turno. | `AssistantToolbox`; `Conversation`; cliente Anthropic; `BASE_SYSTEM_PROMPT`; eventos `TextDelta`, `ThinkingDelta`, `ToolStarted`, `ToolFinished`, `TurnRestarted`, `TurnFailed`, `TurnFinished` |

Fuente: `agents/src/infrastructure/adapters/claude_personal_agent.py` (constantes al inicio; `stream_reply` desde la línea 315). Tope de rondas: `agents/src/config.py`, `ASSISTANT_MAX_TOOL_ROUNDS = 10`. El flujo ya está en [/diagrams?d=4.3](/diagrams?d=4.3).

[[PENDIENTE: ¿qué cambiarías de esta decisión? Revertir el turno entero borra también lo que el modelo ya había acertado. ¿Preferirías conservar las rondas buenas?]]

### 7. AssistantToolbox

| Clase | Responsabilidades | Colaboradores |
|---|---|---|
| `AssistantToolbox` | Publicar las especificaciones y resolver el nombre aunque cambie solo el uso de mayúsculas. Validar la entrada con el modelo Pydantic de cada herramienta. No lanzar: un nombre desconocido, una entrada inválida o un fallo de memoria vuelven como `ToolOutcome` con `is_error`. Ejecutar `search_memory`, `save_memory`, `list_decisions`, `find_contradictions`, `recall_past_thinking`, `explain_knowledge`, `get_history`, `create_routine` y `list_routines`. `search_memory` pide el contexto con `depth=1`. `create_routine` la deja en `pending_activation` y le dice al modelo que la persona tiene que activarla. Sin almacén de rutinas, esas dos herramientas avisan y no rompen el turno. | `MemoryGatewayPort`; `RoutineStorePort`; `register_routine`; `ToolSpec`; `ToolOutcome` |

Fuente: `agents/src/application/assistant/toolbox.py` (`TOOL_SPECS` desde la línea 96; `execute` desde la línea 357; `_create_routine` deja `status="pending_activation"`).

[[PENDIENTE: ¿qué cambiarías de esta decisión? El modelo puede proponer una rutina y no puede activarla. ¿Esa fricción es la que quieres conservar?]]

### 8. CapabilityExecutor

| Clase | Responsabilidades | Colaboradores |
|---|---|---|
| `CapabilityExecutor` | Despachar el paso del plan según el registro de capacidades. Si no hay nombre de capacidad, o no está registrada, devolver `failed`. Si `requires_approval`, crear un `ApprovalRequest` y devolver `pending_approval` sin llamar al servicio. Si hay `reply_to` y `comms_url`, avisar por `POST /api/v1/comms/outbound`; si el aviso falla, la aprobación sigue creada. `execute_capability_by_name` despacha después, sin volver a pedir aprobación. Un handler de prueba tiene prioridad. Sin URL del servicio, simula y responde `completed`. Con URL, hace `POST` con los inputs en query string y propaga `X-Correlation-Id`. | `CapabilityRegistryPort`; `ApprovalPort` (por defecto `InMemoryApprovalStore`); `httpx.AsyncClient`; `ExecutionResult`; `Capability` |

Fuente: `agents/src/domain/executor/capability_executor.py`. El grafo se detiene en `pending_approval` (`agents/src/domain/planner/agent_graph.py`, `_after_execute`). El carril de la bandeja está en [/diagrams?d=4.4](/diagrams?d=4.4).

[[PENDIENTE: ¿qué cambiarías de esta decisión? La simulación cuando falta la URL responde como si hubiera ejecutado. ¿Eso debe seguir ocurriendo fuera de las pruebas?]]

### 9. PlannerExecutorReviewerGraph

| Clase | Responsabilidades | Colaboradores |
|---|---|---|
| `PlannerExecutorReviewerGraph` | Compilar el grafo `plan_step → execute_step → review_step`. Abrir el episodio en el primer plan. Si el ejecutor deja el paso en `pending_approval`, terminar. Si el revisor aprueba y quedan pasos, seguir; si aprueba el último, guardar `final_output`. Si rechaza o la revisión lanza, contar un reintento. Con `retries` menor que `max_retries` (el estado usa 3 si no trae otro valor), volver a planificar con el feedback. Al llegar al máximo, cerrar con error y `final_output` que explica el tope. Registrar cada paso en el `ReasoningRecorderPort` (por defecto el que no hace nada). | `Planner`; `Executor`; `Reviewer`; `ReasoningRecorderPort`; `AgentState`; LangGraph (`StateGraph`) |

Fuente: `agents/src/domain/planner/agent_graph.py` (`_retry_or_giveup` hacia la línea 256). Quien arma el grafo de una meta pasa `max_retries=3` (`agents/src/main.py`, hacia la línea 373). La actividad está en [/diagrams?d=1.4](/diagrams?d=1.4).

El propio modelo de dominio anota un hueco: no hay arista condicional después de `plan_step`. Si planificar falla y `steps` queda vacío, `execute_step` indexa un paso que no existe y la petición puede terminar en HTTP 500 (`docs/modelo-dominio/README.md`).

[[PENDIENTE: ¿qué cambiarías de esta decisión? ¿Pararías el grafo cuando el plan viene vacío, o lo dejas fallar para no ocultar el error del planificador?]]

### 10. ConversationStorePort

| Clase | Responsabilidades | Colaboradores |
|---|---|---|
| `ConversationStorePort` | Abrir una conversación con id `uuid7`, recuperarla o devolver vacío si no existe, y guardar historial del proveedor y transcripción al cerrar el turno. Lo guardado tiene que poder reenviarse tal cual, con bloques de razonamiento y firmas. | `Conversation` |
| `PgConversationStore` | Cumplir el puerto sobre la tabla `agent_conversations`. Copiar mensajes y transcripción al leer, para no devolver la fila ya desconectada. En `save`, hacer upsert por id. | `SessionFactory`; `DbConversation`; `to_jsonable`; `describe_moment` |
| `InMemoryConversationStore` | Cumplir el mismo puerto en el proceso. Conservar como máximo 200 conversaciones y soltar la que lleva más tiempo sin usarse. Se pierde al reiniciar. | `OrderedDict`; `Conversation`; `describe_moment` |

Fuente: `agents/src/application/ports/conversation_store.py`; `agents/src/infrastructure/adapters/pg_conversation_store.py`; `agents/src/infrastructure/adapters/in_memory_conversation_store.py`. Quién elige el adaptador es configuración (`AGENTS_STORE`); el criterio de negocio está en `plan/README.md`, fase 9.

`assistant_chat` pide la conversación al puerto, responde 404 si el id ya no existe y 409 si ese id está en `_busy_conversations` (`agents/src/api/assistant_router.py`).

[[PENDIENTE: ¿qué cambiarías de esta decisión? El tope de 200 solo aplica al almacén en memoria. ¿Hace falta un tope también en Postgres?]]

### 11. Control de acceso del Gateway

| Unidad | Responsabilidades | Colaboradores |
|---|---|---|
| Módulo `security` (funciones, no una clase) | `hash_password` y `verify_password` con Argon2id. Contraseña vacía, hash vacío o hash ilegible: rechazar, sin propagar la excepción. `create_access_token` firma `sub`, `iat` y `exp`. `decode_access_token` devuelve el payload o `None` si el token no es válido. | `PasswordHasher` (argon2); `jwt` |
| `login`, `require_auth`, `_requires_human`, middleware | `POST /api/v1/auth/login` compara usuario y hash y emite un JWT (algoritmo `HS256`, caducidad 1440 minutos). `require_auth` acepta `X-Api-Key` igual a `MINDOS_API_KEY` (identidad `"service"`) o un Bearer con `sub`. Si no, 401. Toda petición, incluido login y health, pasa por límite de tasa: 120 peticiones por IP en 60 segundos. Si el limitador lanza, la petición sigue (el límite deja pasar). `_requires_human` exige JWT de persona, y rechaza con 403 la API key, en `POST …/approvals/…/resolve`, `POST …/routines/…/activate` y `POST …/routines`. El proxy es la única entrada autenticada hacia memory, agents, comms, approvals, thinking, cognitive y mcp. Cuerpo mayor de 10 MiB: 413. | `Settings`; `RateLimiterPort` (`InMemoryRateLimiter` o `RedisRateLimiter`); `SERVICE_ROUTES` |

Fuente: `gateway/src/application/services/security.py`; `gateway/src/main.py` (`require_auth`, el middleware, `_HUMAN_ONLY_ROUTES`, `proxy`); `gateway/src/config.py`.

[[PENDIENTE: ¿qué cambiarías de esta decisión? Si Redis cae, el límite deja pasar. ¿Esa disponibilidad te convence en un sistema de una sola persona?]]

### 12. TelegramConversationService

| Clase | Responsabilidades | Colaboradores |
|---|---|---|
| `TelegramConversationService` | Atender un mensaje sin dejar caer el bucle de lectura. Si el `user_id` no está en `TELEGRAM_ALLOWED_USER_IDS`, responder con el texto que incluye ese id y no llamar al asistente. Si no hay texto, decir que solo lee texto. `/start`, `/ayuda` y `/help` envían el saludo. `/nueva` (también `/nueva@bot`) olvida la conversación de ese chat. Un comando desconocido no se reenvía al modelo. Los mensajes de un mismo chat entran de uno en uno por un `Lock`. Pedir la respuesta al `AssistantPort` con la conversación recordada. Si el asistente dice que esa conversación no existe, olvidarla y repetir sin id. Traducir ocupado (409) y no disponible a los textos `BUSY` y `UNAVAILABLE`. Mantener «escribiendo…» cada 4 segundos. Partir la respuesta y mandarla como HTML de Telegram, con las fuentes si hubo texto. | `ChatChannelPort`; `AssistantPort`; `AssistantReply`; `markdown_to_telegram_html`; `sources_markdown`; `split_message` |

Fuente: `telegram/src/application/services/conversation_service.py`.

[[PENDIENTE: ¿qué cambiarías de esta decisión? Un usuario no autorizado recibe su id numérico en el chat. ¿Eso ayuda a configurarlo o prefieres un rechazo sin ese dato?]]

## Referencias

- Ambler, Scott W. «CRC Model». *Agile Modeling*. https://agilemodeling.com/artifacts/crcModel.htm
- Diagramas ya publicados: [/diagrams?d=1.2](/diagrams?d=1.2), [/diagrams?d=1.4](/diagrams?d=1.4), [/diagrams?d=4.3](/diagrams?d=4.3), [/diagrams?d=4.4](/diagrams?d=4.4).
- Archivos del repositorio en los que se basa: `memory/src/application/services/ingestion_pipeline.py`, `memory/src/main.py`, `memory/src/config.py`, `memory/src/application/services/contradiction_detector.py`, `memory/src/application/services/context_builder.py`, `memory/src/application/services/explainability.py`, `memory/src/api/thinking_router.py`, `schemas/mindos_schemas/api/v1/memory_dto.py`, `agents/src/infrastructure/adapters/claude_personal_agent.py`, `agents/src/application/assistant/toolbox.py`, `agents/src/domain/executor/capability_executor.py`, `agents/src/domain/planner/agent_graph.py`, `agents/src/main.py`, `agents/src/api/assistant_router.py`, `agents/src/application/ports/conversation_store.py`, `agents/src/infrastructure/adapters/pg_conversation_store.py`, `agents/src/infrastructure/adapters/in_memory_conversation_store.py`, `agents/src/config.py`, `gateway/src/application/services/security.py`, `gateway/src/main.py`, `gateway/src/config.py`, `telegram/src/application/services/conversation_service.py`, `docs/modelo-dominio/README.md`, `plan/README.md`.

## Uso de IA

| Pregunta | Respuesta |
|---|---|
| ¿Qué herramienta se usó? | [[PENDIENTE: herramienta y modelo]] |
| ¿Para qué? | Generar la estructura y un primer borrador a partir del código y la documentación del repositorio. |
| ¿Qué cambió el equipo? | [[PENDIENTE: qué partes reescribiste, qué estaba mal o faltaba, qué decidiste distinto]] |
| ¿Quién lo revisó? | [[PENDIENTE: responsable]] lo reescribió; [[PENDIENTE: otra persona]] lo revisó. |
| ¿Qué partes son 100 % del equipo? | [[PENDIENTE]] |
