# Especificación de requerimientos — CU-02 Buscar en la memoria y ver la procedencia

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

La búsqueda semántica y el contexto citable conviven en la misma pantalla. El pipeline de recuperación está dibujado en [diagrama de pipeline RAG](/diagrams?d=8.3). La procedencia de cada versión está en el modelo de [diccionario de datos](/diagrams?d=2.6). No se redibujan aquí.

### 1. Texto de especificación

| Campo | Valor |
|---|---|
| Id | CU-02 |
| Nombre | Buscar en la memoria y ver la procedencia |
| Actor primario | Dueño de MindOS |
| Actores secundarios | Gateway, Memory, Ollama (embedding de la consulta, modelo por defecto `nomic-embed-text`, 768 dimensiones en `memory/src/config.py`) |
| Descripción | El dueño escribe una frase. El sistema devuelve la versión vigente de los nodos más cercanos y un paquete de contexto citable. Al elegir un resultado, muestra el historial, la cadena de procedencia y las conexiones directas. |
| Precondiciones | Sesión JWT o API key aceptada por el Gateway. Hay al menos la posibilidad de consultar Memory; si no hay nodos, la búsqueda responde lista vacía, no error. |
| Disparador | El dueño envía el formulario de `/search`, abre `/search?q=…`, o un cliente llama los tres endpoints de este caso. |
| Postcondiciones (éxito) | No se escribe conocimiento. La pantalla muestra resultados, contexto, o ambos, y el panel del nodo si el dueño eligió uno. La procedencia lista cada versión con su fuente o con el texto «sin origen registrado». |
| Postcondiciones (fallo) | La pantalla muestra el `detail` del error y no sustituye los resultados anteriores por una lista falsa. Un nodo desconocido no abre historial ni procedencia. |

#### Flujo básico

1. El dueño escribe en «Qué buscas» y pulsa «Buscar». La frase es obligatoria: el input tiene `required` y, si queda vacía, el mensaje de validez es «Escribe una frase sobre el tema.»
2. El campo «Cuántos» sale en 5 y el control declara mínimo 1 y máximo 20 (`dashboard/src/app/(dashboard)/search/page.tsx`).
3. La consola llama en paralelo (`dashboard/src/lib/api-client.ts`):
   - `POST /api/v1/memory/search?query=…&limit=…&include_archived=false`
   - `POST /api/v1/memory/context` con cuerpo `{query, limit, depth: 1}`
4. El Gateway reenvía a Memory si la credencial es válida.
5. `search_knowledge` (`memory/src/main.py`) embebe la consulta y pide al almacén vectorial `min(limit * 4, 50)` candidatos (`_SEARCH_OVERFETCH_FACTOR = 4`, `_SEARCH_OVERFETCH_MAX = 50`). El 4 compensa nodos archivados que el vector no sabe filtrar.
6. Por cada candidato, lee la última versión con `include_archived=false` salvo que el query pida lo contrario. La consola no pide archivados. Si no hay versión visible, el candidato se salta.
7. Arma `SearchResultItem` hasta llenar `limit`: `node_id`, `version`, `title`, `content`, `score`, `metadata`, `object_type`, `confidence` (default 0.5), `importance` (default 0.5), `status` (default `active`).
8. Responde **200** con `SearchKnowledgeResponse`: la misma `query` y `results`. Cero resultados es 200 con lista vacía, no 404.
9. En paralelo, el Context Builder arma `ContextBundle` (`memory_dto.py`): fragmentos con `citation_label`, score combinado, `via_graph`, y `source_id` si la versión tiene fuente. El límite del DTO es de 1 a 50; la profundidad de grafo, de 0 a 5. La consola manda la profundidad 1 y el mismo límite del formulario.
10. Los pesos del score, en `memory/src/config.py`, son similitud 0.5, importancia 0.2, recencia 0.15 y confianza 0.15. La vida media de recencia es 30 días. El descuento por salto de grafo es 0.7. El comentario del config dice que deben sumar cerca de 1 y que eso no se valida.
11. La pantalla lista «Resultados» con tipo, extracto, «coincidencia» a 3 decimales, confianza e importancia a 2, y el estado traducido (`draft` → «borrador», `active` → «activo», `hypothesis` → «hipótesis», `fact` → «hecho», `superseded` → «reemplazado», `archived` → «archivado»).
12. Debajo, «Contexto para citar»: etiqueta `[n…]`, badge «conectado» si `via_graph`, similitud, importancia, confianza, recencia y, si hay `source_id`, sus primeros 8 caracteres. Si hay datos, también «Relaciones» y «Línea de tiempo».
13. Al pulsar un resultado o un fragmento, `NodeDetailPanel` pide a la vez:
    - `GET /api/v1/memory/node/{id}/history`
    - `GET /api/v1/memory/node/{id}/provenance`
    - `GET /api/v1/memory/node/{id}/neighbors?depth=1`
