# Especificación de requerimientos de software

> **Borrador generado con IA — pendiente de revisión y reescritura por el equipo.**
> Este archivo es un punto de partida. Antes de entregarlo, la persona responsable lo revisa contra
> el sistema, lo reescribe con sus palabras, completa los `[[PENDIENTE: …]]` y borra este aviso.

| Campo | Valor |
|---|---|
| Proyecto | MindOS |
| Disciplina | Requerimientos |
| Responsable | Aldo |
| Revisó | [[PENDIENTE]] |

## Carátula de versiones

| Versión | Fecha | Autor | Descripción del cambio |
|---|---|---|---|
| 0.1 | [[PENDIENTE: fecha]] | Borrador con IA | Estructura inicial y primer contenido a partir del repositorio. |
| 1.0 | [[PENDIENTE]] | [[PENDIENTE]] | [[PENDIENTE: qué reescribiste, corregiste o agregaste]] |

## Contenido

Formato reducido de IEEE 830: solo las secciones para las que el repositorio tiene información. Los requerimientos funcionales están numerados. Los no funcionales usan la taxonomía extendida de Sommerville y cada uno dice cómo se comprueba.

La prioridad Alta, Media o Baja es una propuesta de este borrador según el lugar que el plan le da a la función. No es una votación del equipo.

[[PENDIENTE: confirma o cambia la prioridad de cada RF. Si el curso pide MoSCoW también en el SRS, alinea esta columna con el backlog.]]

### 1. Propósito

Esta especificación describe lo que MindOS hace hoy, para que el equipo de Análisis y Diseño de Sistemas pueda revisar, reescribir y defender los requerimientos contra el código. El lector es el equipo y quien evalúe la materia.

MindOS es un sistema de memoria personal: captura notas, las guarda como objetos cognitivos versionados con procedencia, detecta contradicciones y ofrece un asistente con herramientas sobre esa memoria (`plan/README.md`, `plan/09-agente-y-consola.md`).

### 2. Alcance

El software comprende los servicios del monorepo: `memory/`, `agents/`, `gateway/`, `comms/`, `whatsapp/`, `telegram/`, `mcp_server/` y la consola `dashboard/`. El Gateway es el único ingreso autenticado hacia memory, agents, comms, approvals, thinking, cognitive y mcp (`gateway/src/config.py`).

Queda fuera de esta especificación lo que el plan no ha construido: multiusuario, canal de correo, conectores MCP externos de calendario o correo (`F8-T9`), la fase 5 de automatización y el cierre de producción del checklist `plan/README.md` §5. El detalle de límites está en la visión del producto.

Nombre del producto: MindOS. El plan también lo llama sistema operativo de conocimiento.

### 3. Definiciones

| Término | Significado en este repositorio |
|---|---|
| Objeto cognitivo | Nodo de conocimiento con tipo (`ObjectType`), versiones y, si se envía, procedencia. Tipos en `schemas/mindos_schemas/domain/object_type.py`. |
| Versión | Cada ingesta sobre el mismo `node_id` añade una versión. La vigente es la de mayor número. |
| Tombstone | Marca `tombstoned_at` en la versión vigente. Archiva sin borrar (`memory/src/main.py`). |
| Procedencia | `source` de la captura: URI, referencia al blob y metadatos (`memory_dto.py`). |
| Deduplicación | Si el vecino activo más cercano tiene similitud coseno de al menos 0,92, se trata como casi-duplicado (`memory/src/config.py`). |
| GraphRAG | Contexto armado con similitud, importancia, recencia, confianza y expansión por el grafo (`memory/src/config.py`). |
| Thinking Graph | Episodios y pasos de razonamiento. `/explain` recorre esa traza. |
| Aprobación | Pausa de una capacidad con `requires_approval` hasta que una persona resuelve (`agents/src/domain/executor/capability_executor.py`). |
| Rutina | Tarea con cron de cinco campos. Estados: `pending_activation`, `active`, `paused`, `archived` (`schemas/mindos_schemas/api/v1/routine_dto.py`). |
| Clave de servicio | Cabecera `X-Api-Key` igual a `MINDOS_API_KEY`. Identidad `service` en el Gateway. |
| JWT | Token Bearer HS256, caducidad por defecto 1440 minutos, emitido en `POST /api/v1/auth/login`. |

