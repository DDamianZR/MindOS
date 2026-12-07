# Especificación de requerimientos — CU-03 Preguntar al asistente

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

El turno del asistente, sus herramientas y el canal de Telegram ya están en el catálogo: [arquitectura de agentes](/diagrams?d=8.1), [invocación de herramientas](/diagrams?d=8.4), [integración MCP](/diagrams?d=8.5). Este caso es la pregunta del dueño al asistente de MindOS (consola o Telegram), no la herramienta `mindos_search` de un cliente MCP. Esa búsqueda directa es CU-02.

### 1. Texto de especificación

| Campo | Valor |
|---|---|
| Id | CU-03 |
| Nombre | Preguntar al asistente |
| Actor primario | Dueño de MindOS |
| Actores secundarios | Gateway, servicio Agents, API de Anthropic (si el proveedor efectivo es `anthropic`) o el asistente de demostración, Memory (cuando una herramienta lee o guarda), canal de Telegram |
| Descripción | El dueño escribe una pregunta o una nota dictada. El asistente responde en un stream de eventos, puede usar herramientas sobre la memoria y muestra las fuentes de esas herramientas. |
| Precondiciones | Credencial aceptada por el Gateway. En la consola, sesión en `/assistant`. En Telegram, `TELEGRAM_BOT_TOKEN`, `MINDOS_API_KEY` y el `user_id` dentro de `TELEGRAM_ALLOWED_USER_IDS`. |
| Disparador | El dueño envía el compositor, pulsa un comienzo de frase y luego envía, o escribe un texto que no es un comando al bot. |
| Postcondiciones (éxito) | La conversación queda guardada (`store.save`). El primer evento ya entregó `conversation_id`. El turno queda anotado en uso, con `ok` según haya llegado `TurnFinished`. Si una herramienta fue `save_memory`, además existe el nodo de CU-01. |
| Postcondiciones (fallo) | Si el turno falla, el historial se deja consistente (el comentario del router habla de rollback) y aun así se intenta `store.save` y `record_turn` con `ok` falso. Una conversación ocupada no acepta otro turno. |

#### Flujo básico

1. La consola, si `sessionStorage` tiene `mindos_assistant_conversation`, pide `GET /api/v1/agents/assistant/conversations/{id}` y pinta `messages`.
2. El dueño escribe en el compositor. Placeholder: «Pregunta a tu memoria o dicta una nota». Botones: «Enviar» (texto solo para lector de pantalla) y, durante el stream, «Detener».
3. La consola llama `POST /api/v1/agents/assistant/chat` con `Accept: text/event-stream`, cuerpo `AssistantChatRequest`: `message` (1 a 50 000 caracteres) y `conversation_id` o nulo (`assistant_dto.py`).
4. El Gateway, al ver `text/event-stream`, reenvía el stream sin esperarlo entero (`gateway/src/main.py`, `_proxy_stream`). El header `X-Accel-Buffering: no` sale del router de Agents.
5. Si `conversation_id` viene y no está en el almacén, **404**: «Esa conversación ya no existe (el servicio se reinició). Empieza una nueva.» El comentario del DTO de estadísticas dice que el uso en memoria se reinicia con el proceso; el almacén de conversaciones puede ser Postgres (Fase 9). El texto del 404 sigue diciendo que el servicio se reinició. [[PENDIENTE: ¿el equipo corrige ese mensaje o lo deja porque el almacén en memoria sigue existiendo?]]
6. Si no viene id, `store.create()` abre conversación.
7. Si ese id está en `_busy_conversations`, **409**: «El asistente todavía está respondiendo el mensaje anterior de esta conversación.»
8. El stream emite, en orden: un evento `conversation` con `{conversation_id}`; luego cualquier mezcla de `thinking`, `text`, `tool_start`, `tool_end` y `restart`; cierra con `done` o `error` (`assistant_router.py`, docstring).
9. La consola guarda el id en `sessionStorage` al recibir `conversation`. El texto del asistente se acumula con eventos `text`. Cada herramienta muestra `label` mientras corre y, al terminar, `summary` y `sources`.
10. Proveedor y modelo salen de `GET /api/v1/agents/assistant/status`: `provider` es `anthropic` o `demo`, `model` es el nombre real, `tools` es la lista fija. El modelo por defecto de Anthropic en config es `claude-sonnet-5-5` (`agents/src/config.py`). Si no hay proveedor Anthropic, responde `DemoPersonalAgent`. Ollama no es este asistente: el comentario en `agents/src/main.py` lo deja fuera de este turno.
11. Tope de rondas de herramientas: `ASSISTANT_MAX_TOOL_ROUNDS` = 10.

