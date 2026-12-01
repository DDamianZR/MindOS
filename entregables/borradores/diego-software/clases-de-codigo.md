# Clases de software y nivel de código

> **Borrador generado con IA — pendiente de revisión y reescritura por el equipo.**
> Este archivo es un punto de partida. Antes de entregarlo, la persona responsable lo revisa contra
> el sistema, lo reescribe con sus palabras, completa los `[[PENDIENTE: …]]` y borra este aviso.

| Campo | Valor |
|---|---|
| Proyecto | MindOS |
| Disciplina | Diseño |
| Responsable | Diego |
| Revisó | [[PENDIENTE]] |

## Carátula de versiones

| Versión | Fecha | Autor | Descripción del cambio |
|---|---|---|---|
| 0.1 | [[PENDIENTE: fecha]] | Borrador con IA | Estructura inicial y primer contenido a partir del repositorio. |
| 1.0 | [[PENDIENTE]] | [[PENDIENTE]] | [[PENDIENTE: qué reescribiste, corregiste o agregaste]] |

## Contenido

Zoom de código del modelo C4: tres trozos del sistema, con el archivo, las clases o funciones, un diagrama sacado de esas firmas y un fragmento corto. El nivel de contenedores y el de componentes ya están en la consola. Este texto no los redibuja.

| Vista | Dónde verla |
|---|---|
| Clases de dominio, hexágono de Memory y agentes | [/diagrams?d=1.2](/diagrams?d=1.2) |
| Mismo juego, leído del código (ingeniería inversa) y publicado como C4 de código | [/diagrams?d=3.4](/diagrams?d=3.4) |
| Fuentes que pyreverse y tplant regeneran | `docs/uml/generated/python/classes_memory.puml`, `classes_agents.puml`, `classes_gateway.puml`, `classes_comms.puml`, `classes_mcp_server.puml`, `classes_common.puml`, `classes_schemas.puml`, `docs/uml/generated/typescript/dashboard.puml` |

Esos `.puml` de `generated/` no se editan a mano: `python docs/uml/generate.py` los sobrescribe (`docs/uml/README.md`). Los tres diagramas de abajo son un recorte legible de esas clases, no un sustituto del catálogo.

[[PENDIENTE: ¿qué cambiarías de esta decisión? Elige tú los tres trozos si estos no te parecen los más elegantes, y di por qué los tuyos enseñan mejor el sistema.]]

### 1. Deduplicación y versionado en la ingesta

**Archivo.** `memory/src/main.py`, función `ingest_knowledge` (`POST /api/v1/memory/ingest`). No hay una clase `DedupService`. La política está en la ruta y en el contrato `IngestKnowledgeRequest`.

**Tipos y funciones que intervienen.**

| Símbolo | Papel |
|---|---|
| `ingest_knowledge` | Calcula un embedding, busca un vecino, elige `node_id`, escribe la versión y el evento. |
| `IngestKnowledgeRequest.on_duplicate` | `"link"` (default), `"new_version"` o `"force_new"`. `schemas/mindos_schemas/api/v1/memory_dto.py`. |
| `Settings.DEDUP_SIMILARITY_THRESHOLD` | 0,92. `memory/src/config.py`. |
| `EmbeddingPort.embed_query` | Una sola llamada. El mismo vector se busca y luego se guarda. |
| `VectorStorePort.search` / `upsert` | Vecino más cercano (`limit=1`) y el embedding del nodo. |
| `DatabasePort.get_latest_node_version` | Descarta archivados en el chequeo (`include_archived=False`) y numera la versión nueva. |
| `DatabasePort.save_node_version` | Guarda `parent_version_id` = `version_id` de la versión previa. |
| `DatabasePort.save_relation` | Solo en modo `link`, tipo `DUPLICATE_OF`, metadata `similarity`. |
| `IngestKnowledgeResponse` | Devuelve `node_id`, `version`, `duplicate_of` y `duplicate_score`. |

```mermaid
classDiagram
    class IngestKnowledgeRequest {
        +object_type
        +content
        +node_id
        +on_duplicate
        +source
    }
    class Settings {
        +DEDUP_SIMILARITY_THRESHOLD
    }
    class EmbeddingPort {
        <<puerto>>
        +embed_query(content)
    }
    class VectorStorePort {
        <<puerto>>
        +search(vector, limit)
        +upsert(vector_id, embedding, payload)
    }
    class DatabasePort {
        <<puerto>>
        +get_latest_node_version(node_id, include_archived)
        +save_node(node_id, object_type)
        +save_node_version(...)
        +save_source(...)
        +find_source_by_kind_uri(kind, uri)
        +save_relation(...)
        +save_event_log(...)
    }
    class IngestKnowledgeResponse {
        +node_id
        +version
        +duplicate_of
        +duplicate_score
    }
    IngestKnowledgeRequest --> EmbeddingPort
    EmbeddingPort --> VectorStorePort : el mismo vector
    Settings --> VectorStorePort : umbral 0.92
    VectorStorePort --> DatabasePort : node_id elegido
    DatabasePort --> IngestKnowledgeResponse
```

