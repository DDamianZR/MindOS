# Reglas de negocio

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

Formato detallado de Scott Ambler: identificador, nombre, descripción, ejemplo, fuente y reglas relacionadas. La fuente es el archivo del repositorio donde la regla está implementada o declarada. Una regla de negocio aquí es una restricción del producto, no una preferencia de código que se pueda cambiar sin cambiar lo que MindOS promete.

[[PENDIENTE: separa, con tus palabras, cuáles de estas reglas son del negocio (el dueño no quiere perder memoria) y cuáles son parámetros técnicos que el negocio no pidió (0,92, 120 peticiones, 30 segundos de tic). Si una es solo técnica, sácala de este artefacto y déjala en el SRS.]]

### RN-01 Nada de lo capturado se borra

| Campo | Contenido |
|---|---|
| Nombre | Conservación por versiones y por archivado |
| Descripción | Una captura nueva añade una versión. Archivar no elimina el nodo: escribe `tombstoned_at` en la versión vigente y la oculta de búsquedas y lecturas por defecto. Restaurar quita esa marca. El asistente no tiene herramienta para eliminar ni para archivar. |
| Ejemplo | El dueño archiva una nota que ya no quiere ver. Una búsqueda normal no la devuelve. Con `include_archived`, o tras `POST /api/v1/memory/node/{id}/restore`, vuelve a estar visible. Las versiones anteriores siguen en el historial. |
| Fuente | `plan/README.md` (regla 6); `memory/src/main.py` (`_set_node_tombstone`, `archive_node`, `restore_node`); `agents/src/application/assistant/system_prompt.py` |
| Relacionadas | RN-02, RN-03, RN-12 |

### RN-02 Una relación se cierra, no se borra la fila

| Campo | Contenido |
|---|---|
| Nombre | Vigencia de las relaciones |
| Descripción | Dar de baja una relación asigna `valid_to`. La fila permanece. El recorrido del grafo solo sigue relaciones con `valid_to` nulo. |
| Ejemplo | Se retira un `SUPPORTS` entre una idea y una nota. La consulta recursiva ya no la cruza. El registro con su `valid_from` y su `valid_to` sigue en la tabla `relations`. |
| Fuente | `memory/src/infrastructure/database/repositories.py` (`delete_relation`, `query_relations_recursive`) |
| Relacionadas | RN-01 |

### RN-03 Casi-duplicado a partir de similitud 0,92

| Campo | Contenido |
|---|---|
| Nombre | Deduplicación de capturas nuevas |
| Descripción | Solo corre si no viene `node_id` y `on_duplicate` no es `force_new`. Se mira el vecino más cercano. Si su similitud coseno es mayor o igual que `DEDUP_SIMILARITY_THRESHOLD` (0,92) y el nodo sigue activo, es un casi-duplicado. El valor por defecto de `on_duplicate` es `link`: nace otro nodo unido por `DUPLICATE_OF`. `new_version` añade una versión al nodo encontrado. Un nodo archivado no cuenta como candidato. |
| Ejemplo | La misma nota reenviada por WhatsApp, con un cambio de mayúsculas, mide cerca de 0,99 y queda enlazada como duplicado. Una paráfrasis con otras palabras midió cerca de 0,81 con `nomic-embed-text` y no se trata como duplicado: el plan dejó ese caso fuera de esta regla. |
| Fuente | `memory/src/config.py`; `memory/src/main.py`; `schemas/mindos_schemas/api/v1/memory_dto.py`; `plan/NOTAS.md` (entrada F1-T5, 2026-07-21) |
| Relacionadas | RN-04, RN-05 |

[[PENDIENTE: ¿qué cambiarías de esta decisión? El umbral está calibrado para reenvíos casi literales, no para «lo mismo dicho de otra forma». ¿El dueño esperaría que eso también se uniera?]]

### RN-04 Una decisión no se fusiona por parecido

| Campo | Contenido |
|---|---|
| Nombre | Las decisiones ignoran la deduplicación |
| Descripción | Al registrar una decisión, la ingesta usa `on_duplicate=force_new`. Dos decisiones parecidas siguen siendo dos eventos. |
| Ejemplo | El dueño registra otra vez «usar Postgres». Aunque el texto se parezca a una decisión anterior, nace un nodo distinto. |
| Fuente | `memory/src/api/cognitive_router.py` |
| Relacionadas | RN-03 |

### RN-05 La contradicción solo aplica a hechos e hipótesis

