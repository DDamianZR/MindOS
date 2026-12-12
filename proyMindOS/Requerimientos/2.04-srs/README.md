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

> **Eq Zero Tokens · MindOS**  
> **Documento:** 2.4 Especificación de requerimientos (SRS)  
> **Historial de revisiones**
>
> 🟦 **A2 · Aldo Zamora** (aportación 2 de 4): SRS y reglas de negocio

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Aldo Zamora (con IA) |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Aldo Zamora (con IA) |

## Contenido

Usamos el formato IEEE 830, pero solo con las secciones de las que tenemos información. Los requerimientos no funcionales siguen la clasificación de Sommerville (de producto, organizacionales y externos); cómo se mide cada uno está en la sección 3.7. Prioridad: Alta (esencial), Media (deseable), Baja (opcional).

### 1. Introducción

Este SRS dice qué debe hacer MindOS y con qué calidades. Es la base del análisis, del diseño y de las pruebas de aceptación. El alcance está en la visión (2.1).

<!-- word-table: caption=Definiciones; widths=3.4,13.0 -->
| Término | Significado |
|---|---|
| Objeto cognitivo | Una pieza de conocimiento: nota, idea, hecho, hipótesis, decisión, pregunta, etc. |
| Versión | Cada cambio a un objeto crea una versión nueva; las anteriores se conservan. |
| Archivar | Ocultar un objeto de las búsquedas sin borrarlo. Se puede restaurar. |
| Embedding | Vector de 768 números que representa el significado de un texto. |
| Aprobación | Pausa de una acción sensible del agente hasta que el dueño la acepta o la rechaza. |
| Rutina | Tarea con horario *cron* que ejecuta una instrucción del asistente. |
| MCP | *Model Context Protocol*, con el que otros asistentes usan herramientas externas. |

### 2. Descripción general

MindOS corre en una computadora del dueño. Un Gateway recibe todas las peticiones, revisa la identidad y las pasa a los servicios Memory, Agents y Comms. Los datos están en PostgreSQL con pgvector y los eventos en Redis; Ollama calcula los embeddings y la API de Claude contesta como asistente.

- **Usuarios:** el dueño (no necesita programar para usar la consola o los chats) y los asistentes externos configurados con una clave de servicio.
- **Restricciones:** un solo usuario; servicios en Python 3.12+ y consola en Next.js; sin clave de Claude el asistente queda en modo demo; nada se borra (RN-01).
- **Suposiciones:** el dueño acepta que los fragmentos que lee el asistente vayan a la API de Claude; hay un Ollama local; la demo corre en la PC de un integrante.

### 3. Requisitos específicos

**Interfaces.** De usuario: consola web, chats de WhatsApp y Telegram, línea de comandos. De software: PostgreSQL 16 + pgvector, Redis, Ollama (`nomic-embed-text`), API de Claude, Tesseract y faster-whisper. De comunicaciones: HTTPS al Gateway (`/api/v1`), streaming para el chat, Bot API de Telegram y MCP.