### 4. Descripción general

#### 4.1 Perspectiva

MindOS es un sistema nuevo, autoalojado, de varios procesos. Por delante, Traefik publica 80 y 443 (`infra/docker-compose.yml`). El Gateway autentica y reenvía. Detrás están PostgreSQL 16 con pgvector, Redis, Ollama en el host y, para el asistente, la API de Claude. El contexto C4 está en [`/diagrams?d=3.1`](/diagrams?d=3.1).

#### 4.2 Funciones

Capturar por varios canales; versionar y archivar; deduplicar; enlazar; detectar contradicciones entre hechos e hipótesis; buscar y armar contexto con citas; responder las siete preguntas; explicar un nodo; conversar con el asistente; investigar en la web; programar rutinas con control humano; exponer la memoria por MCP; mostrar grafo, tiempo y estadísticas en la consola.

#### 4.3 Usuarios

Una persona (el dueño) y clientes máquina: el puente de WhatsApp, el canal de Telegram, el servidor MCP y el planificador de rutinas. No hay roles de negocio adicionales. La diferencia entre persona y clave de servicio está en [`/diagrams?d=7.7`](/diagrams?d=7.7).

#### 4.4 Restricciones

- Python 3.12 o superior en los servicios; `uuid.uuid7()` para los identificadores (`plan/README.md`).
- La consola es Next.js y habla solo con el Gateway.
- Mono-usuario en la versión 1.
- El asistente conversacional depende de la API de Claude. Ollama no sustituye ese bucle de herramientas (`agents/src/main.py`).
- Hardware previsto en el plan para el servidor: 16 GB de RAM, un modelo de unos 8B (`plan/README.md` §2). Los `mem_limit` del compose están en los RNF de espacio.

#### 4.5 Supuestos

[[PENDIENTE: el equipo escribe los supuestos que no están en el código. Por ejemplo: que el dueño acepta enviar a Anthropic los fragmentos que el asistente lee; que habrá un Ollama accesible para los embeddings; que la demo de la materia corre en una máquina concreta.]]

### 5. Requerimientos específicos

#### 5.1 Requerimientos funcionales