| Campo | Contenido |
|---|---|
| Nombre | Tipos comparables |
| Descripción | El chequeo al ingerir, y el filtro de candidatos, solo consideran `fact` y `hypothesis`. Una nota, una idea o una decisión no generan `CONTRADICTS` por este mecanismo. |
| Ejemplo | Se ingiere el hecho «la entrega es el viernes» y la hipótesis «la entrega es el lunes». El par puede llegar al LLM. La misma frase guardada como `note` no dispara el chequeo. |
| Fuente | `memory/src/application/services/contradiction_detector.py` (`CONTRADICTABLE_TYPES`); `memory/src/main.py` |
| Relacionadas | RN-06 |

### RN-06 Dos filtros antes de marcar una contradicción

| Campo | Contenido |
|---|---|
| Nombre | Similitud mínima y confirmación del modelo |
| Descripción | El candidato tiene que alcanzar `CONTRADICTION_SIMILARITY_THRESHOLD` (0,65) y estar entre los `CONTRADICTION_TOP_K` (5) vecinos, sin contarse a sí mismo. Después el LLM debe responder que no pueden ser ambas ciertas. Si el modelo no responde o el JSON no sirve, no se crea la arista. La similitud sola no basta: el propio servicio anota que un mismo tema, haya o no contradicción, cae a menudo entre 0,77 y 0,90. |
| Ejemplo | Dos hechos del mismo proyecto, compatibles, superan 0,65. El LLM dice que no se niegan. No aparece `CONTRADICTS`. Dos fechas opuestas, con el mismo umbral y un sí del modelo, sí crean la arista, con `rationale` y `confidence` en los metadatos. |
| Fuente | `memory/src/application/services/contradiction_detector.py`; `memory/src/config.py` |
| Relacionadas | RN-05 |

### RN-07 Lo sensible espera a una persona

| Campo | Contenido |
|---|---|
| Nombre | Aprobación de capacidades |
| Descripción | Si la capacidad del paso tiene `requires_approval`, el ejecutor no llama al destino. Crea una aprobación pendiente y devuelve estado `pending_approval`. La resolución posterior sí despacha, y solo si la persona aprobó. |
| Ejemplo | Un paso usa una capacidad marcada como sensible. El episodio se detiene. En la consola, o por el canal de origen, el dueño aprueba. Hasta ese momento no hay llamada HTTP al servicio de esa capacidad. |
| Fuente | `agents/src/domain/executor/capability_executor.py`; `agents/src/api/approvals_router.py` |
| Relacionadas | RN-08, RN-11 |

### RN-08 La clave de servicio no sustituye a la persona

| Campo | Contenido |
|---|---|
| Nombre | Acciones solo con sesión humana |
| Descripción | Resolver una aprobación, crear una rutina por la API y activar una rutina exigen un JWT. La clave de API de servicio recibe 403. Crear por esa ruta nace ya activa: si la clave pudiera hacerlo, se saltaría la activación. El resto de lecturas, incluida consultar una aprobación, sigue permitido a la clave. |
| Ejemplo | WhatsApp, Telegram o un cliente MCP llaman con `X-Api-Key`. Pueden ingestar o buscar. No pueden `POST /api/v1/approvals/{id}/resolve` ni `POST /api/v1/agents/routines`. |
| Fuente | `gateway/src/main.py` (`_HUMAN_ONLY_ROUTES`); `gateway/tests/test_human_only.py`; `plan/09-agente-y-consola.md` (F8-T11 y F8-T15) |
| Relacionadas | RN-07, RN-09, RN-10 |

### RN-09 Lo que propone el asistente no corre solo

| Campo | Contenido |
|---|---|
| Nombre | Rutina pendiente de activación |
| Descripción | `create_routine` del asistente guarda la rutina en `pending_activation`, con `created_by=assistant`. El planificador solo toma estado `active`. Ejecutar ahora una pendiente responde 409: «Activa la rutina para que pueda ejecutarse.» Pausarla también responde 409. |
| Ejemplo | En el chat, el dueño acepta un resumen cada lunes a las 9:00. La herramienta crea la rutina y le dice que hay que activarla en Agentes → Rutinas. Hasta ese clic, el tic de los 30 segundos no la lanza. |
| Fuente | `agents/src/application/assistant/toolbox.py`; `schemas/mindos_schemas/api/v1/routine_dto.py`; `agents/src/api/routines_router.py`; `agents/src/main.py` |
| Relacionadas | RN-08, RN-10, RN-13 |

### RN-10 Lo que la persona crea por la API nace activo

