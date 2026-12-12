# Modelo CRC

> **Borrador generado con IA — pendiente de revisión y reescritura por el equipo.**
> Este archivo es un punto de partida. Antes de entregarlo, la persona responsable lo revisa contra
> el sistema, lo reescribe con sus palabras, completa los `[[PENDIENTE: …]]` y borra este aviso.

| Campo | Valor |
|---|---|
| Proyecto | MindOS |
| Disciplina | Análisis |
| Responsable | Diego |
| Revisó | [[PENDIENTE]] |

## Carátula de versiones

> **Eq Zero Tokens · MindOS**  
> **Documento:** 3.4 Modelo CRC  
> **Historial de revisiones**
>
> 🟧 **D1 · Diego Canales** (aportación 1 de 4): Modelo CRC

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Diego Canales (con IA) |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Diego Canales (con IA) |

## Contenido

Tarjetas CRC (Clase, Responsabilidades, Colaboradores) como en el ejemplo de Ambler. Las sacamos de los sustantivos de CU-01 a CU-05. Cada fila es una tarjeta. Las tres primeras guardan datos; las demás hacen el trabajo. Varias pasaron casi igual al código: `Memoria` terminó siendo el servicio Memory y `ArmadorDeContexto` es `ContextBuilder`.

<!-- word-table: caption=Tarjetas CRC; widths=3.8,8.6,4.0 -->
| Clase | Responsabilidades | Colaboradores |
|---|---|---|
| **ObjetoCognitivo** | Saber qué es: nota, tarea, decisión, hecho…; saber cuál es su versión actual; archivarse sin borrarse; restaurarse si se archivó por error. | VersionDelObjeto, Relacion, Fuente |
| **VersionDelObjeto** | Guardar el texto de cada cambio; recordar cuál era la versión anterior; decir desde cuándo y hasta cuándo valió; guardar qué tan segura es la información. | ObjetoCognitivo, Fuente, Evidencia |
| **Relacion** | Unir dos objetos; decir qué tipo de unión es (apoya, contradice, viene de…); guardar hasta cuándo fue válida. | ObjetoCognitivo |
| **ServicioDeCaptura** | Recibir lo que llega por WhatsApp, Telegram, la consola o la CLI; sacar el texto de fotos, PDF y audios; mandar la nota a la memoria; proponer enlaces con notas parecidas; avisar al asistente si la nota era una pregunta. | Memoria, LectorDeArchivos, AsistentePersonal |
| **Memoria** | Guardar cada nota con su versión y su fuente; revisar si la nota ya estaba guardada; buscar notas por significado; avisar cuando se crea o cambia una nota. | ObjetoCognitivo, VersionDelObjeto, DetectorDeContradicciones |
| **DetectorDeContradicciones** | Comparar un hecho nuevo con los que se parecen; preguntarle al modelo si los dos pueden ser ciertos; marcar la contradicción con su explicación. | Memoria, Relacion |
| **ArmadorDeContexto** | Juntar las notas que sirven para una pregunta; ordenarlas por parecido, importancia y fecha; darle a cada nota una cita (n1, n2…). | Memoria, Relacion, AsistentePersonal |
| **AsistentePersonal** | Contestar lo que pregunta el usuario; citar las notas de donde saca la respuesta; usar herramientas: buscar, guardar, proponer rutinas; deshacer el turno si algo falla. | ArmadorDeContexto, Conversacion, Aprobacion |
| **Aprobacion** | Pausar una acción delicada hasta que el dueño la revise; ejecutarla si el dueño la aprueba; guardar quién la resolvió y cuándo. | AsistentePersonal, EpisodioDeRazonamiento |

## Referencias

- Ambler, Scott W. «CRC Model». *Agile Modeling*. https://agilemodeling.com/artifacts/crcModel.htm
- Diagramas ya publicados: [diagrama «Modelo de dominio»](/diagrams?d=dominio), [diagrama «Flujo del turno del asistente»](/diagrams?d=algoritmo-turno).
- Archivos del repositorio en los que se basa: `memory/src/application/services/ingestion_pipeline.py`, `memory/src/main.py`, `memory/src/config.py`, `memory/src/application/services/contradiction_detector.py`, `memory/src/application/services/context_builder.py`, `memory/src/application/services/explainability.py`, `memory/src/api/thinking_router.py`, `schemas/mindos_schemas/api/v1/memory_dto.py`, `agents/src/infrastructure/adapters/claude_personal_agent.py`, `agents/src/application/assistant/toolbox.py`, `agents/src/domain/executor/capability_executor.py`, `agents/src/domain/planner/agent_graph.py`, `agents/src/main.py`, `agents/src/api/assistant_router.py`, `agents/src/application/ports/conversation_store.py`, `agents/src/infrastructure/adapters/pg_conversation_store.py`, `agents/src/infrastructure/adapters/in_memory_conversation_store.py`, `agents/src/config.py`, `gateway/src/application/services/security.py`, `gateway/src/main.py`, `gateway/src/config.py`, `telegram/src/application/services/conversation_service.py`, `plan/README.md`.

## Uso de IA

| Pregunta | Respuesta |
|---|---|
| ¿Qué herramienta se usó? | Claude (Anthropic) en Claude Code. |
| ¿Para qué? | Generar la estructura y un primer borrador a partir del código y la documentación del repositorio. En la versión 1.0, reescribirlo con el formato que pide la profesora. |
| ¿Qué cambió el equipo? | [[PENDIENTE: qué partes reescribiste, qué estaba mal o faltaba, qué decidiste distinto]] |
| ¿Quién lo revisó? | [[PENDIENTE: responsable]] lo reescribió; [[PENDIENTE: otra persona]] lo revisó. |
| ¿Qué partes son 100 % del equipo? | [[PENDIENTE]] |
