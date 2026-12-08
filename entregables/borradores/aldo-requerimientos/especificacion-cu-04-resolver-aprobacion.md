# Especificación de requerimientos — CU-04 Resolver una aprobación pendiente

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

El punto en que una capacidad se detiene hasta que una persona contesta está en [diagrama human-in-the-loop](/diagrams?d=8.8). Quién puede resolverla (JWT frente a API key) está en [diagrama de autenticación](/diagrams?d=7.4). No se redibujan aquí.

### 1. Texto de especificación

| Campo | Valor |
|---|---|
| Id | CU-04 |
| Nombre | Resolver una aprobación pendiente |
| Actor primario | Dueño de MindOS |
| Actores secundarios | Gateway, Agents, Memory (cierra el episodio de razonamiento), canal de origen si la aprobación trae `reply_to` (hoy el adaptador de salida registrado es WhatsApp) |
| Descripción | Una capacidad con `requires_approval` no se ejecuta. Queda una solicitud `pending`. El dueño la aprueba, y entonces se ejecuta, o la rechaza, y no se ejecuta. |
| Precondiciones | Existe una solicitud `pending` en el almacén de Agents. El dueño entra con JWT de sesión. Una API key de servicio no puede resolver: el Gateway lo prohibe. |
| Disparador | El dueño pulsa «Aprobar» o «Rechazar» en `/approvals`, o un cliente con JWT llama `POST /api/v1/approvals/{id}/resolve`. |
| Postcondiciones (éxito, aprobar) | El estado pasa a `approved`. `executed` es verdadero solo si el despacho devolvió `completed`. El episodio de razonamiento se cierra en `completed` si se ejecutó, o en `failed` si se aprobó y el despacho no completó. Hay un paso `kind="execute"` con `approved=true`. |
| Postcondiciones (éxito, rechazar) | El estado pasa a `rejected`. La capacidad no se despacha. `result_output` es «Rechazada por el usuario; la capacidad no se ejecutó.» El episodio cierra en `rejected`. `executed` es falso. |
| Postcondiciones (fallo) | Si el id no existe o ya no está `pending`, el almacén no cambia. |

#### Cómo nace la solicitud (no es el flujo de este caso; es su precondición)

`CapabilityExecutor.execute_step` (`agents/src/domain/executor/capability_executor.py`), si `cap.requires_approval`:

1. Crea la solicitud con `approval_id` nuevo, `episode_id`, `step_id` del plan, `capability_name`, `inputs` y `reply_to`.
2. No llama al servicio de la capacidad.
3. Devuelve estado `pending_approval` y un texto que incluye `approval_id`.
4. Si hay `reply_to` y `comms_url`, intenta `POST /api/v1/comms/outbound` con el texto «MindOS necesita tu aprobación para ejecutar '{capability_name}'. ID de la solicitud: {approval_id}». Si el aviso falla, la solicitud sigue creada.
5. El grafo del agente se detiene en ese paso y no pasa al revisor (`agent_graph.py`).

El almacén en el proceso es `InMemoryApprovalStore` (`agents/src/main.py`). No hay tabla de aprobaciones en las migraciones de `agents/alembic/versions/`. Al reiniciar Agents, la bandeja en memoria se vacía. El episodio en Postgres (`reasoning_episodes.status`) puede seguir en `pending_approval` hasta que alguien lo cierre. [[PENDIENTE: ¿el equipo documenta esa pérdida como límite conocido o pide persistir la bandeja?]]

#### Flujo básico