Herramientas fijas (`TOOL_SPECS` en `toolbox.py`), en este orden:

| Nombre | Texto que ve la interfaz (`label`) | Para qué, según la descripción del código |
|---|---|---|
| `search_memory` | Buscando en tu memoria | Contexto citable. `limit` 1–15, default 5. |
| `save_memory` | Guardando en tu memoria | Solo si la persona pide anotar o acepta guardar. No por iniciativa del modelo. |
| `list_decisions` | Revisando tus decisiones | Decisiones de un tema, con justificación. |
| `find_contradictions` | Buscando contradicciones | Pares que se contradicen en un tema. |
| `recall_past_thinking` | Reconstruyendo lo que pensabas | Versiones vigentes en una fecha ISO 8601. |
| `explain_knowledge` | Trazando el razonamiento | Cadena de un `node_id`. |
| `get_history` | Revisando el historial | Versiones cronológicas de un `node_id`. |
| `create_routine` | Programando una rutina | Nace en `pending_activation`. El caso de activarla es CU-05. |
| `list_routines` | Revisando tus rutinas | Las que no están archivadas. |

Al terminar, el router suelta la conversación, guarda y anota el turno (duración, herramientas, tokens). Un error de guardado se registra y no revive el bloqueo.

En Telegram el mismo chat HTTP lo hace `GatewayAssistant`. El servicio mantiene un id de conversación por `chat_id`. `/nueva` lo olvida. Los mensajes de un mismo chat entran de uno en uno por un candado. La respuesta se parte y, si hubo fuentes y texto, se les añade el markdown de fuentes (`conversation_service.py`).

Comienzos que la consola deja listos, sin enviar solos (`assistant/page.tsx`): «¿Qué decidí sobre », «¿Qué pensaba hace seis meses sobre », «¿En qué me estoy contradiciendo cuando hablo de », «Resume lo que sé sobre », «Anota esto: ».

[[PENDIENTE: ¿qué cambiarías de esta decisión? El modelo puede no llamar `save_memory` aunque el dueño haya escrito «Anota esto». El requerimiento no obliga al modelo; solo ofrece la herramienta.]]

#### Flujos alternos

- **A1. Conversación nueva.** El botón «Conversación nueva» limpia el id y el hilo. En Telegram, `/nueva` responde «Listo, empezamos una conversación nueva.»
- **A2. Conversación desconocida en Telegram.** Si el asistente responde que ya no existe, el canal reintenta sin id y sigue, sin mostrar el 404 al chat (`ConversationNotFoundError`).
- **A3. El dueño pulsa «Detener».** La consola aborta el `fetch`. El estado local del turno pasa a `stopped` y el último turno ofrece reintento. El `finally` del router igual persiste y anota el uso.
- **A4. Pantalla vacía.** Título «¿Qué quieres recordar?» y la lista de comienzos. Con mensajes, el título visible es solo para lector de pantalla: «Asistente».
- **A5. Herramienta con fuentes.** `tool_end` trae `sources`. En memoria, `kind="memory"` y `node_id`. En web, `kind="web"` y `url` (`AssistantSourceDto`). La investigación web depende de `ASSISTANT_WEB_TOOLS`; este borrador no fija el flujo de esa herramienta porque no está en `TOOL_SPECS`. [[PENDIENTE: leer el agente de Claude y decir si las herramientas web son aparte de las nueve.]]
- **A6. Modo demo.** `status.provider` es `demo`. No hay llamada a Anthropic. El pie del compositor usa `describeModel` con ese status.