14. Procedencia: por cada versión, `version`, `created_at`, `author` y, si `provenance_source_id` resuelve, `SourceDto` (`id`, `kind`, `uri`, `raw_ref`, `captured_at`, `metadata`). La pantalla muestra «origen {kind}» y la `uri`, o «sin origen registrado».
15. Un enlace `?q=` dispara la misma búsqueda. `?nodo=` deja ese id seleccionado (`search/page.tsx`).

El default del endpoint de búsqueda, si nadie manda `limit`, es **3**, no 5 (`memory/src/main.py`). La consola siempre manda el valor del formulario.

[[PENDIENTE: ¿qué cambiarías de esta decisión? La pantalla pide dos lecturas (vectorial y GraphRAG) para una sola frase, y el límite de la API de búsqueda no está acotado a 20: solo la consola lo está.]]

#### Flujos alternos

- **A1. Sin coincidencias en ninguna de las dos llamadas.** Título «No encontré nada con esas palabras.» y botón «Probar otra frase». El aviso para lector de pantalla es el mismo título.
- **A2. Hay resultados y el contexto viene vacío.** Además de la lista, el estado vacío «No hay contexto para citar con esas palabras.»
- **A3. Hay contexto y la búsqueda vectorial vino vacía.** Se muestra el contexto. El estado «No encontré nada…» solo aparece si ambas listas están vacías.
- **A4. Primera visita, sin búsqueda.** «Empieza con una frase» y botón «Escribir la búsqueda».
- **A5. Incluir archivados.** El endpoint acepta `include_archived=true`. La consola no ofrece ese control. Con el default, una versión con `tombstoned_at` no entra.
- **A6. El panel navega a un vecino.** El botón de la conexión llama `onNavigate` con el otro `node_id` y repite history, provenance y neighbors.
- **A7. MCP.** `mindos_search(query, limit=5)` hace el mismo `POST /api/v1/memory/search` sin `include_archived`. `mindos_context` pide el bundle. No abren el panel de procedencia; la procedencia de un nodo es el GET de la consola.

#### Flujos de excepción

| Código | Cuándo | Detalle |
|---|---|---|
| 401 | Credencial ausente o inválida en el Gateway | «Credenciales inválidas o ausentes.» |
| 413 | Cuerpo mayor que 10 MiB | «Cuerpo de la petición demasiado grande.» Afecta al POST de contexto, no a un GET. |
| 429 | Cupo de 120 peticiones / 60 s por IP | «Demasiadas peticiones. Intenta de nuevo más tarde.» |
| 404 | Servicio del proxy desconocido | «Servicio desconocido: '{service_key}'.» |
| 404 | History o provenance de un id sin versiones | «Nodo {node_id} no encontrado en memoria.» (`memory/src/main.py`) |
| 502 | Memory inalcanzable | «No se pudo contactar al servicio 'memory'.» |
| 422 | `ContextRequest.limit` fuera de 1–50, `depth` fuera de 0–5, o falta `query` | Validación de Pydantic. La búsqueda por query string no declara esos topes. |

Si una de las dos promesas de la consola falla, `Promise.all` rechaza todo: el `ErrorNotice` muestra el `detail` más «Revisa la conexión y vuelve a intentarlo.» No hay resultado parcial en pantalla.

El GET de vecinos del panel usa profundidad 1. El default del endpoint, si se llama sin `depth`, es 2 (`get_node_neighbors` en `memory/src/main.py`). [[PENDIENTE: confirmar si un 404 de vecinos existe; en el tramo leído, history y provenance sí lanzan 404, y el panel pide los tres juntos.]]

#### Reglas de negocio relacionadas

| Id provisional | Regla en el código | Dónde |
|---|---|---|
| RN-07 [[PENDIENTE: confirmar número con reglas-de-negocio.md]] | La búsqueda muestra la versión vigente y, por defecto, oculta lo archivado. | `search_knowledge`, `include_archived=False` |
| RN-08 [[PENDIENTE: confirmar número con reglas-de-negocio.md]] | La procedencia es la cadena de versiones con la fuente de cada una, no un solo origen del nodo. | `get_node_provenance` |
| RN-09 [[PENDIENTE: confirmar número con reglas-de-negocio.md]] | El contexto debe poder citarse: cada fragmento trae `citation_label` y `node_id`. | `ContextFragment`, `ContextBundle.to_prompt` |
| RN-03 [[PENDIENTE: confirmar número con reglas-de-negocio.md]] | No aplica a esta consulta: buscar no crea nodos ni relaciones. | — |

