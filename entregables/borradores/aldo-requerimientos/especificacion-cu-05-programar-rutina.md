# Especificación de requerimientos — CU-05 Programar y activar una rutina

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

La rutina que propone el asistente no corre hasta que la persona la activa. Ese corte está en [diagrama human-in-the-loop](/diagrams?d=8.8) y en los estados del agente en [diagrama de estados de agentes](/diagrams?d=8.7). La pantalla no se redibuja aquí.

### 1. Texto de especificación

| Campo | Valor |
|---|---|
| Id | CU-05 |
| Nombre | Programar y activar una rutina |
| Actor primario | Dueño de MindOS |
| Actores secundarios | Gateway, Agents, asistente (cuando propone la rutina con `create_routine`), reloj del planificador dentro de Agents |
| Descripción | El dueño, o el asistente con su permiso posterior, deja una tarea recurrente: un texto que el asistente ejecutará según una expresión cron. Lo que crea el dueño en la API nace activo. Lo que crea el asistente nace pendiente y no corre hasta el POST de activación. |
| Precondiciones | JWT de sesión para crear por la API y para activar. El almacén de rutinas está disponible (Postgres si `AGENTS_STORE` así lo eligió, según el plan de la fase 9; el código de estados no depende de ese modo). |
| Disparador | El dueño envía «Nueva rutina» en `/routines`, o el asistente llama `create_routine` y después el dueño pulsa «Activar». |
| Postcondiciones (éxito, crear desde la consola) | Fila en `agent_routines` con `status="active"`, `created_by="user"`, cron de 5 campos ya normalizado, `schedule_description`, `timezone` y `next_run_at`. HTTP 201. |
| Postcondiciones (éxito, crear desde el asistente) | La misma fila con `status="pending_activation"` y `created_by="assistant"`. No entra a `list_due`. |
| Postcondiciones (éxito, activar) | `status="active"`. A partir del siguiente tic puede ejecutarse si `next_run_at` ya venció. |
| Postcondiciones (fallo) | Cron o zona inválidos: no hay fila y el HTTP es 422. Archivada: no vuelve a activa. |

#### Flujo básico — la persona la crea ya activa

1. El dueño abre `/routines`. Título «Rutinas», continuación «lo que el agente hace por ti cada cierto tiempo». Descripción: «Tareas que el agente ejecuta solo, a la hora que indiques. Las que propone el asistente no corren hasta que las actives.»
2. Pulsa «Nueva rutina». El formulario pide título, «Qué debe hacer» y «Cuándo».
3. Presets (`routines/page.tsx`): «Cada día a las 9:00» = `0 9 * * *`; «Cada lunes a las 9:00» = `0 9 * * 1`; «Cada domingo a las 20:00» = `0 20 * * 0`; «El día 1 de cada mes a las 9:00» = `0 9 1 * *`; «Personalizado» pide la expresión. Ayuda: «Cinco campos separados por espacios: minuto, hora, día del mes, mes y día de la semana. Por ejemplo, 30 18 * * 5.»
4. Validación en el navegador, antes del POST: título obligatorio y hasta 120; prompt obligatorio y hasta 4000; hay que elegir un preset; el cron personalizado debe traer 5 campos. Mensajes: «Escribe un título.», «El título admite hasta 120 caracteres.», «Escribe qué debe hacer el agente.», «Ese texto admite hasta 4000 caracteres.», «Elige cuándo debe correr.», «Escribe la expresión cron.», «Hacen falta cinco campos separados por espacios. Por ejemplo, 30 18 * * 5.»
5. `POST /api/v1/agents/routines` con `CreateRoutineRequest`: `title`, `prompt`, `schedule`, `timezone` (la consola manda la zona del navegador, o nulo).
6. El Gateway trata `POST agents` + `routines` como ruta solo humana. Con API key, **403**: «Esta acción la tiene que confirmar una persona con su sesión, no una clave de servicio.»
7. `register_routine` (`routines.py`) normaliza el cron. Si no hay 5 campos o `croniter` no lo acepta, `ScheduleError` y **422**: «La programación no es válida. Usa cinco campos: minuto, hora, día, mes y día de la semana.»
8. La zona es la pedida, o `ROUTINES_TIMEZONE`, o la zona local del servidor si ambas vienen vacías. Un nombre que `ZoneInfo` no conoce da **422**: «Esa zona horaria no es válida.»
9. La fila nace con `status="active"` y `created_by="user"` (`routines_router.py`). Se calcula `next_run_at` y una frase en español cuando el cron es de los que `describe_schedule` sabe decir; si no, la frase es «según la expresión cron {expresión}».
10. Respuesta **201** con `RoutineDto`, incluido `runs_per_month` (disparos en los 30 días siguientes; si el cálculo falla, nulo).
11. El planificador duerme `ROUTINES_TICK_SECONDS` (30) y llama `list_due`. Solo entran `status="active"` con `next_run_at` vencido (`pg_routine_store.py` y el almacén en memoria).
12. Cada ejecución abre una conversación nueva, manda `prompt` como un turno del asistente y guarda el texto en `agent_routine_runs`. El resultado no se escribe en el chat de la persona (comentario de `routines.py`).
13. Al cerrar, el estado de la ejecución es `ok` o `error`. Un fallo no pausa la rutina: se agenda la siguiente hora igual. Si no se puede calcular, se usa `finished_at` más una hora.