La orquestación es la función, no una clase del diagrama. El dibujo muestra los puertos que esa función coordina. El plano completo de Memory, con el resto de rutas, está en `docs/uml/generated/python/classes_memory.puml` y en [/diagrams?d=3.4](/diagrams?d=3.4).

**Por qué este trozo se complica.** Una captura puede crear un nodo, enlazarlo como duplicado o convertirse en la versión siguiente del nodo viejo, y las tres salidas comparten el mismo embedding y la misma escritura de versión. El padre de la versión es el `version_id` anterior. Si alguien guardara ahí el `node_id`, el viaje en el tiempo apuntaría al objeto y no a la versión. El modo `link` crea la relación después de persistir; `new_version` no la crea, porque no hay un segundo nodo.

Fragmento (`memory/src/main.py`, el corte del casi-duplicado y la elección de nodo, seguidos):

```python
if request.node_id is None and request.on_duplicate != "force_new":
    candidates = await vector_repo.search(vector, limit=1)
    if candidates and candidates[0].score >= settings.DEDUP_SIMILARITY_THRESHOLD:
        candidate_id = UUID(candidates[0].id)
        candidate_ver = await db_repo.get_latest_node_version(candidate_id, include_archived=False)
        if candidate_ver:
            duplicate_of = candidate_id
            duplicate_score = candidates[0].score

# Generar UUIDv7 (ordenable temporalmente) si es un nodo nuevo; reutilizar el node_id
# provisto explícitamente, o el del duplicado detectado si on_duplicate="new_version".
if request.node_id is not None:
    node_id = request.node_id
elif duplicate_of is not None and request.on_duplicate == "new_version":
    node_id = duplicate_of
else:
    node_id = new_id()
```

La versión se numera justo después: `next_version` es 1 si no hay versión previa y, si la hay, esa versión más uno. `parent_version_id` copia el `version_id` de la previa.

[[PENDIENTE: ¿qué cambiarías de esta decisión? Escribe con tus palabras por qué el umbral quedó en 0,92 y por qué el default es `link` y no `new_version`. El plan ya anotó una medición en `plan/NOTAS.md`; contrástala con lo que tú defenderías en la entrega.]]

### 2. Reranking del contexto GraphRAG

**Archivo.** `memory/src/application/services/context_builder.py`, clase `ContextBuilderService`.

**Métodos.** `build_context(query, limit=5, depth=1)` y `_recency_score(created_at)`. Los pesos por defecto están en el constructor y se repiten en `memory/src/config.py`: similitud 0,50, importancia 0,20, recencia 0,15, confianza 0,15, vida media 30 días, decaimiento del grafo 0,7. La línea temporal corta a `_MAX_TIMELINE_ENTRIES = 5`.

```mermaid
classDiagram
    class ContextBuilderService {
        +weight_similarity
        +weight_importance
        +weight_recency
        +weight_confidence
        +recency_halflife_days
        +graph_expansion_decay
        +build_context(query, limit, depth) ContextBundle
        +_recency_score(created_at) float
    }
    class EmbeddingPort {
        <<puerto>>
        +embed_query(query)
    }
    class VectorStorePort {
        <<puerto>>
        +search(vector, limit)
    }
    class DatabasePort {
        <<puerto>>
        +query_relations_recursive(seed_id, max_depth)
        +get_latest_node_version(node_id)
    }
    class ContextBundle {
        +query
        +fragments
        +timeline
        +relations_summary
    }
    class ContextFragment {
        +citation_label
        +node_id
        +version
        +score
        +via_graph
    }
    ContextBuilderService --> EmbeddingPort
    ContextBuilderService --> VectorStorePort
    ContextBuilderService --> DatabasePort
    ContextBuilderService --> ContextBundle
    ContextBundle *-- ContextFragment
```

El contrato `ContextBundle` también sale en `docs/uml/generated/python/classes_schemas.puml`. La clase del servicio sale en `classes_memory.puml`. Ambos SVG están en [/diagrams?d=1.2](/diagrams?d=1.2) y [/diagrams?d=3.4](/diagrams?d=3.4).

