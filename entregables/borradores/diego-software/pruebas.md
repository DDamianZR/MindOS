# Pruebas

> **Borrador generado con IA — pendiente de revisión y reescritura por el equipo.**
> Este archivo es un punto de partida. Antes de entregarlo, la persona responsable lo revisa contra
> el sistema, lo reescribe con sus palabras, completa los `[[PENDIENTE: …]]` y borra este aviso.

| Campo | Valor |
|---|---|
| Proyecto | MindOS |
| Disciplina | Implementación y Pruebas |
| Responsable | Diego |
| Revisó | [[PENDIENTE]] |

## Carátula de versiones

| Versión | Fecha | Autor | Descripción del cambio |
|---|---|---|---|
| 0.1 | [[PENDIENTE: fecha]] | Borrador con IA | Estructura inicial y primer contenido a partir del repositorio. |
| 1.0 | [[PENDIENTE]] | [[PENDIENTE]] | [[PENDIENTE: qué reescribiste, corregiste o agregaste]] |

## Contenido

Los números de este borrador salen de leer los archivos de prueba. No salen de una corrida. El resultado y la fecha de ejecutarlos los pone el equipo.

[[PENDIENTE: resultado de la corrida y fecha]]

### Cómo se corren

Desde la raíz del repositorio, la configuración de `pyproject.toml` busca pruebas en `schemas`, `common`, `memory`, `agents`, `gateway`, `comms`, `mcp_server` y `telegram`, con `asyncio_mode = auto`. La marca `integration` es «pruebas que requieren servicios externos (Ollama, Postgres, Redis)».

```bash
pytest -m "not integration"
```

Ese comando es el que corre el job `lint-test` de `.github/workflows/ci.yml`.

WhatsApp es Node, no pytest. El script `test` de `whatsapp/package.json` es `node --test`. En CI se lanza con el directorio de trabajo `whatsapp/`:

```bash
npm test
```

El catálogo de diagramas se valida aparte, desde `dashboard/`:

```bash
node scripts/check-diagrams.mjs
```

El archivo es `dashboard/scripts/check-diagrams.mjs`. Lanzarlo desde la raíz no encuentra `scripts/check-diagrams.mjs`. El propio comentario del script dice que, sin argumentos, revisa las 8 categorías: forma de cada entrada, SVG en `public/` y que el Mermaid parsee. `EXPECTED` declara 14, 6, 13, 6, 8, 9, 8 y 14 diagramas en las categorías 1 a 8. Eso suma 78, y coincide con los `id` del catálogo. El job `dashboard` de CI no llama a este script: corre `tsc --noEmit`, `npm run lint` y `npm run build`. `dashboard/package.json` no define un script `test`.

[[PENDIENTE: ¿qué cambiarías de esta decisión? ¿Meterías `check-diagrams` al workflow, o lo dejas como comprobación local antes de tocar el catálogo?]]

### Cuántas hay

Conté funciones cuyo nombre empieza por `test_` en la columna 0 de cada `test_*.py` (no hay métodos de prueba dentro de una clase). `schemas/` está en `testpaths` y no tiene ningún archivo de esos.

| Servicio | Funciones `test_*` |
|---|---|
| `memory/` | 94 |
| `agents/` | 131 |
| `gateway/` | 35 |
| `telegram/` | 24 |
| `mcp_server/` | 21 |
| `comms/` | 9 |
| `common/` | 4 |
| `schemas/` | 0 |
| **Total Python** | **318** |

Pytest recoge más de una función cuando hay `@pytest.mark.parametrize` o un fixture con `params`. Esos multiplicadores, leídos de los decoradores:

| Dónde | Qué multiplica | Ítems de más |
|---|---|---|
| `agents/tests/test_routines.py` | 8 + 3 + 5 casos en tres funciones | +13 |
| `telegram/tests/test_gateway_assistant.py` | 4 casos de `test_errores_http` | +3 |
| `agents/tests/test_assistant_toolbox.py` | 5 entradas inválidas | +4 |
| `agents/tests/test_assistant_router.py` | 5 combinaciones de proveedor | +4 |
| `agents/tests/test_anthropic_llm.py` | 5 textos JSON y 2 `stop_reason` | +5 |
| `gateway/tests/test_gateway.py` | 4 servicios en `test_service_routes_cover_expected_services` | +3 |
| `agents/tests/test_conversation_store_contract.py` | fixture `store`: `memory` y `postgres` | +1 |
| `agents/tests/test_usage_recorder_contract.py` | 5 funciones × fixture `memory`/`postgres` | +5 |
| `agents/tests/test_routine_store_contract.py` | 6 funciones × el mismo par de fixtures | +6 |