[[PENDIENTE: ¿qué cambiarías de esta decisión? Crear desde la consola salta la activación y nace `active`. Crear desde el asistente no. El comentario del Gateway dice que por eso el POST de alta es solo humano.]]

#### Flujo alterno — el asistente propone y la persona activa

1. Durante CU-03 el modelo llama `create_routine` con título, prompt y cron de 5 campos. La zona es opcional.
2. `register_routine` usa `status="pending_activation"` y `created_by="assistant"`.
3. Si el cron no sirve, la herramienta devuelve error al modelo con el texto de `ScheduleError` y el resumen «Programación no válida». No hay 422 HTTP: el fallo va dentro del turno.
4. La descripción que ve el modelo le pide decir que hay que activarla en Agentes → Rutinas.
5. En `/routines` esas filas van en el grupo pendiente. El botón es «Activar».
6. `POST /api/v1/agents/routines/{id}/activate`. También es ruta solo humana (403 con API key).
7. `_set_status(..., "active")`. Si ya estaba activa, no reescribe. La respuesta es el `RoutineDto` con `runs_per_month`.
8. Desde ahí el tic de 30 segundos puede tomarla, si la hora ya llegó.

#### Otros alternos que el código sí permite

| Acción | Ruta | Efecto | Rechazo |
|---|---|---|---|
| Pausar | `POST …/{id}/pause` | `paused`. El tic no la toma. «Ejecutar ahora» sí, porque el runner usa `allow_paused=True` solo en ese botón. | 409 si sigue `pending_activation`: «Activa la rutina antes de pausarla.» 409 si está archivada. |
| Archivar | `POST …/{id}/archive` | `archived`. La pantalla pregunta «¿Archivar esta rutina? Dejará de correr y no aparecerá en la lista.» | 409 al intentar otro estado distinto de `archived`: «Esta rutina está archivada.» No hay borrado de la fila (`RoutineDto`: nunca se borran, se archivan). |
| Ejecutar ahora | `POST …/{id}/run` | **202** `{"detail": "La rutina se está ejecutando.", "routine_id": …}` en segundo plano. | 404 «No encontramos esa rutina.» 409 «Esta rutina está archivada.» 409 «Activa la rutina para que pueda ejecutarse.» si está pendiente. 409 «Esta rutina ya se está ejecutando.» El índice único parcial `uq_agent_routine_runs_one_running` refuerza un solo `running` por rutina. |
| Ver corridas | `GET …/{id}/runs` | `RoutineRunDto`: `running`, `ok` o `error`, más tokens y costo si el registro de uso los tiene. | 404 si la rutina no existe. |

Pausar, archivar y ejecutar ahora **no** están en `_HUMAN_ONLY_ROUTES`. Una API key puede llamarlas. Crear y activar, no. [[PENDIENTE: ¿el equipo lo escribe como regla o lo marca como hueco a cerrar?]]