#### Flujos de excepción

| Código o señal | Cuándo | Texto |
|---|---|---|
| 401 | Gateway sin credencial | «Credenciales inválidas o ausentes.» |
| 404 | `conversation_id` que el almacén no tiene, en el POST | «Esa conversación ya no existe (el servicio se reinició). Empieza una nueva.» |
| 404 | El GET de conversación no la encuentra | «Conversación no encontrada.» |
| 409 | Segundo turno simultáneo del mismo id | «El asistente todavía está respondiendo el mensaje anterior de esta conversación.» |
| 413 | Mensaje que, ya en JSON, supera 10 MiB en el Gateway | «Cuerpo de la petición demasiado grande.» El DTO además corta el texto en 50 000 caracteres (422). |
| 422 | `message` vacío o de más de 50 000 caracteres | Validación de Pydantic (`min_length=1`, `max_length=50_000`). |
| 429 | Cupo del Gateway | «Demasiadas peticiones. Intenta de nuevo más tarde.» |
| 502 | Agents inalcanzable antes de abrir el stream | «No se pudo contactar al servicio 'agents'.» |
| Evento `error` dentro del stream | Excepción después de haber emitido eventos | «Ocurrió un error inesperado al generar la respuesta.» |
| Evento `error` del proxy | El stream se corta con `httpx.HTTPError` | «Se perdió la conexión con el servicio a mitad de la respuesta.» El HTTP ya salió 200. |
| Telegram, chat ocupado | El candado o `ConversationBusyError` | «Sigo respondiendo tu mensaje anterior. Espera un momento y vuelve a escribirme.» |
| Telegram, sin Gateway | `AssistantUnavailableError` | «No pude comunicarme con MindOS. Revisa que el stack esté en marcha e inténtalo otra vez.» |
| Telegram, sin texto útil | Mensaje sin texto | «Por ahora solo leo mensajes de texto.» |
| Telegram, no autorizado | `user_id` fuera de la lista | Aviso con el id numérico y la variable `TELEGRAM_ALLOWED_USER_IDS` |
| Telegram, respuesta vacía | No hubo texto ni error | «No obtuve respuesta del asistente. Inténtalo otra vez.» |

Crear una rutina desde el chat no es una ruta «solo humana» del Gateway: la herramienta corre dentro de Agents. La rutina nace pendiente. Activarla sí exige JWT (CU-05).

#### Reglas de negocio relacionadas

| Id provisional | Regla en el código | Dónde |
|---|---|---|
| RN-10 [[PENDIENTE: confirmar número con reglas-de-negocio.md]] | Un turno a la vez por conversación. | `_busy_conversations`; candado por `chat_id` en Telegram |
| RN-11 [[PENDIENTE: confirmar número con reglas-de-negocio.md]] | `save_memory` no se usa por iniciativa del modelo, según el texto que se le da. | `TOOL_SPECS`, descripción de `save_memory` |
| RN-12 [[PENDIENTE: confirmar número con reglas-de-negocio.md]] | Guardar no borra ni sobrescribe: versión nueva o enlace de duplicado. | Descripción de `save_memory`; ingest de CU-01 |
| RN-13 [[PENDIENTE: confirmar número con reglas-de-negocio.md]] | La lista de herramientas es fija durante la conversación. | Comentario de `toolbox.py` |
| RN-06 [[PENDIENTE: confirmar número con reglas-de-negocio.md]] | Telegram y la consola entran por el Gateway, con API key el bot y con JWT la consola. | `telegram/src/main.py`; `api-client.ts` |

[[PENDIENTE: ¿qué cambiarías de esta decisión? El 409 y el candado de Telegram resuelven lo mismo en dos capas.]]

### 2. Historias de usuario