| ID | Requerimiento | Prioridad | Fuente |
|---|---|---|---|
| RF-01 | El sistema autentica a la persona en `POST /api/v1/auth/login` con el usuario `MINDOS_ADMIN_USERNAME` y el hash Argon2id. Si el hash está vacío o no coincide, responde 401. Si coincide, emite un JWT HS256 con caducidad `JWT_EXPIRY_MINUTES` (1440). | Alta | `gateway/src/main.py`, `gateway/src/application/services/security.py`, `gateway/src/config.py` |
| RF-02 | Toda ruta `/api/v1/{servicio}/…` exige clave de API de servicio o JWT. Sin una credencial válida responde 401. `/health` del Gateway no exige credencial. | Alta | `gateway/src/main.py` |
| RF-03 | Con la identidad `service`, el Gateway responde 403 al resolver una aprobación (`POST …/approvals/{id}/resolve`), al crear una rutina (`POST …/agents/routines`) y al activarla (`POST …/agents/routines/{id}/activate`). Con JWT esas rutas siguen. | Alta | `gateway/src/main.py` (`_HUMAN_ONLY_ROUTES`) |
| RF-04 | La ingesta `POST /api/v1/memory/ingest` crea o versiona un objeto cognitivo, guarda el embedding y escribe el evento en el `event_log`. La primera versión publica `knowledge.created`; las siguientes, `knowledge.updated`. | Alta | `memory/src/main.py` |
| RF-05 | Si la captura trae `source`, la ingesta guarda esa procedencia y la asocia a la versión. | Alta | `memory/src/main.py`, `schemas/mindos_schemas/api/v1/memory_dto.py` |
| RF-06 | Sin `node_id` y con `on_duplicate` distinto de `force_new`, si el vecino más cercano sigue activo y su similitud es mayor o igual que `DEDUP_SIMILARITY_THRESHOLD` (0,92), hay casi-duplicado. `link` (el valor por defecto) crea otro nodo y la relación `DUPLICATE_OF`. `new_version` añade una versión al nodo existente. `force_new` no deduplica. | Alta | `memory/src/main.py`, `memory/src/config.py`, `memory_dto.py` |
| RF-07 | Archivar (`POST /api/v1/memory/node/{id}/archive`) marca `tombstoned_at` en la versión vigente y la oculta de las lecturas por defecto. Restaurar quita la marca. No hay borrado físico del nodo. | Alta | `memory/src/main.py` |
| RF-08 | Cerrar una relación escribe `valid_to`. No borra la fila. Las caminatas del grafo usan las relaciones con `valid_to` nulo. | Media | `memory/src/infrastructure/database/repositories.py` |
| RF-09 | Si el objeto ingerido es `fact` o `hypothesis`, el sistema lo compara con hasta `CONTRADICTION_TOP_K` vecinos (5). Solo sigue con candidatos del mismo par de tipos y similitud de al menos 0,65. Crea `CONTRADICTS` solo si el LLM confirma. Si el LLM falla o responde mal, no crea la arista. | Alta | `memory/src/application/services/contradiction_detector.py`, `memory/src/config.py` |
| RF-10 | La búsqueda semántica (`POST /api/v1/memory/search`) embebe la consulta, excluye archivados salvo `include_archived`, y por defecto pide 3 resultados. Pide de más al índice (hasta 4 veces el límite, con techo de 50) porque el almacén vectorial no conoce el archivado. | Alta | `memory/src/main.py` |
| RF-11 | El contexto para el agente pondera similitud 0,50, importancia 0,20, recencia 0,15 y confianza 0,15. La vida media de recencia es 30 días. La expansión por grafo descuenta la similitud heredada con 0,70. | Alta | `memory/src/config.py` |
| RF-12 | La API cognitiva responde las siete preguntas: qué se pensaba en una fecha (`/cognitive/past-thinking`), ideas similares (`/similar`), decisiones (`/decisions`), qué respalda una recomendación (`/support`), contradicciones ya registradas (`/contradictions`), patrones (`/patterns`) y cómo se llegó a un nodo (`/thinking/explain`, también como herramienta `mindos_explain`). | Alta | `memory/src/api/cognitive_router.py`, `mcp_server/README.md`, `plan/diagnostico-inicial.md` §2.5 |
| RF-13 | `GET /cognitive/patterns` cuenta, sobre las últimas versiones pedidas (límite por defecto 500), cuántos nodos hay de cada tipo en cada mes y cuál es el tipo más frecuente. No ejecuta un agente de reflexión. | Media | `memory/src/application/services/cognitive_queries.py` |
| RF-14 | Registrar una decisión crea un objeto `decision` con `on_duplicate=force_new` y relaciones `EVIDENCES` hacia las evidencias indicadas. | Alta | `memory/src/api/cognitive_router.py` |
| RF-15 | `GET /api/v1/memory/timetravel` reconstruye el conocimiento vigente en una fecha. | Alta | `memory/src/main.py` |
| RF-16 | Al ejecutar una meta, una capacidad con `requires_approval` no se despacha: se guarda una aprobación pendiente y el paso queda en `pending_approval`. Si la meta trae canal de respuesta, el aviso al canal es best-effort. | Alta | `agents/src/domain/executor/capability_executor.py` |
| RF-17 | Si el reviewer rechaza un paso, el grafo replanifica. Al llegar a `max_retries` (3 si el estado no trae otro valor), aborta con un mensaje y no sigue en bucle. | Media | `agents/src/domain/planner/agent_graph.py` |
| RF-18 | El asistente, con proveedor Anthropic, conversa en streaming (`POST /api/v1/agents/assistant/chat`). Tiene hasta `ASSISTANT_MAX_TOOL_ROUNDS` (10) rondas de herramientas y `ASSISTANT_MAX_TOKENS` (16000). Herramientas de memoria: `search_memory`, `save_memory`, `list_decisions`, `find_contradictions`, `recall_past_thinking`, `explain_knowledge`, `get_history`. No hay herramienta de borrar ni de archivar. | Alta | `agents/src/config.py`, `agents/src/application/assistant/toolbox.py`, `plan/08-asistente-personal-claude.md` |
| RF-19 | `save_memory` solo debe usarse cuando la persona lo pide o acepta una propuesta. El contenido de la web no se presenta como recuerdo. Al guardar algo de la web, el contenido incluye la URL. Tipos que el asistente puede asignar: el subconjunto `SAVEABLE_TYPES` de `toolbox.py`. | Alta | `agents/src/application/assistant/system_prompt.py`, `agents/src/application/assistant/toolbox.py` |
| RF-20 | Con `ASSISTANT_WEB_TOOLS` verdadero, el asistente puede usar las herramientas de servidor de Claude `web_search` y `web_fetch`. | Media | `plan/09-agente-y-consola.md`, `agents/src/config.py` |
| RF-21 | Sin proveedor Anthropic efectivo, el chat responde con el asistente de demostración, que sí busca en la memoria. | Media | `agents/src/main.py`, `plan/08-asistente-personal-claude.md` |
| RF-22 | Una rutina que crea el asistente nace en `pending_activation` y `created_by=assistant`. Una rutina creada por `POST /api/v1/agents/routines` nace `active` y `created_by=user`. El título admite de 1 a 120 caracteres y el prompt de 1 a 4000. El cron tiene cinco campos. | Alta | `routine_dto.py`, `agents/src/api/routines_router.py`, `agents/src/application/assistant/toolbox.py` |
| RF-23 | El planificador, cada 30 segundos si no se cambia `ROUTINES_TICK_SECONDS`, ejecuta solo rutinas `active` ya vencidas. Una rutina `pending_activation` no se ejecuta ni se pausa: hay que activarla. Una archivada no vuelve a activa, ni a pausa, ni se ejecuta. No existe borrado de rutinas. | Alta | `agents/src/main.py`, `agents/src/api/routines_router.py`, `agents/src/config.py` |
| RF-24 | WhatsApp (Baileys) convierte un mensaje con texto o medio en una captura hacia comms. Si el medio no se puede descargar, se conserva el texto que haya. | Media | `whatsapp/src/index.js` |
| RF-25 | Telegram reenvía al asistente el texto de los chats autorizados y devuelve la respuesta. Rechaza lo que no sea texto. `/nueva` cierra la conversación. | Media | `telegram/src/main.py`, `telegram/src/application/services/conversation_service.py` |
| RF-26 | El pipeline de ingesta, ante imagen, PDF o audio, extrae texto (Tesseract `spa+eng`, faster-whisper tamaño `small` por defecto) y guarda el blob según `STORAGE_TYPE`. | Media | `memory/src/config.py`, `plan/03-gateway-comunicacion.md` |
| RF-27 | El servidor MCP expone las cinco herramientas de `mcp_server/mindos_mcp/server.py`. En HTTP exige además `MCP_API_KEY`. `/health` de ese servidor no exige clave. La ingesta por MCP no hace el auto-enlazado ni la respuesta automática a preguntas del pipeline de comms. | Media | `mcp_server/README.md`, `docs/uml/src/comportamiento/casos-de-uso-captura.puml` |
| RF-28 | La consola permite, con sesión, capturar, buscar con citas, ver el grafo, la línea de tiempo con as-of, el visor de `/explain`, las siete preguntas, contradicciones, aprobaciones, el asistente, las rutinas y la portada de estadísticas. | Alta | `plan/04-interfaces.md`, `plan/07-runway-a-produccion.md`, `plan/09-agente-y-consola.md` |
| RF-29 | Cada petición del Gateway lleva `X-Correlation-Id`: reutiliza el de entrada si es un UUID y, si no, genera uno. Lo reenvía al servicio interno. | Media | `gateway/src/main.py` |
| RF-30 | La ingesta por el pipeline de comunicaciones deduplica, registra procedencia, auto-enlaza y, si el LLM clasifica el mensaje como pregunta, puede disparar un agente. | Media | `docs/uml/src/comportamiento/casos-de-uso-captura.puml`, `plan/03-gateway-comunicacion.md` |