| Campo | Contenido |
|---|---|
| Nombre | Alta directa de una rutina |
| Descripción | `POST /api/v1/agents/routines`, que ya pasó el filtro de sesión humana, guarda `status=active` y `created_by=user`. |
| Ejemplo | Desde la consola, el dueño escribe título, prompt y cron. La rutina queda activa y el planificador podrá tomarla cuando llegue `next_run_at`. |
| Fuente | `agents/src/api/routines_router.py` |
| Relacionadas | RN-08, RN-09 |

[[PENDIENTE: ¿qué cambiarías de esta decisión? Hay dos puertas distintas: el chat deja la rutina pendiente y el formulario la deja activa. ¿Las unificarías para que toda rutina, venga de donde venga, espere un segundo visto bueno?]]

### RN-11 El asistente no guarda por su cuenta ni presenta la web como memoria

| Campo | Contenido |
|---|---|
| Nombre | Cuándo se escribe en la memoria |
| Descripción | El prompt ordena guardar solo si la persona lo pide o acepta una propuesta. Un dato de la web se cita con título y dominio, nunca entre comillas angulares, y no se presenta como recuerdo. Si se guarda, el contenido incluye la URL. |
| Ejemplo | El asistente consulta un precio. Puede ofrecer guardarlo. No llama a `save_memory` en ese turno salvo que la persona haya pedido «anota» o haya aceptado. |
| Fuente | `agents/src/application/assistant/system_prompt.py`; `agents/src/application/assistant/toolbox.py` (`save_memory`) |
| Relacionadas | RN-01, RN-09 |

### RN-12 Una rutina no se elimina

| Campo | Contenido |
|---|---|
| Nombre | Archivo de rutinas |
| Descripción | Los estados llegan hasta `archived`. No hay operación de borrado. Una rutina archivada no se reactiva, no se pausa y no se ejecuta. |
| Ejemplo | El dueño archiva el resumen de los lunes. El listado puede seguir mostrándola como archivada. Un `POST …/activate` posterior responde 409. |
| Fuente | `schemas/mindos_schemas/api/v1/routine_dto.py`; `agents/src/api/routines_router.py` |
| Relacionadas | RN-01, RN-09 |

### RN-13 Solo corre lo activo y ya vencido

| Campo | Contenido |
|---|---|
| Nombre | Selección del planificador |
| Descripción | Cada tic (30 segundos por defecto) pide rutinas con estado `active` y `next_run_at` ya alcanzado. Una ejecución manual con la ruta `…/run` sí permite una rutina en pausa (`allow_paused`), y rechaza pendiente y archivada. Dos ejecuciones solapadas de la misma rutina no se admiten. |
| Ejemplo | Son las 9:01 y el cron era las 9:00. Si está activa, el turno arranca. Si el dueño la pausó, el tic no la toma; desde la consola todavía puede lanzar una corrida puntual. |
| Fuente | `agents/src/main.py`; `agents/src/config.py`; `agents/src/infrastructure/adapters/pg_routine_store.py`; `agents/src/application/assistant/routines.py`; `agents/src/api/routines_router.py` |
| Relacionadas | RN-09, RN-10, RN-14 |

### RN-14 El horario es un cron de cinco campos

| Campo | Contenido |
|---|---|
| Nombre | Expresión de programación |
| Descripción | Minuto, hora, día del mes, mes y día de la semana. Una expresión inválida no se guarda: la API responde 422 y la herramienta del asistente devuelve error sin escribir la rutina. La zona es IANA; si no se envía, se usa `ROUTINES_TIMEZONE` y, si esa está vacía, la zona del servidor. |
| Ejemplo | `0 9 * * 1` es «lunes a las 9:00». `mañana a las 9` no es un cron válido y no crea nada. |
| Fuente | `schemas/mindos_schemas/api/v1/routine_dto.py`; `agents/src/application/assistant/routines.py`; `agents/src/api/routines_router.py` |
| Relacionadas | RN-13 |

### RN-15 Un fallo de rutina no la apaga

| Campo | Contenido |
|---|---|
| Nombre | Error de una corrida |
| Descripción | Si el turno falla, la corrida queda en `error` y la rutina sigue activa. Se calcula la siguiente ocurrencia. Si el cron ya no da una hora futura, la siguiente cita es una hora después del cierre, para no repetirla en cada tic. |
| Ejemplo | A las 9:00 la API de Claude no responde. Queda una corrida con error y la rutina sigue programada para el lunes siguiente. |
| Fuente | `agents/src/application/assistant/routines.py` (`_close`, `_next_after`) |
| Relacionadas | RN-13 |

### RN-16 Hay una sola persona

