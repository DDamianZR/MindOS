# Visión del producto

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

El enunciado sigue la plantilla de visión de Karl Wiegers. La caja de producto recoge nombre, eslogan, beneficios y características. El alcance y los límites salen de lo que el código hace hoy y de lo que `plan/` deja explícitamente fuera o sin empezar.

### Enunciado de visión

> **Para** el dueño de una memoria personal, una sola persona,
> **que** captura lo que piensa, decide y aprende desde los canales que ya usa y necesita recuperarlo años después sin perder la versión anterior,
> **el producto** MindOS
> **es un** sistema de memoria personal (en el plan, un *knowledge operating system*),
> **que** guarda cada captura como un objeto cognitivo versionado, con procedencia; detecta contradicciones entre hechos e hipótesis; y ofrece un asistente que consulta esa memoria, investiga en la web y programa rutinas, con aprobación humana en lo sensible,
> **a diferencia de** un asistente de chat, que conserva fragmentos de conversaciones sin estructura, sin origen y sin rastro de cómo llegó a una conclusión,
> **nuestro producto** trata la memoria como el producto y al asistente como la forma de hablar con ella: nada se borra, cada dato sabe de dónde vino, se puede preguntar qué estaba vigente en una fecha, y `/explain` reconstruye el razonamiento hasta las fuentes.

La contraposición con «un asistente típico» está desarrollada en siete diferencias en `plan/09-agente-y-consola.md` (memoria estructurada, procedencia, tiempo, razonamiento auditable, contradicciones, captura en varios canales y agente con límites). El modelo C4 describe el mismo sistema como «Sistema Operativo de Conocimiento (KOS) personal» en `docs/c4/mindos.c4`.

[[PENDIENTE: ¿el «para» es solo el dueño, o también quien presenta el sistema en la materia? Si el curso pide un cliente distinto del usuario, reescribe el sujeto.]]

[[PENDIENTE: ¿qué cambiarías de esta decisión? El plan cambió el asistente de un modelo local a la API de Claude y dejó los embeddings en Ollama (`plan/08-asistente-personal-claude.md`). ¿La visión debe prometer soberanía total o debe decir, como el código, que la conversación sale hacia Anthropic salvo que `LLM_PROVIDER=ollama` deje el chat en modo demostración?]]

### Design the Product Box

| Elemento | Borrador |
|---|---|
| Nombre | MindOS |
| Eslogan | «Tu memoria es el producto; el asistente es la forma de hablar con ella.» |
| Beneficio 1 | Lo capturado se versiona. Se puede consultar el estado del conocimiento en una fecha (`GET /api/v1/memory/timetravel`, `memory/src/main.py`). |
| Beneficio 2 | Cada pieza puede guardar su origen (`source` en la ingesta, `schemas/mindos_schemas/api/v1/memory_dto.py`). |
| Beneficio 3 | El sistema señala cuando un hecho o una hipótesis contradice a otro, y no elige una versión en silencio (`memory/src/application/services/contradiction_detector.py`). |
| Beneficio 4 | El asistente investiga y propone rutinas, pero no borra memoria y no activa solo lo que él mismo programó (`agents/src/application/assistant/system_prompt.py`, `agents/src/application/assistant/toolbox.py`). |
| Característica | Captura por la consola, CLI, REST, WhatsApp, Telegram y clientes MCP. |
| Característica | Búsqueda semántica y contexto con citas (GraphRAG). |
| Característica | Siete preguntas cognitivas y explicación del razonamiento. |
| Característica | Rutinas con expresión cron, visibles en la consola, sujetas a activación humana si las propone el asistente. |

[[PENDIENTE: reescribe el eslogan con tus palabras. La frase de arriba es la del plan (`plan/09-agente-y-consola.md`), no un lema que el equipo haya elegido.]]

[[PENDIENTE: ¿qué beneficio quitarías de la caja porque no puedes demostrarlo en el video, y cuál de la lista de siete diferencias del plan pondrías en su lugar?]]

### Alcance de esta visión

Entra en el producto tal como está construido:

- Un solo usuario. La autenticación del Gateway es mono-usuario: clave de API para servicios y JWT para la persona (`gateway/src/config.py`, `gateway/src/main.py`).
- Objetos cognitivos con tipo, confianza, importancia, estado, evidencia y versiones. El catálogo de tipos está en `schemas/mindos_schemas/domain/object_type.py`.
- Captura de texto y, en el pipeline de comunicaciones, de imagen, PDF y audio (OCR con Tesseract, transcripción con faster-whisper, blobs en disco o en memoria según `memory/src/config.py`). Telegram, hoy, solo acepta texto (`telegram/src/application/services/conversation_service.py`).
- Asistente conversacional sobre Claude Sonnet 5.5 (`claude-sonnet-5-5` en `agents/src/config.py`), con herramientas de memoria, investigación web y rutinas.
- Consola Next.js: grafo, línea de tiempo, asistente, rutinas, estadísticas y el catálogo de diagramas (`plan/04-interfaces.md`, `plan/09-agente-y-consola.md`).

El diagrama general de casos de uso, captura y consulta, está en la consola: [`/diagrams?d=1.1`](/diagrams?d=1.1).

### Límites: qué no hace

- No es multiusuario. El plan deja el multiusuario como futuro (`plan/README.md`, decisión de auth).
- No borra conocimiento. Archivar oculta la versión vigente; restaurar la devuelve (`memory/src/main.py`). El asistente no tiene herramienta de borrado ni de archivado (`plan/08-asistente-personal-claude.md`).
- No tiene canal de correo. El objetivo de la fase 3 lo nombra; el código de `comms/` no lo implementa.
- No conecta calendario, correo ni GitHub como herramientas del asistente. Esa tarea (`F8-T9`) está sin iniciar (`plan/09-agente-y-consola.md`).
- No consolida la memoria por la noche, no reflota ideas dormidas, no promueve solo una hipótesis a hecho y no trae un evaluador de calidad de razonamiento. La fase 5 está sin marcar (`plan/05-automatizacion.md`). La pregunta de patrones sí tiene endpoint, pero la versión actual cuenta tipos por mes; no es ese agente de reflexión (`memory/src/application/services/cognitive_queries.py`).
- No está cerrado como producción. El checklist de `plan/README.md` §5 (stack sano en el servidor, respaldos probados, observabilidad, CI en el remoto, runbook) sigue abierto.
- No ofrece una app nativa. El plan fija PWA primero y React Native después (`plan/README.md`). El código de la PWA está marcado hecho; el gesto de instalar desde el sistema operativo no quedó verificado (`plan/07-runway-a-produccion.md`, Deploy Gate 4).

[[PENDIENTE: ¿qué cambiarías de esta decisión? ¿Algún límite de la lista debería entrar al alcance de la entrega de la materia, aunque el plan lo deje para después?]]

## Referencias

- Wiegers, The Vision Statement. La actividad «Design the Product Box» aporta nombre, eslogan, beneficios y características.
- Archivos del repositorio en los que se basa: `plan/README.md`, `plan/09-agente-y-consola.md`, `plan/08-asistente-personal-claude.md`, `plan/05-automatizacion.md`, `plan/07-runway-a-produccion.md`, `plan/04-interfaces.md`, `docs/c4/mindos.c4`, `docs/uml/src/comportamiento/casos-de-uso-captura.puml`, `docs/uml/src/comportamiento/casos-de-uso-consulta.puml`, `gateway/src/config.py`, `gateway/src/main.py`, `memory/src/main.py`, `memory/src/config.py`, `memory/src/application/services/cognitive_queries.py`, `schemas/mindos_schemas/domain/object_type.py`, `schemas/mindos_schemas/api/v1/memory_dto.py`, `agents/src/config.py`, `agents/src/application/assistant/system_prompt.py`, `agents/src/application/assistant/toolbox.py`, `telegram/src/application/services/conversation_service.py`.
- Diagrama existente: [`/diagrams?d=1.1`](/diagrams?d=1.1).

## Uso de IA

| Pregunta | Respuesta |
|---|---|
| ¿Qué herramienta se usó? | [[PENDIENTE: herramienta y modelo]] |
| ¿Para qué? | Generar la estructura y un primer borrador a partir del código y la documentación del repositorio. |
| ¿Qué cambió el equipo? | [[PENDIENTE: qué partes reescribiste, qué estaba mal o faltaba, qué decidiste distinto]] |
| ¿Quién lo revisó? | [[PENDIENTE: responsable]] lo reescribió; [[PENDIENTE: otra persona]] lo revisó. |
| ¿Qué partes son 100 % del equipo? | [[PENDIENTE]] |