Casos de uso de conjunto: [`/diagrams?d=1.1`](/diagrams?d=1.1). Flujo de embeddings, deduplicación y contradicción: [`/diagrams?d=8.12`](/diagrams?d=8.12).

[[PENDIENTE: ¿qué cambiarías de esta decisión? RF-13 entrega patrones como un conteo, mientras la visión habla de «patrones en mi forma de pensar». ¿Lo dejas como requerimiento vigente o lo marcas como parcial hasta la fase 5?]]

#### 5.2 Requerimientos no funcionales

Taxonomía extendida de Sommerville. «De producto» se divide en rendimiento, espacio, confiabilidad, seguridad, usabilidad y portabilidad. Siguen los organizacionales y los externos.

| ID | Clase | Requerimiento | Comprobación |
|---|---|---|---|
| RNF-01 | De producto, rendimiento | El Gateway admite hasta `RATE_LIMIT_REQUESTS` peticiones por `RATE_LIMIT_WINDOW_SECONDS` por dirección IP: 120 en 60 segundos. Incluye login y `/health`. Al pasarse, responde 429 con el detalle «Demasiadas peticiones. Intenta de nuevo más tarde.» | Enviar más de 120 peticiones en la ventana desde la misma IP y observar el 429. Prueba de referencia: `gateway/tests/test_gateway.py` (`test_rate_limit_blocks_after_exceeding_the_window`). Ver [`/diagrams?d=7.4`](/diagrams?d=7.4). |
| RNF-02 | De producto, rendimiento | El cliente HTTP del Gateway hacia los servicios espera como máximo 30 segundos. El streaming del asistente no pone tope de lectura entre eventos; el de conexión es 10 segundos. El healthcheck de cada servicio downstream usa 3 segundos. | Revisar `gateway/src/main.py` (`get_http_client`, `_new_stream_http_client`, `health`). [[PENDIENTE: tiempo máximo de un turno del asistente que el equipo considere aceptable; el código no lo fija]] |
| RNF-03 | De producto, espacio | El cuerpo de una petición que pasa por el proxy no supera `MAX_BODY_BYTES` (10 MiB). Si el `Content-Length` o la lectura pasan de ahí, responde 413. | Petición con cuerpo mayor a 10 MiB autenticada hacia un servicio; esperar 413 (`gateway/src/config.py`, `gateway/src/main.py`). |
| RNF-04 | De producto, espacio | Cada embedding tiene `EMBEDDING_DIM` 768, el tamaño de `nomic-embed-text`. | Comparar `memory/src/config.py` con la columna vectorial. Un modelo de otra dimensión no se puede mezclar sin cambiar ambos. |
| RNF-05 | De producto, espacio | El compose limita la memoria de los contenedores: Postgres 2g, Redis 512m, Memory 768m, Agents 768m, WhatsApp 384m, Comms, Gateway y MCP 256m cada uno, Traefik 128m. | `infra/docker-compose.yml`, claves `mem_limit`. En un `docker stats` durante la demo, ningún contenedor debe sostenerse por encima de su tope. |
| RNF-06 | De producto, confiabilidad | Si el limitador de peticiones lanza una excepción, el Gateway deja pasar la petición y escribe una advertencia. No convierte la caída de Redis en un 500 de todo el ingreso. | Simular un limitador que falle y comprobar que la ruta sigue. El comentario y el `except` están en `gateway/src/main.py`. |
| RNF-07 | De producto, confiabilidad | Si el LLM no confirma una contradicción o responde algo que no se puede leer, no se crea `CONTRADICTS`. | Caso de `contradiction_detector.py`: la excepción devuelve `contradicts: false`. Comprobar que un fallo del modelo no añade la arista. |
| RNF-08 | De producto, confiabilidad | Un fallo al ejecutar una rutina guarda la corrida en estado `error` y agenda la siguiente ocurrencia. No pasa la rutina a `paused`. Si no se puede calcular el cron, la siguiente hora es una hora después, para no relanzarla en cada tic. | `agents/src/application/assistant/routines.py`, funciones `_close` y `_next_after`. |
| RNF-09 | De producto, confiabilidad | El conocimiento y el `event_log` se confirman en Postgres antes de publicar al bus. Publicar el evento es best-effort. | Orden en `memory/src/main.py`: `commit` y después `publish_event`. [[PENDIENTE: prueba de caída de Redis justo después del commit que el equipo quiera mostrar]] |
| RNF-10 | De producto, seguridad | Contraseña solo como hash Argon2id. Un hash vacío no autentica. El JWT se firma con `JWT_SECRET` y el algoritmo `JWT_ALGORITHM` (HS256). La comparación de la clave de API es igualdad con `MINDOS_API_KEY`. | `gateway/src/application/services/security.py`. Login con hash vacío: 401. Token alterado: 401. Diagrama [`/diagrams?d=7.4`](/diagrams?d=7.4). |
| RNF-11 | De producto, seguridad | CORS solo admite los orígenes de `DASHBOARD_URL`, nunca `*`. `allow_credentials` es falso: la sesión va en `Authorization` o `X-Api-Key`, no en cookies. | `gateway/src/main.py`, `gateway/src/config.py`. Una petición desde un origen no listado no recibe el encabezado de acceso. |
| RNF-12 | De producto, seguridad | El transporte HTTP del MCP, además del Gateway, exige `X-Api-Key` igual a `MCP_API_KEY`. El modo stdio no añade otra clave: lo protege quien controla el proceso local. | `mcp_server/README.md`, `mcp_server/tests/test_auth_middleware.py`. |
| RNF-13 | De producto, usabilidad | El asistente responde en el idioma del mensaje y, por defecto, en español. Cita la memoria con el título entre comillas angulares y la web con título y dominio, sin esas comillas. | `agents/src/application/assistant/system_prompt.py`. [[PENDIENTE: prueba con una persona que no sea del equipo: ¿distingue un recuerdo de una página web?]] |
| RNF-14 | De producto, usabilidad | La consola agrupa la captura, la búsqueda, el grafo, el tiempo, el asistente y las rutinas detrás del Gateway. El plan fija el sistema visual en `dashboard/src/app/globals.css`. | Recorrer las vistas con sesión. El plan marca esa revisión hecha en navegador (`plan/07-runway-a-produccion.md`, Deploy Gate 4). [[PENDIENTE: Jennifer completa el criterio de la GUI en la especificación de casos de uso]] |
| RNF-15 | De producto, portabilidad | Los servicios Python declaran compatibilidad con 3.12 o superior. La persistencia prevista es PostgreSQL 16 con pgvector y Redis. Ollama se usa desde el host (`infra/docker-compose.yml`). La consola es una aplicación Next.js independiente. | Levantar el stack con el compose, o los servicios con uvicorn en local como describe `plan/04-interfaces.md`. [[PENDIENTE: anotar el sistema operativo de la demo]] |
| RNF-16 | Organizacional | `domain/` y `application/` no importan `infrastructure/`. Las dependencias externas entran por un puerto. Los contratos compartidos viven en `schemas/`. | Revisión de imports en un cambio que toque dominio o aplicación (`plan/README.md`, reglas 5 y 8). [[PENDIENTE: si van a automatizar esta comprobación o solo revisarla en el PR]] |
| RNF-17 | Organizacional | El sistema es de una sola persona. No hay alta de usuarios ni aislamiento de memorias ajenas. | Intentar un segundo usuario: el login solo compara contra `MINDOS_ADMIN_USERNAME`. No existe endpoint de registro (`gateway/src/main.py`). |
| RNF-18 | Organizacional | El código se integra con ruff, pytest y construcción de imágenes en GitHub Actions (`plan/README.md`). | El workflow existe. El plan deja pendiente confirmar que el CI remoto está verde (`plan/07-runway-a-produccion.md`). [[PENDIENTE: pegar el enlace de la corrida que van a mostrar]] |
| RNF-19 | Externo | El asistente y, con credencial, el planner dependen de la API de Anthropic y del modelo `claude-sonnet-5-5`. Lo que el turno envía (fragmentos recuperados, mensaje y respuesta) sale del servidor. El conocimiento almacenado no se copia entero a ese proveedor. | `plan/08-asistente-personal-claude.md`. Con `LLM_PROVIDER=ollama` o sin clave en modo `auto`, el chat no usa esa API. [[PENDIENTE: ¿el equipo acepta este costo de privacidad para la entrega?]] |
| RNF-20 | Externo | Los embeddings y la confirmación de contradicciones dependen de un Ollama alcanzable en `OLLAMA_URL`, salvo los proveedores `lexical` o `mock`, previstos para desarrollo y pruebas. | `memory/src/config.py`. Sin Ollama y con proveedor `ollama`, la ingesta no puede embeber. |
| RNF-21 | Externo | WhatsApp entra por Baileys, librería no oficial. La sesión vive en `WHATSAPP_AUTH_DIR`, fuera del repositorio. | `whatsapp/src/index.js`, `plan/03-gateway-comunicacion.md`. [[PENDIENTE: ¿documentan el riesgo de que el enlace deje de funcionar, o sustituyen el canal en la demo?]] |
| RNF-22 | Externo | Telegram depende de la Bot API y de un token que no se registra en los logs de httpx. Solo los identificadores listados conversan de verdad. | `telegram/src/main.py`. Lista vacía: el bot contesta el identificador y no el asistente. |