| Campo | Contenido |
|---|---|
| Nombre | Mono-usuario |
| Descripción | El login compara contra un solo nombre y un solo hash. No hay registro de otras cuentas. La memoria no se parte por usuario. |
| Ejemplo | Dos compañeros no pueden tener sesiones distintas sobre memorias distintas en la misma instancia. Quien tenga la contraseña o la clave de servicio opera la única memoria. |
| Fuente | `gateway/src/main.py`; `gateway/src/config.py`; `plan/README.md` (decisión de auth) |
| Relacionadas | RN-08 |

[[PENDIENTE: ¿qué cambiarías de esta decisión? Para la materia el sistema lo usa el equipo entero. ¿La regla sigue siendo «una persona» o, en la demo, varios integrantes comparten la misma cuenta a propósito? Escríbelo sin convertirlo en multiusuario si el código no lo es.]]

### RN-17 El grafo de agentes no reintenta sin fin

| Campo | Contenido |
|---|---|
| Nombre | Tope de reintentos |
| Descripción | Cada rechazo o error de revisión suma un reintento. Al llegar a `max_retries` (3 si el estado no trae otro), el grafo termina con error y no vuelve a planificar ese ciclo. |
| Ejemplo | El reviewer rechaza tres veces el mismo paso. El episodio cierra con el mensaje de máximo de reintentos en lugar de alternar replan y ejecución. |
| Fuente | `agents/src/domain/planner/agent_graph.py` (`_retry_or_giveup`) |
| Relacionadas | RN-07 |

### RN-18 Telegram solo conversa con una lista, y solo en texto

| Campo | Contenido |
|---|---|
| Nombre | Canal de Telegram cerrado |
| Descripción | Sin `TELEGRAM_BOT_TOKEN` el proceso no arranca. Sin `TELEGRAM_ALLOWED_USER_IDS`, quien escribe recibe su identificador y no una conversación. Un mensaje que no es texto recibe «Por ahora solo leo mensajes de texto.» |
| Ejemplo | Un desconocido escribe al bot. Si su identificador no está en la lista, no llega al asistente. Una foto, tampoco. |
| Fuente | `telegram/src/main.py`; `telegram/src/application/services/conversation_service.py` |
| Relacionadas | RN-16, RN-11 |

[[PENDIENTE: ¿qué cambiarías de esta decisión? WhatsApp acepta imagen, audio y documento; Telegram no. ¿Es una regla que quieres defender o una limitación que vas a quitar?]]

## Referencias

- Scott Ambler, Detailed Business Rule Format (identificador, nombre, descripción, ejemplo, fuente y reglas relacionadas).
- Archivos del repositorio en los que se basa: `plan/README.md`, `plan/NOTAS.md`, `plan/09-agente-y-consola.md`, `memory/src/main.py`, `memory/src/config.py`, `memory/src/api/cognitive_router.py`, `memory/src/application/services/contradiction_detector.py`, `memory/src/infrastructure/database/repositories.py`, `schemas/mindos_schemas/api/v1/memory_dto.py`, `schemas/mindos_schemas/api/v1/routine_dto.py`, `gateway/src/main.py`, `gateway/src/config.py`, `gateway/tests/test_human_only.py`, `agents/src/domain/executor/capability_executor.py`, `agents/src/api/approvals_router.py`, `agents/src/api/routines_router.py`, `agents/src/main.py`, `agents/src/config.py`, `agents/src/application/assistant/toolbox.py`, `agents/src/application/assistant/system_prompt.py`, `agents/src/application/assistant/routines.py`, `agents/src/domain/planner/agent_graph.py`, `agents/src/infrastructure/adapters/pg_routine_store.py`, `telegram/src/main.py`, `telegram/src/application/services/conversation_service.py`.
- Diagramas existentes: [`/diagrams?d=7.7`](/diagrams?d=7.7), [`/diagrams?d=8.12`](/diagrams?d=8.12).

## Uso de IA

| Pregunta | Respuesta |
|---|---|
| ¿Qué herramienta se usó? | [[PENDIENTE: herramienta y modelo]] |
| ¿Para qué? | Generar la estructura y un primer borrador a partir del código y la documentación del repositorio. |
| ¿Qué cambió el equipo? | [[PENDIENTE: qué partes reescribiste, qué estaba mal o faltaba, qué decidiste distinto]] |
| ¿Quién lo revisó? | [[PENDIENTE: responsable]] lo reescribió; [[PENDIENTE: otra persona]] lo revisó. |
| ¿Qué partes son 100 % del equipo? | [[PENDIENTE]] |