318 + 44 = **362 ítems** que esta cuenta estática espera que pytest recoja. No ejecuté `pytest --collect-only`.

De esos 362, **25** llevan la marca `integration` y `pytest -m "not integration"` los deja fuera:

| Origen de la marca | Ítems |
|---|---|
| Módulo entero: `test_pg_conversation_roundtrip.py` (3), `test_persistence_restart.py` (1), `test_minio_storage.py` (2), `test_tesseract_ocr.py` (2) | 8 |
| Una función: transcripción real en `test_faster_whisper_stt.py`, embeddings reales en `test_dedup.py` y `test_contradiction_detector.py`, reinicio del recorder y carrera de rutinas | 5 |
| Parámetro `postgres` de los tres contratos (1 + 5 + 6) | 12 |

362 − 25 = **337** ítems sin la marca. La carga perezosa de Whisper (`test_lazy_loading_does_not_load_the_model_until_first_transcription`) no está marcada y sí entra en los 337.

WhatsApp, con `node --test`: 4 pruebas en `whatsapp/tests/app.test.js` y 10 en `whatsapp/tests/message_utils.test.js`. **14** en total. No comparten runner con pytest.

[[PENDIENTE: resultado de la corrida y fecha. Anota aquí lo que impriman `pytest -m "not integration"`, `npm test` dentro de `whatsapp/` y `node scripts/check-diagrams.mjs` dentro de `dashboard/`. Si el número recogido no es 337, corrige la tabla y di qué caso sobraba o faltaba.]]

### Datos de prueba de cinco funciones

Entrada y resultado salen del propio test. El umbral 0,92 del primer renglón es `DEDUP_SIMILARITY_THRESHOLD` en `memory/src/config.py`. El test de contradicción baja ese otro umbral a 0 porque el embedding falso no acerca dos frases distintas; eso está escrito al inicio de `memory/tests/test_contradiction_detector.py`.

| Función | Entrada | Resultado esperado | Prueba |
|---|---|---|---|
| `ingest_knowledge` con `on_duplicate` por defecto (`link`) | Dos `POST /api/v1/memory/ingest` de tipo `note`, autor `damian`, mismo texto: «El servidor de producción corre Ubuntu con Traefik en el puerto 443.» Títulos distintos. | El primero responde 201 y `duplicate_of` nulo. El segundo responde 201, otro `node_id`, `duplicate_of` igual al primero, `duplicate_score` ≥ 0,92 y una sola relación `DUPLICATE_OF` hacia el original. | `memory/tests/test_dedup.py` → `test_default_link_mode_creates_duplicate_of_relation` |
| `ContradictionDetectorService.check_node_for_contradictions`, disparado al ingerir | Dos `fact`: «El puerto configurado es 443.» y «El puerto configurado es 8080.» LLM de prueba que siempre dice `contradicts: true`, confianza 0,9. Umbral de similitud forzado a 0. | El segundo nodo tiene una arista `CONTRADICTS` hacia el primero y el bus publicó `com.mindos.memory.contradiction.detected`. Las mismas frases como `note` no llaman al LLM (`calls == 0`). | `memory/tests/test_contradiction_detector.py` → `test_on_ingest_detects_contradiction_and_creates_relation` y `test_notes_do_not_trigger_contradiction_check` |
| `ContextBuilderService.build_context` | Consulta `"consulta"`, `limit=2`, `depth=0`. Dos semillas con similitud 0,8. Importancia 0,95 («Decisión crítica de arquitectura») y 0,05 («Nota trivial»). | Dos fragmentos. El de importancia 0,95 queda primero y su `score` es mayor. | `memory/tests/test_context_builder.py` → `test_high_importance_node_ranks_above_low_importance_node` |
| `ClaudePersonalAgent.stream_reply` | Mensaje `"Hola"` y la primera llamada a la API lanza `AuthenticationError` (401). Conversación vacía. | Un solo evento `error`. El mensaje contiene `ANTHROPIC_API_KEY`. `messages` y `transcript` siguen vacíos. | `agents/tests/test_claude_personal_agent.py` → `test_api_error_ends_the_turn_with_a_readable_message_and_rolls_history_back` |
| `CapabilityExecutor.execute_step` | Capacidad `delete_all_memory`, `requires_approval=True`, endpoint `/api/v1/memory/wipe`. Inputs `{}`. `reply_to` de WhatsApp. Cualquier HTTP del cliente de prueba sería un fallo del test. | `status == "pending_approval"` y el texto habla de aprobación. No hay `POST` al servicio. | `agents/tests/test_capability_executor.py` → `test_capability_requiring_approval_pauses_without_dispatching` |