[[PENDIENTE: ¿qué cambiarías de esta decisión? El score que ve el dueño en «Resultados» es el del vector; el del contexto mezcla cuatro pesos. La pantalla no explica la diferencia.]]

### 2. Historias de usuario

| Id | Historia | Criterios de aceptación |
|---|---|---|
| HU-02.1 | Como dueño, quiero buscar con una frase, para encontrar una nota aunque no recuerde el título. | Con una frase y un límite entre 1 y 20, la sección «Resultados» muestra como máximo ese número, con coincidencia, confianza, importancia y estado. |
| HU-02.2 | Como dueño, quiero un contexto citable de la misma frase, para ver de qué nodo saldría una respuesta. | Cada fragmento muestra `[etiqueta]`, título, y la fuente recortada si `source_id` existe. Si vino por el grafo, el badge dice «conectado». |
| HU-02.3 | Como dueño, quiero abrir un resultado y ver de dónde salió, para confiar en el dato. | El panel «Procedencia» lista versión, autor, fecha y `kind` de la fuente, o «sin origen registrado». |
| HU-02.4 | Como dueño, quiero ver que no hubo coincidencias, para reformular. | Si ambas listas vienen vacías, el título es «No encontré nada con esas palabras.» y el HTTP de búsqueda fue 200. |
| HU-02.5 | Como dueño, quiero llegar por un enlace `?q=`, para repetir una búsqueda de la guía. | Al abrir `/search?q=tema` la frase queda en el campo y la búsqueda corre sola. `?nodo=` selecciona ese id. |

[[PENDIENTE: ¿qué cambiarías de esta decisión? HU-02.2 y HU-02.3 están en la misma pantalla. ¿El curso las quiere como un solo requerimiento o como dos?]]

### 3. Pruebas de aceptación

| Id | Dado | Cuando | Entonces |
|---|---|---|---|
| PA-02.1 | Hay una nota activa cuyo texto se parece a «cache de reportes» y sesión válida | El dueño busca esa frase con límite 5 | HTTP 200, `results` con hasta 5 ítems, y la fila muestra coincidencia con 3 decimales |
| PA-02.2 | La misma frase | La consola resuelve el contexto | Fragmentos con `citation_label`, y la pantalla muestra «Contexto para citar» |
| PA-02.3 | Un resultado con `source.kind = "cli"` | El dueño pulsa el resultado | El panel dice «origen cli» y la `uri` si existe |
| PA-02.4 | Una versión sin `provenance_source_id` | El dueño abre el nodo | El panel dice «sin origen registrado» |
| PA-02.5 | No hay vecinos por encima del corte y el contexto también viene vacío | El dueño busca | Aviso «No encontré nada con esas palabras.» y cero filas |
| PA-02.6 | El nodo está archivado (`tombstoned_at` puesto) y `include_archived` no se envía | Se busca un texto que solo está en ese nodo | Ese nodo no aparece |
| PA-02.7 | El id no tiene versiones | `GET …/provenance` | HTTP 404, «Nodo {id} no encontrado en memoria.» |
| PA-02.8 | Sin token | `POST /api/v1/memory/search` por el Gateway | HTTP 401, «Credenciales inválidas o ausentes.» |
| PA-02.9 | `limit` del contexto = 0 | `POST /api/v1/memory/context` | HTTP 422 de validación |
| PA-02.10 | La frase del formulario está vacía | El dueño envía | El navegador muestra «Escribe una frase sobre el tema.» y no hay petición |

[[PENDIENTE: ¿qué cambiarías de esta decisión? No hay en el código un umbral mínimo de score para mostrar un resultado: entra cualquiera que sobreviva al filtro de archivados, hasta llenar `limit`.]]

### 4. Diseño de la GUI

Pantalla: «Buscar», continuación «en todo lo que guardaste». Descripción: «Escribe unas palabras o una frase sobre lo que recuerdas.» Ruta `/search`, menú Memoria. En escritorio el panel del nodo queda a la derecha (`lg:flex-row`).

