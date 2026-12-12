# 5.2 Datos de prueba, pruebas automáticas y de aceptación

| Campo | Valor |
|---|---|
| Proyecto | MindOS |
| Equipo | Zero Tokens (Grupo 4BV1, ESCOM-IPN) |
| Disciplina | Implementación y pruebas |
| Responsable | Israel Arguello Ruelas y Diego Damian Canales Zendreros |
| Revisó | Equipo Zero Tokens |

## Carátula de versiones

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador asistido con IA a partir del código y del plan. | Israel Arguello |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Israel Arguello |
| 10/12/2026 | 1.1 | Versión resumida y diagramas con una plantilla común; redacción asistida con IA. | Diego Canales |

## Contenido

Las pruebas automáticas se corren con pytest -m "not integration" (Python) y npm test (WhatsApp); GitHub Actions las corre en cada push.

**Tabla 33. Resultado de las pruebas automáticas (11/12/2026)**

| Conjunto | Comando | Resultado |
|---|---|---|
| Servicios en Python | pytest -m "not integration" | 368 pasan, 2 omitidas, 23 deseleccionadas, 0 fallan |
| Puente de WhatsApp | npm test | 14 pasan, 0 fallan |

Las 23 pruebas de integración no se corrieron porque necesitan PostgreSQL, Redis y Ollama encendidos.

**Tabla 34. Datos de prueba de las funciones más importantes**

| Función | Entrada | Resultado esperado |
|---|---|---|
| Duplicados | Dos notas con el texto «El servidor de producción corre Ubuntu con Traefik en el puerto 443.» | La segunda queda como duplicado de la primera. |
| Contradicciones | Hechos «El puerto configurado es 443.» y «El puerto configurado es 8080.» | El segundo queda con «contradice» hacia el primero. |
| Orden del contexto | Dos notas igual de parecidas, importancia 0.95 y 0.05. | Primero la de 0.95. |
| Turno del asistente | «Hola» con una clave de API inválida. | Un solo aviso de error; la conversación queda vacía. |
| Acción sensible | «Borrar toda la memoria», marcada como sensible. | Queda pendiente y no se ejecuta. |
| Horario de rutina | «0 9 * * 1» y «mañana a las 9». | El primero se describe como «Cada lunes a las 9:00»; el segundo se rechaza. |

Los datos de demostración son la memoria de un estudiante de la ESCOM (notas, proyectos, tres versiones de un objetivo, dos contradicciones, decisiones y dos rutinas) y se cargan con un script.

**Tabla 35. Estado de las pruebas de aceptación**

| Prueba | Prueba automática que la cubre | Resultado |
|---|---|---|
| PA-01.1 | test_plain_text_message_is_ingested_with_provenance | Pasa |
| PA-01.3 | test_image_message_is_stored_and_ocr_extracted_text_is_appended | Pasa |
| PA-01.4 | test_default_link_mode_creates_duplicate_of_relation | Pasa |
| PA-02.1 | test_high_importance_node_ranks_above_low_importance_node | Pasa |
| PA-02.4 | test_archived_node_excluded_from_context | Pasa |
| PA-03.1 | test_chat_streams_a_full_turn_as_server_sent_events | Pasa |
| PA-03.5 | test_a_second_message_while_the_first_is_still_streaming_is_rejected | Pasa |
| PA-04.1 | test_resolving_approved_dispatches_the_deferred_capability_and_closes_episode | Pasa |
| PA-04.2 | test_resolving_rejected_does_not_dispatch | Pasa |
| PA-04.3 | test_service_key_cannot_resolve_an_approval_or_activate_or_create_a_routine | Pasa |
| PA-05.2 | test_tool_creates_a_pending_routine_that_does_not_run_when_overdue | Pasa |
| PA-05.3 | test_tool_rejects_an_invalid_cron_without_saving | Pasa |
| PA-05.4 | test_activated_routine_runs_with_the_demo_agent_and_saves_the_text | Pasa |
| PA-01.2 | dashboard/src/app/(dashboard)/capture/page.tsx (botón Guardar deshabilitado sin texto ni archivo) + Fig. 5 | Verificado en código e IU |
| PA-02.2 | agents/tests/test_assistant_toolbox.py::test_search_memory_with_no_results_says_so_instead_of_failing + search/page.tsx | Pasa |
| PA-02.3 | memory/tests/test_provenance.py::test_ingest_with_source_appears_in_provenance | Pasa |
| PA-03.2 | agents/tests/test_assistant_toolbox.py::test_save_memory_records_the_owner_as_author_and_the_agent_as_source | Pasa |
| PA-03.4 | agents/tests/test_claude_personal_agent.py::test_server_web_search_emits_web_sources_and_is_not_executed + v-asistente-web.png | Pasa |
| PA-04.4 | dashboard/src/app/(dashboard)/approvals/page.tsx («No hay nada esperando tu aprobación.») + Fig. 8 (13-aprobaciones.png) | Verificado en código e IU |
| PA-05.1 | agents/tests/test_routines.py::test_api_creates_an_active_routine_and_runs_it_on_demand | Pasa |
| PA-01.5 | Prueba manual de cola sin conexión en navegador (requiere desconexión de red real; no automatizable en pruebas unitarias) | Pendiente (manual en navegador) |
| PA-01.6 | Prueba manual con teléfono enlazado en WhatsApp/Baileys (traducción y /send cubiertos en whatsapp/tests/) | Pendiente (requiere teléfono real) |
| PA-03.3 | Verificación manual contra API real de Claude (comprobar que una pregunta normal no invoca save_memory sin pedirlo) | Pendiente (requiere API real de Claude) |