<!-- word-table: caption=Requerimientos funcionales; widths=1.6,3.2,8.4,1.6,1.7 -->
| ID | Nombre | Descripción | Prioridad | Origen |
|---|---|---|---|---|
| RF-01 | Iniciar sesión | Entrar con usuario y contraseña; la sesión dura 24 horas. | Alta | HU-16 |
| RF-02 | Proteger el acceso | Toda operación exige sesión o la clave de un servicio autorizado. | Alta | HU-16 |
| RF-03 | Reservar acciones al dueño | Resolver aprobaciones y crear o activar rutinas solo con la sesión del dueño. | Alta | HU-17 |
| RF-04 | Capturar conocimiento | Guardar una captura como objeto con título, contenido, tipo, confianza e importancia; si ya existe, agregar versión. | Alta | CU-01 |
| RF-05 | Registrar procedencia | Guardar el origen (canal, archivo o enlace) junto con la versión. | Alta | CU-01 |
| RF-06 | Detectar duplicados | Si la captura es casi idéntica a un objeto activo (similitud ≥ 0.92), enlazarla como duplicado o versionarla. | Alta | CU-01 |
| RF-07 | Archivar y restaurar | Archivar oculta un objeto de las búsquedas; restaurar lo devuelve. No hay borrado. | Alta | HU-06 |
| RF-08 | Relacionar objetos | Guardar relaciones con tipo; cerrar una relación le pone fecha de fin. | Media | HU-08 |
| RF-09 | Detectar contradicciones | Comparar un hecho o hipótesis nuevo con los cinco más parecidos y marcar «contradice» si el modelo lo confirma. | Alta | CU-01 |
| RF-10 | Buscar por significado | Devolver los objetos más parecidos a la consulta (tres por omisión), sin archivados. | Alta | CU-02 |
| RF-11 | Armar contexto con citas | Reunir fragmentos por similitud, importancia, recencia y confianza, más los vecinos del grafo, cada uno con su cita. | Alta | CU-03 |
| RF-12 | Siete preguntas | Responder qué pensaba en una fecha, qué se parece, qué decidió, qué respalda algo, dónde se contradice, qué patrones hay y cómo llegó a una conclusión. | Alta | HU-12 |
| RF-13 | Mostrar patrones | Contar objetos por tipo y por mes. | Media | HU-13 |
| RF-14 | Registrar decisiones | Cada decisión queda como objeto distinto, con su porqué y evidencias. | Alta | HU-15 |
| RF-15 | Consultar una fecha | Mostrar el conocimiento vigente en una fecha dada. | Alta | HU-05 |
| RF-16 | Pedir aprobación | Antes de una capacidad sensible, el agente se detiene y crea una aprobación pendiente. | Alta | CU-04 |
| RF-17 | Limitar reintentos | Si el revisor rechaza un paso, se vuelve a planear hasta tres veces. | Media | HU-22 |
| RF-18 | Conversar con el asistente | Chat con herramientas sobre la memoria y respuesta en streaming. El asistente no puede borrar ni archivar. | Alta | CU-03 |
| RF-19 | Guardar solo con permiso | El asistente guarda solo si el dueño lo pide o acepta; lo de la web lleva su dirección. | Alta | CU-03 |
| RF-20 | Investigar en la web | Si está activado, buscar y leer páginas citando título y sitio. | Media | CU-03 |
| RF-21 | Modo demo | Sin clave de Claude, responde un asistente de demostración que sí busca en la memoria. | Media | HU-26 |
| RF-22 | Programar rutinas | La rutina del dueño nace activa; la que propone el asistente, pendiente de activación. | Alta | CU-05 |
| RF-23 | Ejecutar rutinas | Cada 30 s se ejecutan las rutinas activas cuya hora llegó. | Alta | CU-05 |
| RF-24 | Capturar por WhatsApp | Texto, imagen, audio o documento se vuelve captura. | Media | HU-19 |
| RF-25 | Conversar por Telegram | El texto de un chat autorizado llega al asistente; `/nueva` abre otra conversación. | Media | HU-20 |
| RF-26 | Extraer texto | De imagen, PDF o audio se extrae el texto (OCR o transcripción) y se guarda el archivo. | Media | HU-21 |
| RF-27 | Servir por MCP | Cinco herramientas: buscar, guardar, contexto, preguntas cognitivas y explicar. | Media | HU-24 |
| RF-28 | Consola web | Pantallas para capturar, buscar, grafo, línea de tiempo, explicar, siete preguntas, contradicciones, aprobaciones, asistente, rutinas y estadísticas. | Alta | HU-23 |
| RF-29 | Rastrear peticiones | Cada petición lleva un correlation-id que pasa de un servicio a otro. | Media | HU-02 |
| RF-30 | Procesar mensajes | Lo que llega por un canal se deduplica, guarda su origen, se enlaza y, si es pregunta, puede activar al agente. | Media | HU-18 |