1. El dueño abre `/approvals`. La consola llama `GET /api/v1/approvals/` (la barra final es deliberada: sin ella, Agents responde 307 y el Gateway no sigue el redirect; comentario en `api-client.ts` y en `approvals_router.py`).
2. La lista son las `pending`, más recientes primero (`list_pending`).
3. Cada tarjeta muestra `capability_name`, fecha `created_at` en locale `es`, la tabla de `inputs` (o «Esta acción no lleva parámetros.»), el episodio recortado a 8 caracteres, el `step_id` y, si hay `reply_to`, «aviso por {provider}».
4. El dueño pulsa «Aprobar» o «Rechazar». La consola llama `POST /api/v1/approvals/{id}/resolve` con `{approved: true|false, resolved_by: username}` (`ResolveApprovalRequest`). `resolved_by` es opcional e informativo.
5. El Gateway identifica al actor. Si la identidad es `"service"` (API key) y la ruta es `POST approvals` + `{id}/resolve`, responde **403**: «Esta acción la tiene que confirmar una persona con su sesión, no una clave de servicio.» (`_HUMAN_ONLY_ROUTES` en `gateway/src/main.py`).
6. Agents busca el id. Si no está, **404**: «Aprobación {id} no encontrada.»
7. Si `status` no es `pending`, **409**: «La aprobación {id} ya fue resuelta ({status}).»
8. Si `approved` es verdadero, `execute_capability_by_name` despacha la capacidad con los `inputs` guardados. `executed` queda verdadero solo cuando `result.status == "completed"`.
9. Si `approved` es falso, no hay despacho. El texto de salida es el de rechazo citado arriba.
10. `approval_store.resolve` guarda `approved` o `rejected`, `result_output` y la fecha de resolución.
11. Se añade un paso al episodio: `kind="execute"`, entrada «Resolución de aprobación para '{capability_name}'», `approved` con el booleano del dueño. El índice del paso es el máximo existente + 1, o 0 si Memory no responde.
12. Se cierra el episodio: `rejected` si no se aprobó; `completed` si se ejecutó; `failed` si se aprobó y no quedó `completed`.
13. La respuesta es `ResolveApprovalResponse`: la aprobación actualizada y `executed`.
14. La consola marca la tarjeta «Aprobada» o «Rechazada» sin volver a pedir la lista. «Actualizar» sí vuelve a pedirla y borra esas marcas locales.

[[PENDIENTE: ¿qué cambiarías de esta decisión? Aprobar y rechazar son un clic, sin confirmación segunda. Archivar una rutina sí pregunta; esta pantalla no.]]

#### Flujos alternos

- **A1. Bandeja vacía.** Título «No hay nada esperando tu aprobación.» Descripción del encabezado: «Acciones que el agente detuvo hasta que tú las confirmes.» Botón «Actualizar».
- **A2. Aprobar y el despacho no completa.** La solicitud igual queda `approved` (el código asigna `approved` si `request.approved`, antes de mirar `executed`). `executed` es falso y el episodio cierra en `failed`.
- **A3. Sin URL del servicio destino.** `_dispatch` simula la ejecución y devuelve `completed` con un texto que empieza por «[Simulación]». Eso cuenta como ejecutado. [[PENDIENTE: ¿en la demo el equipo considera ese texto un éxito o un hueco?]]
- **A4. La capacidad ya no está en el registro.** El despacho devuelve `failed` con «Error: La capacidad '{nombre}' ya no está registrada en el ecosistema.» La solicitud queda `approved` y `executed` falso.
- **A5. Aviso por canal.** Solo si al crear la solicitud había `reply_to`. El mapa de salida de Comms registra `whatsapp`. `cli` y `rest` no entregan (`comms/src/main.py`). La consola no resuelve desde WhatsApp: el aviso trae el id, y la resolución es el POST.

#### Flujos de excepción

| Código | Cuándo | Detalle |
|---|---|---|
| 401 | Sin JWT ni API key | «Credenciales inválidas o ausentes.» |
| 403 | API key en `POST …/resolve` | «Esta acción la tiene que confirmar una persona con su sesión, no una clave de servicio.» |
| 404 | Id que el almacén no tiene, en GET o en POST | «Aprobación {approval_id} no encontrada.» |
| 409 | Estado distinto de `pending` | «La aprobación {approval_id} ya fue resuelta ({status}).» |
| 422 | Cuerpo sin `approved` booleano | Validación de Pydantic. |
| 413 | Cuerpo mayor que 10 MiB | «Cuerpo de la petición demasiado grande.» |
| 429 | Cupo del Gateway | «Demasiadas peticiones. Intenta de nuevo más tarde.» |
| 502 | Agents inalcanzable | «No se pudo contactar al servicio 'approvals'.» La clave de ruta es `approvals`; el upstream es la URL de Agents (`SERVICE_ROUTES`). |
| 307 | GET sin barra final, si alguien llama a Agents directo | El comentario del router dice que Starlette redirige y el proxy no sigue. La consola usa la barra. |

La consola, si el POST falla, muestra el `detail` más «Inténtalo de nuevo.» y no marca la tarjeta.

#### Reglas de negocio relacionadas