El mismo ejecutor, en `test_capability_requiring_approval_persists_a_resolvable_approval_request`, guarda `inputs == {"confirm": "yes"}`, `status == "pending"` y el `reply_to` del canal. Esa fila no cambia la decisión de pausar: muestra qué queda para resolver después.

[[PENDIENTE: ¿qué cambiarías de esta decisión? Estas cinco filas cubren el camino feliz del mecanismo. ¿Añadirías la fila de `on_duplicate=new_version` (versión 2, sin `DUPLICATE_OF`) o la de un JSON de herramienta ilegible?]]

### Aceptación, CU-01 a CU-05

Formato Dado / Cuando / Entonces. Los identificadores CU-02 y CU-05 no están numerados en el diagrama de casos de uso ([/diagrams?d=1.1](/diagrams?d=1.1)). Aquí CU-02 es consultar la memoria y CU-05 es explicar un nodo o un episodio, porque son los otros dos recorridos que el código ya prueba de punta a punta dentro de un servicio. CU-01, CU-03 y CU-04 son los que nombra el encargo.

[[PENDIENTE: si el artefacto de requerimientos ya nombró CU-02 y CU-05 de otra forma, sustituye estos títulos y reescribe los escenarios. No entregues dos catálogos.]]

#### CU-01 Capturar conocimiento

|  |  |
|---|---|
| Dado | Un `MessageReceivedEvent` de WhatsApp, `message_id` `wamid.123`, remitente `5215512345678`, texto «El puerto configurado es 443.», sin medio. |
| Cuando | `IngestionPipelineService.handle_event` lo procesa. |
| Entonces | La búsqueda de esa frase encuentra un nodo cuyo contenido incluye `443`, y la procedencia del primer eslabón tiene `kind` `whatsapp` y `raw_ref` `wamid.123`. |

Automatizada: `memory/tests/test_ingestion_pipeline.py` → `test_plain_text_message_is_ingested_with_provenance`.

|  |  |
|---|---|
| Dado | El mismo texto ya ingerido una vez. |
| Cuando | Se ingiere otra vez sin `on_duplicate` (el default es `link`). |
| Entonces | Hay un nodo nuevo, `duplicate_of` apunta al primero y existe `DUPLICATE_OF`. |

Automatizada: `memory/tests/test_dedup.py` → `test_default_link_mode_creates_duplicate_of_relation`.

A mano, y sin prueba automática que abra el teléfono: enviar la nota desde WhatsApp o desde Capturar en la consola y verla en la memoria con la fuente correcta. El puente real y Baileys no entran en `node --test`; ese paquete solo cubre `/health`, `/send` y la forma de `toInboundPayload` (`whatsapp/tests/`).

[[PENDIENTE: resultado de la corrida y fecha. Y anota si en la prueba manual la nota tardó en aparecer: el pipeline es asíncrono, detrás de Redis.]]

#### CU-02 Consultar la memoria

|  |  |
|---|---|
| Dado | Dos nodos con la misma similitud vectorial y distinta importancia (0,95 y 0,05). |
| Cuando | `build_context("consulta", limit=2, depth=0)`. |
| Entonces | El fragmento de importancia alta queda primero. |

Automatizada: `memory/tests/test_context_builder.py` → `test_high_importance_node_ranks_above_low_importance_node`.

|  |  |
|---|---|
| Dado | La única semilla que devuelve el vector está archivada (`get_latest_node_version` no la devuelve). |
| Cuando | Se pide el contexto. |
| Entonces | `fragments` es una lista vacía. |

Automatizada: `test_archived_node_excluded_from_context` en el mismo archivo.

A mano: en la consola, preguntar algo que ya esté guardado y comprobar que la respuesta cita `n1`, `n2`, … El armado del paquete está automatizado; la pantalla, no.