<!-- word-table: caption=Requerimientos no funcionales; widths=1.6,3.0,11.8 -->
| ID | Tipo | Requerimiento |
|---|---|---|
| RNF-01 | Rendimiento | Máximo 120 peticiones por minuto por IP en el Gateway. |
| RNF-02 | Rendimiento | El Gateway espera a un servicio máximo 30 s; `/health`, 3 s. |
| RNF-03 | Rendimiento | Una búsqueda sobre los datos de demostración tarda 2 s o menos. |
| RNF-04 | Espacio | Una petición no pasa de 10 MiB. |
| RNF-05 | Espacio | Cada contenedor tiene tope de memoria (PostgreSQL 2 GB, Redis 512 MB, Memory y Agents 768 MB, el resto 384 MB o menos). |
| RNF-06 | Confiabilidad | Si falla el limitador (Redis), el Gateway deja pasar y registra una advertencia. |
| RNF-07 | Confiabilidad | No se marca una contradicción si el modelo no la confirma o responde algo ilegible. |
| RNF-08 | Confiabilidad | Si una rutina falla, la ejecución queda con error y la rutina sigue programada. |
| RNF-09 | Confiabilidad | Lo capturado se guarda en la base antes de publicar su evento. |
| RNF-10 | Seguridad | Contraseña solo como hash Argon2id; sesión con token firmado. |
| RNF-11 | Seguridad | La API solo acepta llamadas del navegador desde la dirección de la consola (CORS). |
| RNF-12 | Seguridad | El servidor MCP por HTTP pide su propia clave. |
| RNF-13 | Usabilidad | El asistente responde en el idioma del mensaje y separa las citas de la memoria de las fuentes web. |
| RNF-14 | Usabilidad | Cualquier vista de la consola está a dos clics o menos. |
| RNF-15 | Portabilidad | Corre con Docker Compose o con los servicios en local (Windows, Linux o macOS). |
| RNF-16 | Organizacional | El dominio no depende de la infraestructura (arquitectura hexagonal). |
| RNF-17 | Organizacional | Cada push pasa por lint, pruebas y build en GitHub Actions. |
| RNF-18 | Externo: privacidad | Solo salen a la API de Claude los fragmentos que el asistente lee, no la memoria completa. |
| RNF-19 | Externo | El bot de Telegram solo conversa con cuentas autorizadas. |

## Referencias

- Sommerville, *Software Engineering*, capítulo 4 (requerimientos no funcionales y taxonomía extendida: de producto, organizacionales y externos).
- IEEE 830 (especificación de requerimientos de software; aquí, las secciones con información).
- Archivos del repositorio en los que se basa: `plan/README.md`, `plan/03-gateway-comunicacion.md`, `plan/04-interfaces.md`, `plan/05-automatizacion.md`, `plan/07-runway-a-produccion.md`, `plan/08-asistente-personal-claude.md`, `plan/09-agente-y-consola.md`, `plan/diagnostico-inicial.md`, `gateway/src/main.py`, `gateway/src/config.py`, `gateway/src/application/services/security.py`, `gateway/tests/test_gateway.py`, `memory/src/main.py`, `memory/src/config.py`, `memory/src/api/cognitive_router.py`, `memory/src/application/services/contradiction_detector.py`, `memory/src/application/services/cognitive_queries.py`, `memory/src/infrastructure/database/repositories.py`, `schemas/mindos_schemas/domain/object_type.py`, `schemas/mindos_schemas/api/v1/memory_dto.py`, `schemas/mindos_schemas/api/v1/routine_dto.py`, `agents/src/main.py`, `agents/src/config.py`, `agents/src/api/routines_router.py`, `agents/src/domain/executor/capability_executor.py`, `agents/src/domain/planner/agent_graph.py`, `agents/src/application/assistant/toolbox.py`, `agents/src/application/assistant/system_prompt.py`, `agents/src/application/assistant/routines.py`, `whatsapp/src/index.js`, `telegram/src/main.py`, `telegram/src/application/services/conversation_service.py`, `mcp_server/README.md`, `mcp_server/mindos_mcp/server.py`, `infra/docker-compose.yml`.
- Diagramas existentes: [diagrama «Casos de uso»](/diagrams?d=casos-de-uso-general), [diagrama «Contexto C4»](/diagrams?d=contexto).

## Uso de IA

| Pregunta | Respuesta |
|---|---|
| ¿Qué herramienta se usó? | Claude (Anthropic) en Claude Code. |
| ¿Para qué? | Generar la estructura y un primer borrador a partir del código y la documentación del repositorio. En la versión 1.0, reescribirlo con el formato que pide la profesora. |
| ¿Qué cambió el equipo? | [[PENDIENTE: qué partes reescribiste, qué estaba mal o faltaba, qué decidiste distinto]] |
| ¿Quién lo revisó? | [[PENDIENTE: responsable]] lo reescribió; [[PENDIENTE: otra persona]] lo revisó. |
| ¿Qué partes son 100 % del equipo? | [[PENDIENTE]] |