| Id provisional | Regla en el código | Dónde |
|---|---|---|
| RN-14 [[PENDIENTE: confirmar número con reglas-de-negocio.md]] | Una capacidad con `requires_approval` no se ejecuta hasta un `approved=true` posterior. | `capability_executor.py` |
| RN-15 [[PENDIENTE: confirmar número con reglas-de-negocio.md]] | Resolver es una acción de persona con JWT, no de API key. | `_HUMAN_ONLY_ROUTES` |
| RN-16 [[PENDIENTE: confirmar número con reglas-de-negocio.md]] | Una solicitud solo se resuelve una vez, desde `pending`. | `approvals_router.py`, 409 |
| RN-17 [[PENDIENTE: confirmar número con reglas-de-negocio.md]] | Rechazar no despacha la capacidad. | Rama `else` de `request.approved` |
| RN-18 [[PENDIENTE: confirmar número con reglas-de-negocio.md]] | La resolución queda en el episodio (`execute` + cierre), no solo en la bandeja. | `HttpReasoningRecorder` desde el router |

[[PENDIENTE: ¿qué cambiarías de esta decisión? Pausar, archivar y ejecutar una rutina no están en la lista de rutas solo humanas; resolver una aprobación sí. El equipo tiene que decir si esa diferencia es regla o descuido.]]

### 2. Historias de usuario

| Id | Historia | Criterios de aceptación |
|---|---|---|
| HU-04.1 | Como dueño, quiero ver qué acción espera y con qué parámetros, para decidir con el dato enfrente. | Cada pendiente muestra nombre de capacidad, fecha, tabla parámetro/valor, episodio y paso. |
| HU-04.2 | Como dueño, quiero aprobar para que la acción se haga. | POST con `approved: true`. La tarjeta dice «Aprobada». `executed` es verdadero solo si el despacho completó. |
| HU-04.3 | Como dueño, quiero rechazar para que la acción no se haga. | POST con `approved: false`. No hay despacho. La tarjeta dice «Rechazada». El texto guardado es el de rechazo del router. |
| HU-04.4 | Como dueño, quiero que un servicio no apruebe por mí. | La misma ruta con `X-Api-Key` y sin JWT recibe 403 con el detalle de sesión de persona. |
| HU-04.5 | Como dueño, quiero que no se pueda resolver dos veces. | El segundo POST recibe 409 con el estado ya guardado. |

[[PENDIENTE: ¿qué cambiarías de esta decisión? HU-04.2 acepta como éxito de negocio un `approved` con `executed=false`. ¿La historia debe exigir que la capacidad haya corrido?]]

### 3. Pruebas de aceptación

| Id | Dado | Cuando | Entonces |
|---|---|---|---|
| PA-04.1 | Una solicitud `pending` y JWT válido | El dueño abre `/approvals` | GET `/api/v1/approvals/` en 200 y la tarjeta muestra `capability_name` e `inputs` |
| PA-04.2 | Esa solicitud | Pulsa «Aprobar» | POST 200, `approval.status` = `approved`. Si el despacho completó, `executed` verdadero y la tarjeta «Aprobada» |
| PA-04.3 | Otra solicitud `pending` | Pulsa «Rechazar» | `status` = `rejected`, `executed` falso, `result_output` igual al texto de rechazo del router, tarjeta «Rechazada» |
| PA-04.4 | La misma ya resuelta | Se repite el POST | HTTP 409, «La aprobación {id} ya fue resuelta ({status}).» |
| PA-04.5 | Un UUID que no está en el almacén | GET o POST resolve | HTTP 404, «Aprobación {id} no encontrada.» |
| PA-04.6 | API key de servicio, sin JWT | POST resolve | HTTP 403 y el detalle de confirmar con sesión de persona |
| PA-04.7 | Sin credencial | GET de la bandeja | HTTP 401 |
| PA-04.8 | La bandeja no tiene pendientes | Se abre la ruta | Título «No hay nada esperando tu aprobación.» |
| PA-04.9 | Agents se reinició y el almacén es el de memoria | Se abre la bandeja | La lista llega vacía aunque un episodio viejo siga en `pending_approval` en Postgres |

[[PENDIENTE: ¿qué cambiarías de esta decisión? PA-04.9 afirma un límite del almacén en memoria. Si el equipo cambia el almacén a Postgres, esta prueba deja de ser cierta y hay que reescribirla.]]

### 4. Diseño de la GUI

Ruta `/approvals`, menú Agentes, junto a Rutinas. Título «Aprobaciones», continuación «lo que el agente espera de ti».

