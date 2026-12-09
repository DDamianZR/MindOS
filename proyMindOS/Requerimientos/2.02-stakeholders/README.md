# Definición de stakeholders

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

Registro en estilo PMI: cada stakeholder tiene rol, interés, influencia, expectativas y una estrategia de comunicación. Interés e influencia usan Alto, Medio o Bajo como propuesta de este borrador. No son una medición hecha por el equipo.

[[PENDIENTE: confirma o cambia Alto / Medio / Bajo. Si el curso pide una matriz poder-interés dibujada, colócala a partir de esta tabla y justifica por qué cada persona cae en ese cuadrante.]]

Los nombres de pila del equipo salen de `docs/equipo/estado-de-los-entregables.md`. Los apellidos y el nombre de la profesora no están en el repositorio.

### Registro

| Stakeholder | Rol | Interés | Influencia | Expectativas | Estrategia de comunicación |
|---|---|---|---|---|---|
| Dueño de MindOS | Usuario único del producto. En el diagrama de contexto C4 es la persona que captura, hace las siete preguntas y explora el grafo. El Gateway no tiene registro de más usuarios (`gateway/src/main.py`). | Alto | Alto | Que lo capturado no se pierda, que pueda preguntarle a su memoria y que el agente no actúe en lo sensible sin su visto bueno. | Usar el producto: consola web, WhatsApp y Telegram. Las rutinas que él active son el único aviso programado que existe hoy. [[PENDIENTE: frecuencia y canal que el dueño acepta fuera de esas rutinas]] |
| [[PENDIENTE: nombre de la profesora]] | Profesora de Análisis y Diseño de Sistemas (ESCOM, IPN). Evalúa los artefactos y el video. No es usuaria del sistema. | Alto | Alto | Artefactos del curso reescritos por el equipo, con el uso de IA referenciado, y un sistema que se pueda mostrar. El curso resta puntos si la IA no se referencia (`docs/equipo/estado-de-los-entregables.md`). | Entrega en la fecha del curso y defensa en video. [[PENDIENTE: canal real (aula, correo, plataforma) y fecha límite]] |
| Aldo [[PENDIENTE: apellidos]] | Integrante. Responsable de requerimientos: visión, SRS, stakeholders, actores, reglas de negocio, backlog, mapa de características, diccionario de datos y la especificación de casos de uso (`docs/equipo/estado-de-los-entregables.md`). | Alto | Alto en los artefactos de requerimientos | Que los requerimientos citen el código y que otra persona los revise antes de fusionar. | Pull request desde su cuenta; revisión de otra persona del equipo (`docs/equipo/estado-de-los-entregables.md` §3). |
| Jennifer [[PENDIENTE: apellidos]] | Integrante. Responsable de UX: flujo de navegación, storyboard, diseño de la GUI y capturas del video. | Alto | Alto en la consola y en la parte de interfaz de los casos de uso | Que la consola que se documenta sea la que está en `dashboard/`. | Misma disciplina de rama, reescritura y revisión cruzada. |
| Diego [[PENDIENTE: apellidos]] | Integrante. Responsable de software: CRC, robustez, clases de código y pruebas, incluidas las de aceptación de los casos de uso. | Alto | Alto en el modelo y en las pruebas | Que las pruebas de aceptación correspondan a comportamientos que el repositorio ya tiene. | Misma disciplina de rama, reescritura y revisión cruzada. |
| Israel [[PENDIENTE: apellidos]] | Integrante. Responsable de infraestructura: modelo de ambiente, estilo arquitectónico, componentes, despliegue y de que el sistema esté arriba el día del video. | Alto | Alto en el despliegue | Que el día de la demo el stack levante como se documente. El checklist de producción de `plan/README.md` §5 sigue abierto. | Avisar al equipo cuando el entorno de la demo cambie. [[PENDIENTE: dónde se despliega la demo y quién más tiene acceso]] |
| ESCOM, IPN | Institución que encarga el proyecto de la materia. No opera MindOS. | Medio | Medio | Un proyecto de análisis y diseño sobre un sistema real, entregado por los cuatro integrantes. | [[PENDIENTE: si hay lineamientos del departamento además del PDF del curso, citalos aquí]] |
| Anthropic | Proveedor externo de la API que usa el asistente y, si hay credencial, el planner (`agents/src/config.py`, modelo `claude-sonnet-5-5`). | Bajo | Alto sobre el chat: sin clave, el asistente queda en modo demostración (`plan/08-asistente-personal-claude.md`). | Cumplir las condiciones de la API. El plan acepta que los fragmentos que el asistente lee salgan del servidor hacia esa API. | No hay canal acordado con el proveedor. El equipo vigila el costo en `GET /api/v1/agents/assistant/stats` (`plan/09-agente-y-consola.md`). [[PENDIENTE: ¿quién revisa ese costo y con qué tope?]] |
| Meta (WhatsApp), vía Baileys | Canal externo. El microservicio Node usa Baileys, no la Cloud API (`whatsapp/src/index.js`, `plan/03-gateway-comunicacion.md`). | Bajo | Medio: si el enlace de sesión se cae, ese canal deja de capturar. El resto del sistema sigue. | El plan recomienda Baileys por costo y privacidad, y deja la API oficial como opción no construida. | [[PENDIENTE: ¿el equipo asume el riesgo de una librería no oficial o lo declara como límite?]] |
| Telegram | Canal externo. El servicio hace long polling a la Bot API y responde con el asistente a través del Gateway (`telegram/src/main.py`). | Bajo | Medio, limitado a ese canal. | El bot solo atiende los identificadores de `TELEGRAM_ALLOWED_USER_IDS`. Si la lista está vacía, contesta con el identificador de quien escribe y no conversa (`telegram/src/main.py`). | Configurar el token y la lista de identificadores en el entorno. No hay contrato con Telegram más allá de la Bot API. |
| Asistentes externos (Claude Desktop, Claude Code y otros clientes MCP) | Usuarios máquina. Usan MindOS como memoria de largo plazo (`mcp_server/README.md`). | Medio | Medio: pueden ingestar y consultar; no pueden resolver aprobaciones ni crear o activar rutinas con la clave de servicio (`gateway/src/main.py`). | Herramientas estables: `mindos_search`, `mindos_ingest`, `mindos_context`, `mindos_ask_cognitive`, `mindos_explain`. | Documentación de `mcp.json` en `mcp_server/README.md`. Quien opere el cliente configura la clave. |

