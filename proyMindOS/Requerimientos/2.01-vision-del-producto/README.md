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

> **Eq Zero Tokens · MindOS**  
> **Documento:** 2.1 Visión del producto  
> **Historial de revisiones**
>
> 🟦 **A1 · Aldo Zamora** (aportación 1 de 4): Visión, stakeholders y actores

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Aldo Zamora (con IA) |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Aldo Zamora (con IA) |

## Contenido

Usamos el enunciado de visión de Wiegers. Antes de escribirlo hicimos la actividad *Design the Product Box* para ponernos de acuerdo en qué vendería el producto; abajo dejamos lo que salió de ahí.

<!-- word-table: caption=Enunciado de visión; widths=3.2,13.2 -->
| Cláusula | MindOS |
|---|---|
| Para | una persona que quiere conservar lo que piensa, decide y aprende, |
| que | anota sus ideas en varios lugares (consola, WhatsApp, Telegram) y necesita encontrarlas meses después sabiendo de dónde salieron, |
| el producto | MindOS |
| es un | sistema de memoria personal |
| que | guarda cada captura con sus versiones y su origen, avisa cuando dos ideas se contradicen y tiene un asistente que responde citando esa memoria. |
| A diferencia de | una app de notas o un chat con IA, que guardan texto suelto y sin historia, |
| nuestro producto | no borra nada, deja ver lo que se sabía en una fecha y pide permiso antes de una acción sensible. |

<!-- word-table: caption=Caja del producto (Design the Product Box); widths=3.2,13.2 -->
| Cara | Contenido |
|---|---|
| Lema | «Recuerda lo que pensaste, y por qué.» |
| Frente | Captura desde donde ya escribes. Cada cambio crea una versión. Te avisa si una idea nueva choca con otra. Un asistente que cita tus notas. |
| Reverso | Búsqueda por significado, grafo de ideas, línea de tiempo, siete preguntas a tu memoria, rutinas programadas y conexión con otros asistentes por MCP. |
| Advertencias | Es para una sola persona. Lo que el asistente lee para contestar se manda a la API de Claude. WhatsApp funciona con una librería no oficial. |

**Alcance.** Un solo usuario con contraseña; captura desde consola, línea de comandos, WhatsApp, Telegram y clientes MCP (por WhatsApp también imagen, PDF y audio); conocimiento con tipo, versiones y origen; duplicados y contradicciones; búsqueda por significado; asistente sobre la API de Claude con búsqueda web; rutinas; consola web.

**Fuera del alcance.** Varias cuentas, borrar conocimiento, canal de correo, conexión con calendario o correo, y la consolidación automática de la memoria (queda para otra versión).

## Referencias

- Wiegers, The Vision Statement. La actividad «Design the Product Box» aporta nombre, eslogan, beneficios y características.
- Archivos del repositorio en los que se basa: `plan/README.md`, `plan/09-agente-y-consola.md`, `plan/08-asistente-personal-claude.md`, `plan/05-automatizacion.md`, `plan/07-runway-a-produccion.md`, `plan/04-interfaces.md`, `gateway/src/config.py`, `gateway/src/main.py`, `memory/src/main.py`, `memory/src/config.py`, `memory/src/application/services/cognitive_queries.py`, `schemas/mindos_schemas/domain/object_type.py`, `schemas/mindos_schemas/api/v1/memory_dto.py`, `agents/src/config.py`, `agents/src/application/assistant/system_prompt.py`, `agents/src/application/assistant/toolbox.py`, `telegram/src/application/services/conversation_service.py`.
- Diagrama existente: [diagrama «Casos de uso»](/diagrams?d=casos-de-uso-general).

## Uso de IA

| Pregunta | Respuesta |
|---|---|
| ¿Qué herramienta se usó? | Claude (Anthropic) en Claude Code. |
| ¿Para qué? | Generar la estructura y un primer borrador a partir del código y la documentación del repositorio. En la versión 1.0, reescribirlo con el formato que pide la profesora. |
| ¿Qué cambió el equipo? | [[PENDIENTE: qué partes reescribiste, qué estaba mal o faltaba, qué decidiste distinto]] |
| ¿Quién lo revisó? | [[PENDIENTE: responsable]] lo reescribió; [[PENDIENTE: otra persona]] lo revisó. |
| ¿Qué partes son 100 % del equipo? | [[PENDIENTE]] |