| Id | Historia | Criterios de aceptación |
|---|---|---|
| HU-03.1 | Como dueño, quiero preguntar en `/assistant` y ver la respuesta llegar por partes, para no esperar un bloque cerrado. | Al enviar, el POST usa `text/event-stream`. El primer evento trae `conversation_id`. El texto crece con eventos `text`. |
| HU-03.2 | Como dueño, quiero ver qué herramienta se usó y de qué nodo salió, para revisar la respuesta. | Durante la herramienta se ve su `label`. Al cerrar, `summary` y las fuentes con `node_id` o `url`. |
| HU-03.3 | Como dueño, quiero seguir en la misma conversación al recargar, para no repetir el contexto. | El id está en `sessionStorage`. El GET devuelve `messages` con rol `user` o `assistant`. |
| HU-03.4 | Como dueño, quiero empezar de cero, para cambiar de tema. | «Conversación nueva» borra el id local. El siguiente envío no manda `conversation_id`. |
| HU-03.5 | Como dueño, quiero lo mismo desde Telegram, para preguntar sin abrir la consola. | Un texto de un usuario autorizado recibe respuesta del mismo chat. `/nueva` olvida el id de ese chat. |
| HU-03.6 | Como dueño, quiero que un segundo mensaje no se mezcle con el que aún se responde. | El segundo POST recibe 409 con el detalle de mensaje anterior. En Telegram, el texto de «Sigo respondiendo…». |

[[PENDIENTE: prioridad entre consola y Telegram para la demo del curso.]]

[[PENDIENTE: ¿qué cambiarías de esta decisión? Tratar «anota esto» como CU-01 y dejar CU-03 solo para preguntas.]]

### 3. Pruebas de aceptación

| Id | Dado | Cuando | Entonces |
|---|---|---|---|
| PA-03.1 | Sesión válida y compositor con «Resume lo que sé sobre reportes» | El dueño envía | Stream con evento `conversation` y, al menos, texto o un `error` de cierre. El id queda en `sessionStorage` |
| PA-03.2 | El modelo llama `search_memory` | Llegan `tool_start` y `tool_end` | La interfaz muestra «Buscando en tu memoria» y luego el resumen. Si hay fragmentos, las fuentes traen `node_id` |
| PA-03.3 | Una conversación ya guardada | Se recarga `/assistant` | El GET 200 pinta los mensajes del transcript |
| PA-03.4 | Un `conversation_id` que el almacén no tiene | POST `/chat` | HTTP 404 y el detalle de conversación que ya no existe |
| PA-03.5 | Un turno de ese id aún no termina | Otro POST con el mismo id | HTTP 409 y el detalle del mensaje anterior |
| PA-03.6 | `message` de longitud 0 | POST `/chat` | HTTP 422 |
| PA-03.7 | Agents caído | La consola envía | HTTP 502, «No se pudo contactar al servicio 'agents'.» |
| PA-03.8 | El stream ya empezó y Agents corta | El proxy pierde la lectura | El cuerpo incluye el evento `error` con «Se perdió la conexión con el servicio a mitad de la respuesta.» |
| PA-03.9 | Usuario de Telegram autorizado | Escribe una pregunta | El bot contesta con el texto y, si hubo fuentes, el bloque de fuentes |
| PA-03.10 | El mismo chat con una respuesta en curso | Llega otro texto | «Sigo respondiendo tu mensaje anterior. Espera un momento y vuelve a escribirme.» |
| PA-03.11 | Sin `ANTHROPIC` efectivo | `GET /assistant/status` | `provider` = `demo` y `model` = el nombre del agente demo |

[[PENDIENTE: ¿qué cambiarías de esta decisión? PA-03.2 depende de que el modelo elija la herramienta. Hace falta un guion de demo que no deje esa elección al azar, o usar el modo demo si ya trae un guion. El borrador no afirma el texto del modo demo porque no se leyó el guion completo.]]

### 4. Diseño de la GUI

Ruta `/assistant`, ítem de menú «Asistente». Ancho del hilo: 62 rem; el compositor vive en 44 rem.