### Evidencia de requerimientos no funcionales (Tabla 31)

| ID | Requerimiento | Métrica y cómo se comprueba | Estado |
|---|---|---|---|
| RNF-01 | Máximo 120 peticiones por minuto por IP. | Desde la misma IP, la petición 121 en 60 s recibe 429. Prueba automática del Gateway. | Prueba automática (pasa) |
| RNF-02 | Ninguna petición espera más de 30 s a un servicio. | Timeouts verificados en gateway/src/main.py: timeout=30.0 s para clientes HTTP a servicios y 3.0 s para /health (streaming SSE con connect=10.0 s, read=None). | Cumple (verificado en código) |
| RNF-03 | La búsqueda responde en ≤ 2 s con los datos demo. | Diez búsquedas medidas contra el stack local con datos demo; todas ≤ 2 s. | Pendiente de medición en local (demo_escom.py excedió timeout de ingesta en este entorno) |
| RNF-10 | Un token alterado no da acceso. | 100 % de peticiones con token alterado responden 401. Pruebas del Gateway. | Prueba automática (pasa) |
| RNF-13 | Citas de memoria entre «» y web con título y sitio. | Reglas explícitas en agents/src/application/assistant/system_prompt.py («» para memoria; título y dominio entre paréntesis para web), verificadas en test_claude_personal_agent.py y capturas (10-asistente.png, v-asistente-web.png). | Pasa (pruebas y capturas) |
| RNF-14 | Toda vista a dos clics o menos. | Contar clics desde la barra hasta cada vista. Revisado en dashboard/src/components/TopNav.tsx: las 13 vistas están a un clic y Producción a dos (desde Diagramas). | Cumple (revisado en el código) |
| RNF-18 | La memoria completa no sale del equipo. | agents/src/infrastructure/adapters/claude_personal_agent.py solo envía system, tools, historial y los fragmentos recuperados por search_memory; nunca la memoria completa (verificado en test_claude_personal_agent.py). | Pasa (verificado en código y pruebas) |

### Comandos y verificación de calidad

```powershell
# Linter en todo el monorepo
ruff check .

# Pruebas unitarias y de contrato en Python (sin servicios externos)
pytest -m "not integration"

# Pruebas del puente de WhatsApp (dentro de whatsapp/)
npm test
```

![Ejecución de pruebas automáticas con pytest.](capturas/pruebas-pytest.png)

## Declaración de uso de IA

Usamos Claude (Anthropic) en Claude Code como apoyo para redactar los borradores iniciales a partir del código y del plan del proyecto y para sintetizar esta entrega; los diagramas finales de arquitectura, análisis y diseño se modelaron manualmente en StarUML. Los datos (requerimientos, reglas, pruebas y cifras) provienen del código y del repositorio, y el equipo revisó y validó cada artefacto antes de la entrega. Debido a que los cuatro integrantes trabajaron desde la cuenta de Diego en GitHub y Claude Code, la autoría individual de cada artefacto se registra en su carátula de versiones.