[[PENDIENTE: ¿qué cambiarías de esta decisión? RNF-06 prefiere disponibilidad a un límite estricto si Redis falla. Para una memoria personal de un solo usuario el plan lo defiende. ¿Lo mantendrías si el Gateway quedara en internet?]]

[[PENDIENTE: métricas de rendimiento que el código no trae y el curso podría pedir: latencia de búsqueda, latencia de ingesta, usuarios concurrentes. No inventar un número; medirlo o declarar que no hay objetivo.]]

## Referencias

- Sommerville, *Software Engineering*, capítulo 4 (requerimientos no funcionales y taxonomía extendida: de producto, organizacionales y externos).
- IEEE 830 (especificación de requerimientos de software; aquí, las secciones con información).
- Archivos del repositorio en los que se basa: `plan/README.md`, `plan/03-gateway-comunicacion.md`, `plan/04-interfaces.md`, `plan/05-automatizacion.md`, `plan/07-runway-a-produccion.md`, `plan/08-asistente-personal-claude.md`, `plan/09-agente-y-consola.md`, `plan/diagnostico-inicial.md`, `gateway/src/main.py`, `gateway/src/config.py`, `gateway/src/application/services/security.py`, `gateway/tests/test_gateway.py`, `memory/src/main.py`, `memory/src/config.py`, `memory/src/api/cognitive_router.py`, `memory/src/application/services/contradiction_detector.py`, `memory/src/application/services/cognitive_queries.py`, `memory/src/infrastructure/database/repositories.py`, `schemas/mindos_schemas/domain/object_type.py`, `schemas/mindos_schemas/api/v1/memory_dto.py`, `schemas/mindos_schemas/api/v1/routine_dto.py`, `agents/src/main.py`, `agents/src/config.py`, `agents/src/api/routines_router.py`, `agents/src/domain/executor/capability_executor.py`, `agents/src/domain/planner/agent_graph.py`, `agents/src/application/assistant/toolbox.py`, `agents/src/application/assistant/system_prompt.py`, `agents/src/application/assistant/routines.py`, `whatsapp/src/index.js`, `telegram/src/main.py`, `telegram/src/application/services/conversation_service.py`, `mcp_server/README.md`, `mcp_server/mindos_mcp/server.py`, `infra/docker-compose.yml`, `docs/uml/src/comportamiento/casos-de-uso-captura.puml`.
- Diagramas existentes: [`/diagrams?d=1.1`](/diagrams?d=1.1), [`/diagrams?d=3.1`](/diagrams?d=3.1), [`/diagrams?d=7.4`](/diagrams?d=7.4), [`/diagrams?d=7.7`](/diagrams?d=7.7), [`/diagrams?d=8.12`](/diagrams?d=8.12).

## Uso de IA

| Pregunta | Respuesta |
|---|---|
| ¿Qué herramienta se usó? | [[PENDIENTE: herramienta y modelo]] |
| ¿Para qué? | Generar la estructura y un primer borrador a partir del código y la documentación del repositorio. |
| ¿Qué cambió el equipo? | [[PENDIENTE: qué partes reescribiste, qué estaba mal o faltaba, qué decidiste distinto]] |
| ¿Quién lo revisó? | [[PENDIENTE: responsable]] lo reescribió; [[PENDIENTE: otra persona]] lo revisó. |
| ¿Qué partes son 100 % del equipo? | [[PENDIENTE]] |