### Quién no está en el registro, a propósito

No hay un segundo usuario humano. Añadirlo cambiaría la decisión de auth mono-usuario. El planificador de rutinas y Ollama son actores del sistema, no stakeholders: no tienen interés ni se les comunica; se describen en el artefacto de actores.

[[PENDIENTE: ¿falta alguien que el curso considere stakeholder y el repositorio no nombre (patrocinador, operador distinto del dueño, otro docente)?]]

[[PENDIENTE: ¿qué cambiarías de esta decisión? Tratar a Anthropic y a WhatsApp como stakeholders les da fila en el registro, pero el equipo no negocia con ellos. ¿Los dejarías solo como sistemas externos en el modelo de ambiente?]]

## Referencias

- Materiales Kickoff PMI (registro de stakeholders: rol, interés, influencia, expectativas y estrategia de comunicación).
- Archivos del repositorio en los que se basa: `docs/equipo/estado-de-los-entregables.md`, `plan/README.md`, `plan/03-gateway-comunicacion.md`, `plan/08-asistente-personal-claude.md`, `plan/09-agente-y-consola.md`, `gateway/src/main.py`, `gateway/src/config.py`, `agents/src/config.py`, `whatsapp/src/index.js`, `telegram/src/main.py`, `mcp_server/README.md`.

## Uso de IA

| Pregunta | Respuesta |
|---|---|
| ¿Qué herramienta se usó? | [[PENDIENTE: herramienta y modelo]] |
| ¿Para qué? | Generar la estructura y un primer borrador a partir del código y la documentación del repositorio. |
| ¿Qué cambió el equipo? | [[PENDIENTE: qué partes reescribiste, qué estaba mal o faltaba, qué decidiste distinto]] |
| ¿Quién lo revisó? | [[PENDIENTE: responsable]] lo reescribió; [[PENDIENTE: otra persona]] lo revisó. |
| ¿Qué partes son 100 % del equipo? | [[PENDIENTE]] |