| Elemento | Comportamiento |
|---|---|
| Título vacío | «¿Qué quieres recordar?» Descripción: pregunta, conectar ideas o dictar una nota, y que cada respuesta muestra de qué parte de la memoria salió |
| Comienzos | Cinco botones que rellenan el compositor y dejan el foco al final. No envían |
| Compositor | Placeholder «Pregunta a tu memoria o dicta una nota». «Enviar». «Detener» aborta |
| «Conversación nueva» | Visible cuando ya hay turnos. Deshabilitado mientras hay stream |
| Turno | Pregunta, respuesta, pensamiento si llegó `thinking`, herramientas con estado running / ok / error |
| Reintento | En el último turno, si el estado local es `error` o `stopped` y ya no hay stream |
| Pie | `describeModel(assistantStatus)` |
| Error de status | `ErrorNotice` arriba del compositor |

[[PENDIENTE: wireframe o captura de Jennifer]]

[[PENDIENTE: ¿qué cambiarías de esta decisión? No hay una ruta de lista de conversaciones: solo la última en `sessionStorage`.]]

### 5. Diseño de los datos

| DTO o tabla | Qué guarda este caso | Restricción |
|---|---|---|
| `AssistantChatRequest` | `message`, `conversation_id` opcional | mensaje 1–50 000 |
| `AssistantStatusResponse` | `provider` `anthropic` \| `demo`, `model`, `tools` | — |
| `AssistantConversationResponse` | `conversation_id`, `started_at`, `messages` | rol `user` \| `assistant` |
| `AssistantTranscriptMessage` | `text`, `tools`, `stop_reason` | — |
| `AssistantToolUseDto` | `id`, `name`, `ok`, `summary`, `sources` | — |
| `AssistantSourceDto` | `kind` `memory` \| `web`, `title`, `node_id`, `url`, `object_type`, `score` | — |
| `agent_conversations` | `id` varchar(36), `started_at_label`, `messages` jsonb, `transcript` jsonb, `created_at`, `updated_at` | Migración `agents/alembic/versions/0001_agent_tables.py` |
| `agent_usage_turns` | turno: `ok`, `duration_seconds`, `tools`, tokens, y desde la migración `0002` `routine_id` y `run_id` nulos en el chat | Un turno de chat deja esos dos nulos |

`save_memory` escribe con el DTO de ingest de CU-01 y `source.kind = "agent"`. No es una columna nueva.

Las aprobaciones de CU-04 no las crea este chat: las crea el ejecutor de capacidades con `requires_approval`. [[PENDIENTE: confirmar si el asistente personal puede llegar a ese ejecutor o solo a `TOOL_SPECS`.]]

[[PENDIENTE: ¿qué cambiarías de esta decisión? El transcript y el historial de Claude se guardan los dos (`messages` y `transcript`).]]

## Referencias

- Cockburn, Alistair. *Writing Effective Use Cases*.
- Wiegers, Karl y Beatty, Joy. *Software Requirements*.
- [[PENDIENTE: página o edición del PDF del curso]]
- Archivos del repositorio: `agents/src/api/assistant_router.py`; `agents/src/application/assistant/toolbox.py`; `agents/src/main.py`; `agents/src/config.py`; `schemas/mindos_schemas/api/v1/assistant_dto.py`; `gateway/src/main.py`; `dashboard/src/app/(dashboard)/assistant/page.tsx`; `dashboard/src/components/assistant/Composer.tsx`; `telegram/src/main.py`; `telegram/src/application/services/conversation_service.py`; `agents/alembic/versions/0001_agent_tables.py`; `agents/alembic/versions/0002_usage_routine.py`; `dashboard/src/content/diagrams/inteligencia-artificial.ts` (ids 8.1, 8.4 y 8.5).

## Uso de IA

| Pregunta | Respuesta |
|---|---|
| ¿Qué herramienta se usó? | [[PENDIENTE: herramienta y modelo]] |
| ¿Para qué? | Generar la estructura y un primer borrador a partir del código y la documentación del repositorio. |
| ¿Qué cambió el equipo? | [[PENDIENTE: qué partes reescribiste, qué estaba mal o faltaba, qué decidiste distinto]] |
| ¿Quién lo revisó? | [[PENDIENTE: responsable]] lo reescribió; [[PENDIENTE: otra persona]] lo revisó. |
| ¿Qué partes son 100 % del equipo? | [[PENDIENTE]] |