| Elemento | Comportamiento |
|---|---|
| «Qué buscas» | `type="search"`, placeholder «una frase sobre el tema», `required` |
| «Buscar» / «Buscando…» | Submit, deshabilitado mientras carga |
| «Cuántos» | Número, ayuda «De 1 a 20», valor inicial 5 |
| Lista «Resultados» | Botón por fila; `aria-current` si está seleccionada |
| «Contexto para citar», «Relaciones», «Línea de tiempo» | Solo si el bundle trae esos datos |
| Panel del nodo | Historial («Versiones»), «Procedencia», «Conexiones». Cerrar limpia la selección |
| Vacío inicial | «Empieza con una frase» |
| Vacío de búsqueda | «No encontré nada con esas palabras.» |
| Vacío de contexto con resultados | «No hay contexto para citar con esas palabras.» |
| Error | `ErrorNotice` más «Revisa la conexión y vuelve a intentarlo.» |
| Carga | Tres esqueletos y `aria-busy` |

[[PENDIENTE: wireframe o captura de Jennifer]]

[[PENDIENTE: ¿qué cambiarías de esta decisión? Procedencia, versiones y conexiones están en un panel lateral, no en una ruta propia.]]

### 5. Diseño de los datos

Este caso no inserta filas. Lee `knowledge_node_versions` (versión vigente y la cadena), `sources` vía `source_id`, y `relations` para vecinos.

| DTO | Campos que la pantalla usa | Archivo |
|---|---|---|
| `SearchKnowledgeResponse` | `query`, `results[]` | `schemas/mindos_schemas/api/v1/memory_dto.py` |
| `SearchResultItem` | `node_id`, `version`, `title`, `content`, `score`, `object_type`, `confidence`, `importance`, `status` | el mismo |
| `ContextRequest` | `query`, `limit` 1–50 default 5, `depth` 0–5 default 1 | el mismo |
| `ContextBundle` | `fragments`, `timeline`, `relations_summary` | el mismo |
| `ContextFragment` | `citation_label`, `node_id`, `version`, `title`, `content`, `object_type`, `source_id`, `score`, `similarity`, `importance`, `confidence`, `recency`, `via_graph` | el mismo |
| `GetNodeHistoryResponse` | `node_id`, `object_type`, `versions[]` como `NodeVersionDto` | el mismo |
| `GetNodeProvenanceResponse` | `chain[]`: `version`, `created_at`, `author`, `source` (`SourceDto` o nulo) | el mismo |
| `GetNodeNeighborsResponse` | `depth`, `neighbors[]`: `source_id`, `target_id`, `relation_type`, `metadata` | el mismo |

`SourceKind` permitido en `source.kind`: `whatsapp`, `pdf`, `image`, `audio`, `web`, `cli`, `api`, `agent`.

[[PENDIENTE: ¿qué cambiarías de esta decisión? `score` no tiene rango cerrado en el DTO de búsqueda; en el contexto los componentes sí se documentan como 0–1.]]

## Referencias

- Cockburn, Alistair. *Writing Effective Use Cases*.
- Wiegers, Karl y Beatty, Joy. *Software Requirements*. Historias y pruebas de aceptación.
- [[PENDIENTE: página o edición del PDF del curso]]
- Archivos del repositorio: `memory/src/main.py`; `memory/src/config.py`; `schemas/mindos_schemas/api/v1/memory_dto.py`; `schemas/mindos_schemas/domain/source.py`; `dashboard/src/app/(dashboard)/search/page.tsx`; `dashboard/src/components/NodeDetailPanel.tsx`; `dashboard/src/lib/api-client.ts`; `dashboard/src/components/TopNav.tsx`; `mcp_server/mindos_mcp/mindos_client.py`; `gateway/src/main.py`; `gateway/src/config.py`; `dashboard/src/content/diagrams/inteligencia-artificial.ts` (id 8.3); `dashboard/src/content/diagrams/bases-de-datos.ts` (id 2.6).

## Uso de IA

| Pregunta | Respuesta |
|---|---|
| ¿Qué herramienta se usó? | [[PENDIENTE: herramienta y modelo]] |
| ¿Para qué? | Generar la estructura y un primer borrador a partir del código y la documentación del repositorio. |
| ¿Qué cambió el equipo? | [[PENDIENTE: qué partes reescribiste, qué estaba mal o faltaba, qué decidiste distinto]] |
| ¿Quién lo revisó? | [[PENDIENTE: responsable]] lo reescribió; [[PENDIENTE: otra persona]] lo revisó. |
| ¿Qué partes son 100 % del equipo? | [[PENDIENTE]] |