`runs_per_month` corta en 2000 disparos y extrapola. Una expresión ilegible devuelve nulo, no tumba el listado.

#### Flujos de excepción

| Código | Cuándo | Detalle |
|---|---|---|
| 401 | Sin credencial | «Credenciales inválidas o ausentes.» |
| 403 | API key en POST de alta o en `…/activate` | «Esta acción la tiene que confirmar una persona con su sesión, no una clave de servicio.» |
| 404 | Id que el almacén no tiene | «No encontramos esa rutina.» |
| 409 | Activar, pausar o correr una archivada; pausar una pendiente; correr una pendiente; correr una que ya tiene una ejecución `running` | Textos de la tabla de arriba, literales del router |
| 422 | Cron que no pasa `normalize_schedule`, o zona IANA desconocida | «La programación no es válida. Usa cinco campos: minuto, hora, día, mes y día de la semana.» o «Esa zona horaria no es válida.» |
| 422 | Título vacío o de más de 120; prompt vacío o de más de 4000 | Validación de `CreateRoutineRequest` |
| 413, 429, 502 | Las mismas reglas del Gateway | «Cuerpo de la petición demasiado grande.» / «Demasiadas peticiones…» / «No se pudo contactar al servicio 'agents'.» |

El formulario de la consola atrapa el error y lo pone junto al campo. No se inventan aquí otros textos: los de cliente son los citados en el paso 4.

#### Reglas de negocio relacionadas

| Id provisional | Regla en el código | Dónde |
|---|---|---|
| RN-19 [[PENDIENTE: confirmar número con reglas-de-negocio.md]] | Lo que crea la persona por esta API nace activo. Lo que crea el asistente nace pendiente. | `routines_router.py` frente a `_create_routine` |
| RN-20 [[PENDIENTE: confirmar número con reglas-de-negocio.md]] | Solo un JWT crea o activa. | `_HUMAN_ONLY_ROUTES` |
| RN-21 [[PENDIENTE: confirmar número con reglas-de-negocio.md]] | El planificador solo toma `active` vencidas. Una pendiente nunca corre, ni con «ejecutar ahora». Una en pausa corre solo con ese botón. | `_can_run`; `list_due` |
| RN-22 [[PENDIENTE: confirmar número con reglas-de-negocio.md]] | No se borra la rutina: se archiva, y de archivada no sale. | `_set_status`; comentario de `RoutineDto` |
| RN-23 [[PENDIENTE: confirmar número con reglas-de-negocio.md]] | Una sola ejecución `running` por rutina. | Índice `uq_agent_routine_runs_one_running` y el 409 del router |
| RN-24 [[PENDIENTE: confirmar número con reglas-de-negocio.md]] | Un fallo de ejecución no pausa la serie. | `RoutineRunner._close` |

[[PENDIENTE: ¿qué cambiarías de esta decisión? El tic es de 30 segundos y no hay en el código una meta de puntualidad. Si el curso pide un tiempo máximo de retraso, hay que inventarlo el equipo, no copiarlo de aquí.]]

### 2. Historias de usuario

| Id | Historia | Criterios de aceptación |
|---|---|---|
| HU-05.1 | Como dueño, quiero crear una rutina con un horario de la lista, para no escribir cron. | Al elegir «Cada lunes a las 9:00» y pulsar «Crear rutina», el POST lleva `0 9 * * 1`, la respuesta es 201 y `status` es `active`. |
| HU-05.2 | Como dueño, quiero escribir cinco campos cuando ninguno de los presets sirve. | Si no hay cinco campos, el formulario dice que hacen falta, y no hay POST. Si el servidor rechaza la expresión, el 422 trae el texto de los cinco campos. |
| HU-05.3 | Como dueño, quiero que lo que el asistente proponga no corra solo. | `created_by="assistant"` y `status="pending_activation"`. No aparece en `list_due`. «Ejecutar ahora» responde 409 pidiendo activarla. |
| HU-05.4 | Como dueño, quiero activar esa propuesta. | POST activate con JWT deja `active`. Con API key, 403. |
| HU-05.5 | Como dueño, quiero pausar, lanzar una vez y archivar, para controlar lo que ya está activo. | Pausar saca la rutina del tic. «Ejecutar ahora» en una pausada responde 202. Archivar pide confirmación y deja `archived`. |
| HU-05.6 | Como dueño, quiero leer qué pasó en cada corrida. | GET de runs lista estado `running`, `ok` o `error`, el texto de salida y, si hubo uso, duración, tokens y costo. |