| Elemento | Comportamiento |
|---|---|
| «Actualizar» | Vuelve a cargar y limpia las marcas locales de resueltas |
| Tarjeta pendiente | Nombre, fecha, tabla de parámetros, episodio, paso, aviso de canal si hay |
| «Aprobar» | `approved: true`. Mientras guarda, «Guardando…» y ambos botones deshabilitados en esa tarjeta |
| «Rechazar» | `approved: false`. Mismo bloqueo |
| Resuelta en la visita | «Aprobada» en estilo de éxito, o «Rechazada» |
| Vacío | «No hay nada esperando tu aprobación.» y otro «Actualizar» |
| Carga | «Cargando lo que espera tu aprobación. Espera un momento.» y dos esqueletos |
| Error | `ErrorNotice` con el detalle |

No hay formulario de comentario. `feedback` del paso de razonamiento no se pide en esta pantalla. `resolved_by` sale del usuario de la sesión, sin campo editable.

[[PENDIENTE: wireframe o captura de Jennifer]]

[[PENDIENTE: ¿qué cambiarías de esta decisión? La pantalla no muestra `result_output` después de aprobar. El dueño no ve si la capacidad de verdad corrió o si `executed` fue falso.]]

### 5. Diseño de los datos

No hay migración. El registro vive en `InMemoryApprovalStore`. El DTO es `ApprovalRequestDto` (`schemas/mindos_schemas/api/v1/approval_dto.py`).

| Elemento | Composición | Valores |
|---|---|---|
| `id` | UUID | Identificador de la solicitud |
| `episode_id` | UUID | Episodio en `reasoning_episodes` |
| `step_id` | entero | Índice del `PlanStep`, no un UUID. El comentario del DTO lo dice así |
| `capability_name` | texto | Nombre en el registro de capacidades |
| `inputs` | objeto JSON | Parámetros que se despacharán si se aprueba |
| `status` | texto | El DTO documenta `pending`, `approved`, `rejected` |
| `reply_to` | objeto o nulo | `provider`, `sender_id` |
| `created_at` | fecha con zona | Alta |
| `resolved_at` | fecha o nulo | Al resolver |
| `result_output` | texto o nulo | Salida del despacho, o el texto de rechazo |
| `approved` (petición) | booleano | Obligatorio en `ResolveApprovalRequest` |
| `resolved_by` | texto o nulo | Informativo |
| `executed` (respuesta) | booleano | Verdadero solo si `approved` y el despacho quedó `completed` |

El cierre del episodio escribe en `reasoning_episodes` (`status`, `final_output`, `ended_at`) y en `reasoning_steps` (`kind`, `approved`, `capability_name`). Esos sí están en la migración `memory/alembic/versions/0004_thinking_graph.py`. `EpisodeStatus` incluye `pending_approval` y `rejected` (`thinking_dto.py`).

[[PENDIENTE: ¿qué cambiarías de esta decisión? `step_id` del DTO de aprobación es un entero del plan, y el paso que se agrega al episodio usa un UUID nuevo. Los dos números no son el mismo dato.]]

## Referencias

- Cockburn, Alistair. *Writing Effective Use Cases*.
- Wiegers, Karl y Beatty, Joy. *Software Requirements*.
- [[PENDIENTE: página o edición del PDF del curso]]
- Archivos del repositorio: `agents/src/api/approvals_router.py`; `agents/src/domain/executor/capability_executor.py`; `agents/src/domain/planner/agent_graph.py`; `agents/src/infrastructure/adapters/in_memory_approval_store.py`; `agents/src/main.py`; `schemas/mindos_schemas/api/v1/approval_dto.py`; `schemas/mindos_schemas/api/v1/thinking_dto.py`; `gateway/src/main.py`; `gateway/src/config.py`; `comms/src/main.py`; `dashboard/src/app/(dashboard)/approvals/page.tsx`; `dashboard/src/lib/api-client.ts`; `memory/alembic/versions/0004_thinking_graph.py`; `dashboard/src/content/diagrams/inteligencia-artificial.ts` (id 8.8); `dashboard/src/content/diagrams/seguridad.ts` (id 7.4).

## Uso de IA

| Pregunta | Respuesta |
|---|---|
| ¿Qué herramienta se usó? | [[PENDIENTE: herramienta y modelo]] |
| ¿Para qué? | Generar la estructura y un primer borrador a partir del código y la documentación del repositorio. |
| ¿Qué cambió el equipo? | [[PENDIENTE: qué partes reescribiste, qué estaba mal o faltaba, qué decidiste distinto]] |
| ¿Quién lo revisó? | [[PENDIENTE: responsable]] lo reescribió; [[PENDIENTE: otra persona]] lo revisó. |
| ¿Qué partes son 100 % del equipo? | [[PENDIENTE]] |