**Por qué este trozo se complica.** Hay tres listas que no se pueden mezclar sin cuidado: las semillas del vector, los nodos que solo aparecen al caminar el grafo y los fragmentos que sobreviven al corte `limit`. Una semilla entra con `via_graph = false`. La expansión puede subir la similitud heredada de otro nodo (`similitud de la semilla × 0,7`); si el nodo ya era semilla, no le quita la marca de hallazgo directo. El nodo archivado desaparece porque `get_latest_node_version` no lo devuelve. Recién entonces se calcula el puntaje y se ordena. Las citas `n1`, `n2`, … se asignan después del corte, no antes: el número de cita es la posición final, no la de la búsqueda.

Fragmento (`memory/src/application/services/context_builder.py`):

```python
importance = ver.get("importance", 0.5)
confidence = ver.get("confidence", 0.5)
recency = self._recency_score(ver["created_at"])
score = (
    self.weight_similarity * similarity
    + self.weight_importance * importance
    + self.weight_recency * recency
    + self.weight_confidence * confidence
)
```

`_recency_score` es `0.5 ** (edad_en_días / recency_halflife_days)`. A los 30 días el factor vale 0,5. Si la vida media es ≤ 0, la función devuelve 1,0.

[[PENDIENTE: ¿qué cambiarías de esta decisión? Justifica los cuatro pesos. El comentario del código dice que deben sumar aproximadamente 1 y que eso no se valida: ¿lo dejarías así?]]

### 3. Bucle de turno del asistente: reintento y reversión

**Archivo.** `agents/src/infrastructure/adapters/claude_personal_agent.py`, clase `ClaudePersonalAgent`, método `stream_reply`. El flujo de decisiones ya está dibujado en [/diagrams?d=4.3](/diagrams?d=4.3). Las clases del servicio, en `docs/uml/generated/python/classes_agents.puml` y en [/diagrams?d=3.4](/diagrams?d=3.4).

**Clases y funciones.**

| Símbolo | Papel |
|---|---|
| `PersonalAgentPort` | Puerto. `stream_reply` devuelve eventos. `agents/src/application/ports/personal_agent.py`. |
| `ClaudePersonalAgent` | El bucle. `_MAX_JSON_RETRIES = 2`. `_request_params` arma modelo, prompt, herramientas y fallbacks. |
| `AssistantToolbox.execute` | Corre en paralelo las herramientas de una ronda. Nunca lanza hacia el bucle. |
| `Conversation` | `messages` es lo que se reenvía al proveedor. `transcript` es lo que ve la persona, y solo se escribe en `finish`. |
| `rollback` | Borra `conversation.messages[checkpoint:]` y marca el turno como asentado. |
| `TurnRestarted` | Avisa al cliente que descarte el texto parcial y el bucle sigue, sin haber cerrado un `tool_use`. |
| `TurnFailed` / `TurnFinished` | Cierran. `TurnFinished` recién entonces anexa la transcripción. |

```mermaid
classDiagram
    class PersonalAgentPort {
        <<puerto>>
        +stream_reply(conversation, user_text)
        +model_name
    }
    class ClaudePersonalAgent {
        -_model
        -_max_tool_rounds
        -_toolbox
        +stream_reply(conversation, user_text)
        -_request_params(conversation)
    }
    class AssistantToolbox {
        +specs
        +resolve(name) ToolSpec
        +execute(name, raw_input) ToolOutcome
    }
    class Conversation {
        +id
        +messages
        +transcript
        +started_at
    }
    class ConversationStorePort {
        <<puerto>>
        +get(conversation_id)
        +save(conversation)
    }
    PersonalAgentPort <|.. ClaudePersonalAgent
    ClaudePersonalAgent --> AssistantToolbox
    ClaudePersonalAgent --> Conversation
    ConversationStorePort --> Conversation : save al cerrar el turno
```

Quien persiste es `assistant_chat`, al terminar el generador (`agents/src/api/assistant_router.py`), no el agente. Si el bucle revirtió `messages` y no llamó a `finish`, el almacén no se queda con un turno a medias.

**Por qué este trozo se complica.** El historial que ve Claude es solo-anexar y tiene que ser reenviable, firmas incluidas. Por eso un fallo no se «arregla» tapando un mensaje: se corta desde el checkpoint que se tomó antes de añadir el texto del usuario (`checkpoint = len(conversation.messages)`). Hay tres salidas distintas y no equivalentes:

| Situación | Qué hace el bucle |
|---|---|
| `ValueError` al leer el JSON de una herramienta, y aún no se superaron 2 reintentos | Emite `TurnRestarted` y vuelve a pedir. No ejecuta la herramienta. |
| El mismo error una vez más, error de API, `refusal`, `tool_use` con `stop_reason == "max_tokens"`, o `rounds >= max_tool_rounds` (default 10) | `rollback()` y `TurnFailed`. |
| El cliente cierra el generador a mitad | El `finally` borra desde el checkpoint si nadie marcó `settled`. |
| `pause_turn` o una ronda con herramientas válidas | Sigue. Las herramientas de la ronda van en un solo mensaje de usuario. |

`web_search` y `web_fetch` no pasan por `AssistantToolbox`: las anuncia `_SERVER_WEB_TOOLS` y las corre la API, con `max_uses` 5.

Fragmento (`agents/src/infrastructure/adapters/claude_personal_agent.py`). Primero el cierre explícito:

```python
def rollback() -> None:
    nonlocal settled
    settled = True
    del conversation.messages[checkpoint:]
```

Y el cierre si el generador se interrumpe, al final de `stream_reply`:

```python
finally:
    # El cliente cortó la conexión (o algo inesperado interrumpió el generador) a mitad
    # de turno: se deshace para que el historial nunca quede con un turno a medias.
    if not settled:
        del conversation.messages[checkpoint:]
```

El reintento acotado está en el `except ValueError` del mismo bucle: `json_retries` sube y, si pasa de `_MAX_JSON_RETRIES`, se llama a este mismo `rollback`.

[[PENDIENTE: ¿qué cambiarías de esta decisión? Revertir desde el checkpoint borra también el mensaje del usuario en `messages`. La transcripción tampoco lo guarda, porque `finish` no llegó a correr. ¿Es lo que quieres que recuerde la siguiente pregunta?]]

### Qué no entra en este zoom

El grafo Planner–Executor–Reviewer (`agents/src/domain/planner/agent_graph.py`) también reintenta, con otro tope: `max_retries` 3 y vuelta a `plan_step`. Es otro bucle, el de una meta, no el del chat. Su clase ya está en el tercer SVG de [/diagrams?d=1.2](/diagrams?d=1.2). Meterlo aquí duplicaría ese dibujo.

[[PENDIENTE: ¿qué cambiarías de esta decisión? Si tu entrega solo puede enseñar un bucle, ¿te quedas con el del asistente o con el del grafo, y qué pierde el lector con la opción que descartas?]]

## Referencias

- Brown, Simon. *The C4 model for visualising software architecture*. Nivel de código. https://c4model.com/diagrams/code
- Diagramas ya publicados: [/diagrams?d=1.2](/diagrams?d=1.2), [/diagrams?d=3.4](/diagrams?d=3.4), [/diagrams?d=4.3](/diagrams?d=4.3).
- Ingeniería inversa: `docs/uml/generated/python/classes_memory.puml`, `docs/uml/generated/python/classes_agents.puml`, `docs/uml/generated/python/classes_schemas.puml`, `docs/uml/generated/typescript/dashboard.puml`, y el resto listado en `docs/uml/README.md`.
- Archivos del repositorio en los que se basa: `memory/src/main.py`, `memory/src/config.py`, `schemas/mindos_schemas/api/v1/memory_dto.py`, `memory/src/application/services/context_builder.py`, `agents/src/infrastructure/adapters/claude_personal_agent.py`, `agents/src/application/assistant/toolbox.py`, `agents/src/application/ports/personal_agent.py`, `agents/src/api/assistant_router.py`, `agents/src/domain/planner/agent_graph.py`, `agents/src/config.py`, `dashboard/src/content/diagrams/uml.ts`, `dashboard/src/content/diagrams/arquitectura.ts`, `plan/NOTAS.md`.

## Uso de IA

| Pregunta | Respuesta |
|---|---|
| ¿Qué herramienta se usó? | [[PENDIENTE: herramienta y modelo]] |
| ¿Para qué? | Generar la estructura y un primer borrador a partir del código y la documentación del repositorio. |
| ¿Qué cambió el equipo? | [[PENDIENTE: qué partes reescribiste, qué estaba mal o faltaba, qué decidiste distinto]] |
| ¿Quién lo revisó? | [[PENDIENTE: responsable]] lo reescribió; [[PENDIENTE: otra persona]] lo revisó. |
| ¿Qué partes son 100 % del equipo? | [[PENDIENTE]] |