[[PENDIENTE: ¿qué cambiarías de esta decisión? HU-05.1 deja la rutina activa sin un segundo clic. ¿El curso quiere el mismo human-in-the-loop para las dos formas de crear?]]

### 3. Pruebas de aceptación

| Id | Dado | Cuando | Entonces |
|---|---|---|---|
| PA-05.1 | JWT y el preset del lunes | El dueño crea con título y prompt válidos | HTTP 201, `status` `active`, `created_by` `user`, `schedule` `0 9 * * 1` |
| PA-05.2 | El formulario sin título | Se envía | No hay POST. El campo muestra «Escribe un título.» |
| PA-05.3 | Cron `* * *` (tres campos) | POST directo | HTTP 422 y «La programación no es válida. Usa cinco campos: minuto, hora, día, mes y día de la semana.» |
| PA-05.4 | `timezone` = `No/Existe` | POST de alta | HTTP 422, «Esa zona horaria no es válida.» |
| PA-05.5 | API key sin JWT | POST de alta o POST activate | HTTP 403 y el detalle de sesión de persona |
| PA-05.6 | El asistente creó una rutina | Se lista y se intenta run | `pending_activation`. El run responde 409, «Activa la rutina para que pueda ejecutarse.» |
| PA-05.7 | Esa pendiente y un JWT | POST activate | `status` `active` |
| PA-05.8 | Una activa archivada | POST activate o pause | HTTP 409, «Esta rutina está archivada.» |
| PA-05.9 | Una en pausa | POST run | HTTP 202 y el detalle «La rutina se está ejecutando.» |
| PA-05.10 | Ya hay una corrida `running` de esa rutina | Otro POST run | HTTP 409, «Esta rutina ya se está ejecutando.» |
| PA-05.11 | Un id desconocido | GET runs o POST pause | HTTP 404, «No encontramos esa rutina.» |
| PA-05.12 | Una activa cuyo `next_run_at` ya pasó | Pasa un tic de 30 s | `list_due` la incluye y aparece una fila en `agent_routine_runs` |

[[PENDIENTE: ¿qué cambiarías de esta decisión? PA-05.12 depende del reloj del proceso. En una entrega escrita basta con citar el tic; en una demo hay que esperar o forzar `next_run_at`.]]

### 4. Diseño de la GUI

Ruta `/routines`, menú Agentes. El formulario tiene id `nueva-rutina`.

| Elemento | Comportamiento |
|---|---|
| «Nueva rutina» | Abre o cierra el formulario. `aria-expanded` |
| «Título» | Obligatorio, `maxLength` 120, foco al abrir |
| «Qué debe hacer» | `textarea`, 4 filas, `maxLength` 4000 |
| «Cuándo» | Radios de los cinco presets |
| «Expresión cron» | Solo si el preset es «Personalizado». Fuente monoespaciada |
| «Crear rutina» / «Creando…» | Submit |
| Grupo pendiente | Botón «Activar» / «Activando…» y «Archivar» con la pregunta de confirmación |
| Grupo propio | Pausar, activar si está en pausa, ejecutar ahora, archivar. Textos «Pausando…», «Activando…», «Archivando…» |
| Vacío | «Todavía no hay rutinas.» y botón para abrir el formulario |
| Error de tarjeta | El mensaje del `ApiError` de esa rutina |
| Confirmación de archivo | «¿Archivar esta rutina? Dejará de correr y no aparecerá en la lista.» Más «Archivar» y cancelar |

La lista que arma el GET no filtra archivadas en el router (`list_routines` devuelve lo que el almacén liste). La frase de la confirmación dice que no aparecerá. [[PENDIENTE: Jennifer y Aldo contrastan esa frase con lo que el almacén devuelve hoy; si las archivadas siguen en el JSON, la frase de la interfaz promete de más.]]