[[PENDIENTE: ¿qué cambiarías de esta decisión? ¿La aceptación de «consultar» debe exigir citas visibles en la consola, o basta con el `ContextBundle` del API?]]

#### CU-03 Preguntar al asistente

|  |  |
|---|---|
| Dado | Una conversación vacía y la API de Claude respondiendo 401. |
| Cuando | El dueño manda «Hola». |
| Entonces | El turno termina en error legible, el historial no gana mensajes y la transcripción sigue vacía. |

Automatizada, con doble de la API: `agents/tests/test_claude_personal_agent.py` → `test_api_error_ends_the_turn_with_a_readable_message_and_rolls_history_back`.

|  |  |
|---|---|
| Dado | Una conversación que ya está en `_busy_conversations`. |
| Cuando | Llega otro `POST /api/v1/agents/assistant/chat` con ese `conversation_id`. |
| Entonces | La respuesta es 409. |

Automatizada: `agents/tests/test_assistant_router.py` → `test_a_second_message_while_the_first_is_still_streaming_is_rejected`.

|  |  |
|---|---|
| Dado | Telegram recibe 409 del Gateway para una conversación conocida. |
| Cuando | El canal pide la respuesta. |
| Entonces | El servicio lanza `ConversationBusyError`. El texto que ve la persona es el de «Sigo respondiendo tu mensaje anterior…» (`conversation_service.py`). |

El 409 está parametrizado en `telegram/tests/test_gateway_assistant.py` → `test_errores_http`. El texto `BUSY` lo cubre `telegram/tests/test_conversation_service.py`.

A mano: un turno de verdad contra la API de Claude. El plan deja esa verificación pendiente de una API key real (`plan/README.md`, fase 7, F7-T7). También a mano: que un `user_id` fuera de `TELEGRAM_ALLOWED_USER_IDS` reciba el rechazo y no una respuesta del modelo.

[[PENDIENTE: resultado de la corrida y fecha, incluida una pregunta real al asistente si ya hay clave. Si no la hay, escribe que este escenario sigue a mano y por qué.]]

#### CU-04 Resolver una aprobación

|  |  |
|---|---|
| Dado | Una capacidad con `requires_approval` y un paso que la nombra. |
| Cuando | El ejecutor corre el paso. |
| Entonces | El estado es `pending_approval` y no sale ningún HTTP al proveedor. |

Automatizada: `agents/tests/test_capability_executor.py` → `test_capability_requiring_approval_pauses_without_dispatching`.

|  |  |
|---|---|
| Dado | Una aprobación pendiente. |
| Cuando | `POST /api/v1/approvals/{id}/resolve` con `approved: true` y, otra vez, el mismo POST. |
| Entonces | La primera respuesta es 200, `executed` verdadero y `status` `approved`. La segunda es 409. El episodio queda `completed`. |
| Cuando | El mismo alta con `approved: false`. |
| Entonces | 200, `executed` falso, `status` `rejected`, y el episodio queda `rejected`. |

Automatizada: `agents/tests/test_approvals_router.py` → `test_resolving_approved_dispatches_the_deferred_capability_and_closes_episode` y `test_resolving_rejected_does_not_dispatch`.

|  |  |
|---|---|
| Dado | Una petición al Gateway con `X-Api-Key` de servicio. |
| Cuando | `POST /api/v1/approvals/abc/resolve`. |
| Entonces | 403, el detalle menciona a una persona y el servicio interno no recibe la ruta. Con el JWT del login, el mismo POST sí se reenvía. |

Automatizada: `gateway/tests/test_human_only.py` → `test_service_key_cannot_resolve_an_approval_or_activate_or_create_a_routine` y `test_a_person_with_a_session_can`.

A mano: abrir la bandeja en la consola, aprobar una solicitud que de verdad haya pausado una meta y leer el episodio en el visor. El router se prueba con la app en proceso; el clic de la bandeja, no.

[[PENDIENTE: ¿qué cambiarías de esta decisión? La prueba de «aprobar» usa una capacidad sin URL y acepta un resultado que contiene «Simulación». ¿Eso te sirve como aceptación o exiges un proveedor real?]]

#### CU-05 Explicar cómo se llegó a un nodo o a un episodio

