# Pruebas

> **Borrador generado con IA — pendiente de revisión y reescritura por el equipo.**
> Este archivo es un punto de partida. Antes de entregarlo, la persona responsable lo revisa contra
> el sistema, lo reescribe con sus palabras, completa los `[[PENDIENTE: …]]` y borra este aviso.

| Campo | Valor |
|---|---|
| Proyecto | MindOS |
| Disciplina | Implementación y Pruebas |
| Responsable | Israel |
| Revisó | [[PENDIENTE]] |

## Carátula de versiones

> **Eq Zero Tokens · MindOS**  
> **Documento:** 5.2 Datos de prueba y pruebas de aceptación  
> **Historial de revisiones**
>
> 🟩 **I4 · Israel Arguello** (aportación 4 de 4): Código, repositorio de versiones y pruebas

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Israel Arguello (con IA) |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Israel Arguello (con IA) |

## Contenido

Las pruebas automáticas se corren con `pytest -m "not integration"` (Python) y `npm test` (WhatsApp); GitHub Actions las corre en cada push.

<!-- word-table: caption=Resultado de las pruebas automáticas (10/12/2026); widths=4.0,5.0,7.4 -->
| Conjunto | Comando | Resultado |
|---|---|---|
| Servicios en Python | `pytest -m "not integration"` | 368 pasan, 2 omitidas, 0 fallan |
| Puente de WhatsApp | `npm test` | 14 pasan, 0 fallan |

Las 23 pruebas de integración no se corrieron porque necesitan PostgreSQL, Redis y Ollama encendidos.

<!-- word-table: caption=Datos de prueba de las funciones más importantes; widths=3.2,7.0,6.2 -->
| Función | Entrada | Resultado esperado |
|---|---|---|
| Duplicados | Dos notas con el texto «El servidor de producción corre Ubuntu con Traefik en el puerto 443.» | La segunda queda como duplicado de la primera. |
| Contradicciones | Hechos «El puerto configurado es 443.» y «El puerto configurado es 8080.» | El segundo queda con «contradice» hacia el primero. |
| Orden del contexto | Dos notas igual de parecidas, importancia 0.95 y 0.05. | Primero la de 0.95. |
| Turno del asistente | «Hola» con una clave de API inválida. | Un solo aviso de error; la conversación queda vacía. |
| Acción sensible | «Borrar toda la memoria», marcada como sensible. | Queda pendiente y no se ejecuta. |
| Horario de rutina | «0 9 * * 1» y «mañana a las 9». | El primero se describe como «Cada lunes a las 9:00»; el segundo se rechaza. |

Los datos de demostración son la memoria de un estudiante de la ESCOM (notas, proyectos, tres versiones de un objetivo, dos contradicciones, decisiones y dos rutinas) y se cargan con un script.

<!-- word-table: caption=Estado de las pruebas de aceptación; widths=3.4,9.6,3.4 -->
| Prueba | Prueba automática que la cubre | Resultado |
|---|---|---|
| PA-01.1 | `test_plain_text_message_is_ingested_with_provenance` | Pasa |
| PA-01.3 | `test_image_message_is_stored_and_ocr_extracted_text_is_appended` | Pasa |
| PA-01.4 | `test_default_link_mode_creates_duplicate_of_relation` | Pasa |
| PA-02.1 | `test_high_importance_node_ranks_above_low_importance_node` | Pasa |
| PA-02.4 | `test_archived_node_excluded_from_context` | Pasa |
| PA-03.1 | `test_chat_streams_a_full_turn_as_server_sent_events` | Pasa |
| PA-03.5 | `test_a_second_message_while_the_first_is_still_streaming_is_rejected` | Pasa |
| PA-04.1 | `test_resolving_approved_dispatches_the_deferred_capability_and_closes_episode` | Pasa |
| PA-04.2 | `test_resolving_rejected_does_not_dispatch` | Pasa |
| PA-04.3 | `test_service_key_cannot_resolve_an_approval_or_activate_or_create_a_routine` | Pasa |
| PA-05.2 | `test_tool_creates_a_pending_routine_that_does_not_run_when_overdue` | Pasa |
| PA-05.3 | `test_tool_rejects_an_invalid_cron_without_saving` | Pasa |
| PA-05.4 | `test_activated_routine_runs_with_the_demo_agent_and_saves_the_text` | Pasa |
| PA-01.2, 01.5, 01.6, 02.2, 02.3, 03.2 a 03.4, 04.4, 05.1 | Se prueban a mano en la consola con los datos de demostración. | Por ejecutar |

## Referencias

- North, Dan. «Introducing BDD». El formato Dado / Cuando / Entonces es el de esa especificación por ejemplos. [[PENDIENTE: si el PDF del curso pide otra ficha (Sommerville, Pressman, ISTQB), sustituye esta cita]]
- `pyproject.toml` (marcador `integration` y `testpaths`); `.github/workflows/ci.yml`; `whatsapp/package.json`; `dashboard/package.json`.
- Pruebas citadas: `memory/tests/test_dedup.py`, `memory/tests/test_contradiction_detector.py`, `memory/tests/test_context_builder.py`, `memory/tests/test_ingestion_pipeline.py`, `memory/tests/test_explainability.py`, `agents/tests/test_claude_personal_agent.py`, `agents/tests/test_assistant_router.py`, `agents/tests/test_capability_executor.py`, `agents/tests/test_approvals_router.py`, `gateway/tests/test_human_only.py`, `telegram/tests/test_gateway_assistant.py`, `telegram/tests/test_conversation_service.py`, `whatsapp/tests/app.test.js`, `whatsapp/tests/message_utils.test.js`.
- Código que las pruebas fijan: `memory/src/config.py`, `memory/src/main.py`, `memory/src/application/services/contradiction_detector.py`, `memory/src/application/services/context_builder.py`, `memory/src/api/thinking_router.py`, `agents/src/infrastructure/adapters/claude_personal_agent.py`, `agents/src/domain/executor/capability_executor.py`, `agents/src/api/approvals_router.py`, `gateway/src/main.py`, `plan/README.md`.
- Diagrama de casos: [diagrama «Casos de uso»](/diagrams?d=casos-de-uso-general).

## Uso de IA

| Pregunta | Respuesta |
|---|---|
| ¿Qué herramienta se usó? | Claude (Anthropic) en Claude Code. |
| ¿Para qué? | Generar la estructura y un primer borrador a partir del código y la documentación del repositorio. En la versión 1.0, reescribirlo con el formato que pide la profesora. |
| ¿Qué cambió el equipo? | [[PENDIENTE: qué partes reescribiste, qué estaba mal o faltaba, qué decidiste distinto]] |
| ¿Quién lo revisó? | [[PENDIENTE: responsable]] lo reescribió; [[PENDIENTE: otra persona]] lo revisó. |
| ¿Qué partes son 100 % del equipo? | [[PENDIENTE]] |