[[PENDIENTE: wireframe o captura de Jennifer]]

[[PENDIENTE: ¿qué cambiarías de esta decisión? El costo mensual (`estimated_monthly_usd`) viaja en el DTO. Este borrador no describe su lugar en la pantalla porque no se leyó el bloque visual del costo línea por línea. Quien reescriba debe abrir la tarjeta y decir qué cifras se ven.]]

### 5. Diseño de los datos

Petición `CreateRoutineRequest` (`schemas/mindos_schemas/api/v1/routine_dto.py`):

| Campo | Tipo y longitud | Valores |
|---|---|---|
| `title` | texto, 1–120 | Igual que la columna `String(120)` |
| `prompt` | texto, 1–4000 | Columna `Text`, sin tope en la tabla; el tope está en el DTO |
| `schedule` | texto | Cinco campos cron. Columna `String(100)` |
| `timezone` | texto o nulo | IANA. Columna `String(64)`. Nulo = `ROUTINES_TIMEZONE` o la zona local |

`RoutineDto` añade, además de las columnas: `runs_per_month`, `cost_usd`, `costed_runs`, `estimated_monthly_usd`. Esos tres de costo no son columnas de `agent_routines`; salen del registro de uso al armar la respuesta.

Tablas (`agents/alembic/versions/0001_agent_tables.py` y `0002_usage_routine.py`):

| Tabla | Columnas que este caso escribe |
|---|---|
| `agent_routines` | `id` varchar(36), `title` varchar(120), `prompt` text, `schedule` varchar(100), `schedule_description` text, `timezone` varchar(64), `status` varchar(30), `created_by` varchar(20), `created_at`, `next_run_at`, `last_run_at`, `runs_count` |
| `agent_routine_runs` | `id`, `routine_id` FK, `started_at`, `finished_at`, `status` varchar(20), `output` text |
| `agent_usage_turns` | El turno de la corrida llena `routine_id` y `run_id` (varchar(36), nulos en el chat) |

`status` de la rutina, cerrado en el DTO: `pending_activation`, `active`, `paused`, `archived`.

`status` de la corrida: `running`, `ok`, `error`.

`created_by`: `assistant` o `user`.

El diccionario completo de columnas está en el borrador del diccionario, con el diagrama [2.6](/diagrams?d=2.6).

[[PENDIENTE: ¿qué cambiarías de esta decisión? `schedule` cabe en 100 caracteres. Una expresión válida de cinco campos casi siempre cabe; el esquema no lo explica en un CHECK.]]

## Referencias

- Cockburn, Alistair. *Writing Effective Use Cases*.
- Wiegers, Karl y Beatty, Joy. *Software Requirements*.
- [[PENDIENTE: página o edición del PDF del curso]]
- Archivos del repositorio: `agents/src/api/routines_router.py`; `agents/src/application/assistant/routines.py`; `agents/src/application/assistant/toolbox.py`; `agents/src/main.py`; `agents/src/config.py`; `agents/src/infrastructure/adapters/pg_routine_store.py`; `schemas/mindos_schemas/api/v1/routine_dto.py`; `gateway/src/main.py`; `agents/alembic/versions/0001_agent_tables.py`; `agents/alembic/versions/0002_usage_routine.py`; `dashboard/src/app/(dashboard)/routines/page.tsx`; `dashboard/src/content/diagrams/inteligencia-artificial.ts` (ids 8.7 y 8.8).

## Uso de IA

| Pregunta | Respuesta |
|---|---|
| ¿Qué herramienta se usó? | [[PENDIENTE: herramienta y modelo]] |
| ¿Para qué? | Generar la estructura y un primer borrador a partir del código y la documentación del repositorio. |
| ¿Qué cambió el equipo? | [[PENDIENTE: qué partes reescribiste, qué estaba mal o faltaba, qué decidiste distinto]] |
| ¿Quién lo revisó? | [[PENDIENTE: responsable]] lo reescribió; [[PENDIENTE: otra persona]] lo revisó. |
| ¿Qué partes son 100 % del equipo? | [[PENDIENTE]] |