|  |  |
|---|---|
| Dado | Un nodo con evidencia directa y procedencia, o una cadena de varios niveles, o un episodio con pasos. |
| Cuando | `GET /api/v1/thinking/explain/{node_id}` o `GET /api/v1/thinking/explain/episode/{episode_id}`. |
| Entonces | La evidencia directa trae la fuente; la cadena se anida; las relaciones que no son de sustento no entran; la narración del episodio sigue el orden de los pasos. Un id desconocido responde 404. |

Automatizada en `memory/tests/test_explainability.py`:

| Escenario | Prueba |
|---|---|
| Evidencia directa con procedencia | `test_explain_returns_direct_evidence_with_provenance` |
| Cadena anidada | `test_explain_nests_multi_level_evidence_chain` |
| Ignora tipos de relación que no sustentan | `test_explain_ignores_irrelevant_relation_types` |
| Incluye episodios que citaron el nodo | `test_explain_includes_episodes_that_cited_the_node` |
| Narra los pasos en orden | `test_explain_episode_narrates_steps_in_order` |
| 404 si no existe | `test_explain_returns_404_for_unknown_node_or_episode` |

A mano: abrir el visor de razonamiento de la consola sobre un nodo que el asistente acaba de citar y comprobar que la narración coincide con el episodio. La ruta está cubierta; la pantalla, no.

[[PENDIENTE: resultado de la corrida y fecha. Y decide si la aceptación de CU-05 se da por cumplida con estos seis tests o si exiges el recorrido en el navegador.]]

### Qué queda fuera de esta aceptación

No hay un test que recorra WhatsApp real → Redis → Postgres → consola en un solo proceso. El pipeline, el deduplicado, el Gateway y la bandeja se prueban por separado, con dobles. Eso alcanza para el mecanismo. No sustituye la pasada manual de los cinco casos en el stack encendido.

[[PENDIENTE: ¿qué cambiarías de esta decisión? ¿Agregarías una prueba de aceptación automatizada de punta a punta, o dejas los cinco recorridos de pantalla como guion manual de la demo?]]

## Referencias

- North, Dan. «Introducing BDD». El formato Dado / Cuando / Entonces es el de esa especificación por ejemplos. [[PENDIENTE: si el PDF del curso pide otra ficha (Sommerville, Pressman, ISTQB), sustituye esta cita]]
- `pyproject.toml` (marcador `integration` y `testpaths`); `.github/workflows/ci.yml`; `whatsapp/package.json`; `dashboard/scripts/check-diagrams.mjs`; `dashboard/package.json`.
- Pruebas citadas: `memory/tests/test_dedup.py`, `memory/tests/test_contradiction_detector.py`, `memory/tests/test_context_builder.py`, `memory/tests/test_ingestion_pipeline.py`, `memory/tests/test_explainability.py`, `agents/tests/test_claude_personal_agent.py`, `agents/tests/test_assistant_router.py`, `agents/tests/test_capability_executor.py`, `agents/tests/test_approvals_router.py`, `gateway/tests/test_human_only.py`, `telegram/tests/test_gateway_assistant.py`, `telegram/tests/test_conversation_service.py`, `whatsapp/tests/app.test.js`, `whatsapp/tests/message_utils.test.js`.
- Código que las pruebas fijan: `memory/src/config.py`, `memory/src/main.py`, `memory/src/application/services/contradiction_detector.py`, `memory/src/application/services/context_builder.py`, `memory/src/api/thinking_router.py`, `agents/src/infrastructure/adapters/claude_personal_agent.py`, `agents/src/domain/executor/capability_executor.py`, `agents/src/api/approvals_router.py`, `gateway/src/main.py`, `plan/README.md`.
- Diagrama de casos: [/diagrams?d=1.1](/diagrams?d=1.1).

## Uso de IA

| Pregunta | Respuesta |
|---|---|
| ¿Qué herramienta se usó? | [[PENDIENTE: herramienta y modelo]] |
| ¿Para qué? | Generar la estructura y un primer borrador a partir del código y la documentación del repositorio. |
| ¿Qué cambió el equipo? | [[PENDIENTE: qué partes reescribiste, qué estaba mal o faltaba, qué decidiste distinto]] |
| ¿Quién lo revisó? | [[PENDIENTE: responsable]] lo reescribió; [[PENDIENTE: otra persona]] lo revisó. |
| ¿Qué partes son 100 % del equipo? | [[PENDIENTE]] |
