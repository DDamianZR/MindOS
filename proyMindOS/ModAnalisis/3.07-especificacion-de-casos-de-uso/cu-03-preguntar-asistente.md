# Especificación de requerimientos — CU-03 Preguntar al asistente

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

> **Eq Zero Tokens · MindOS**  
> **Documento:** 3.7 Especificación de requerimientos  
> **Historial de revisiones**
>
> 🟦 **A4 · Aldo Zamora** (aportación 4 de 4): Dominio, diccionario de datos y especificación de casos de uso  
> 🟪 **J2 · Jennifer Rueda** (aportación 2 de 4): Especificación de casos de uso (con Aldo)

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Aldo Zamora y Jennifer Rueda (con IA) |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Aldo Zamora y Jennifer Rueda (con IA) |

## Contenido

<!-- word-table: caption=Ficha de CU-03; widths=3.4,13.0 -->
| Campo | Valor |
|---|---|
| Actores | Dueño; secundarios: API de Claude y Telegram |
| Pre / poscondición | Sesión iniciada o cuenta autorizada de Telegram / la conversación queda guardada con sus fuentes. |
| Reglas | RN-09, RN-11 |

**Flujo básico**

1. El dueño abre Asistente, escribe una pregunta y la envía.
2. El sistema abre o continúa la conversación y muestra la respuesta mientras se genera.
3. El asistente busca en la memoria («Buscando en tu memoria») y se muestran las fuentes.
4. La respuesta cita las notas por su título entre «».
5. El sistema guarda la conversación y registra el uso del turno.

**Alternativas**

- **A1 Guardar.** «Anota esto: …» hace que el asistente use la herramienta de guardar (CU-01).
- **A2 Web.** Si el dato no está y la búsqueda web está activa, cita la página con título y sitio.
- **A3 Rutina.** Si el dueño acepta una propuesta, se crea pendiente de activación (CU-05).
- **A4 Detener.** El turno se corta y se revierte.
- **A5 Otro mensaje mientras responde.** «El asistente todavía está respondiendo el mensaje anterior».
- **A6 Telegram.** El dueño escribe al bot; `/nueva` abre otra conversación.
- **A7 Sin clave de Claude.** Responde el asistente de demostración.

**Historias de usuario** (del backlog, 2.6). HU-26 un asistente que busque en mi memoria, responda por partes y cite de qué nota salió cada dato; HU-27 que consulte la web sin presentarlo como recuerdo; HU-20 preguntarle desde Telegram; HU-30 que la conversación sobreviva a un reinicio y pueda empezar otra.

<!-- word-table: caption=Pruebas de aceptación de CU-03; widths=3.2,3.4,4.4,5.4 -->
| Prueba | Condición | Pasos | Resultado esperado |
|---|---|---|---|
| PA-03.1 Con cita | Datos demo y clave de Claude. | «¿Qué decidí sobre la base de datos?» | Cita la decisión entre «» y lista la fuente. |
| PA-03.2 Guardar a pedido | Sesión iniciada. | «Anota esto: comprar el boleto el lunes». | Confirma y la nota aparece en Buscar. |
| PA-03.3 Sin permiso no guarda | Sesión iniciada. | Preguntar sin pedir guardar. | No se crea ningún objeto. |
| PA-03.4 Fuente web | Búsqueda web activa. | Preguntar algo que no está en la memoria. | Cita título y sitio, sin «». |
| PA-03.5 Turno simultáneo | Respuesta en curso. | Mandar otro mensaje. | Sale el aviso de A5. |

![Interfaz de CU-03: vista Asistente](../../Implementación/manual-de-usuario/capturas/10-asistente.png "max_h=8")

<!-- word-table: caption=Datos de CU-03; widths=3.4,3.6,9.4 -->
| Dato | Entidad | Regla |
|---|---|---|
| Mensaje | Turno | 1 a 50 000 caracteres. |
| Conversación | Conversación | Se crea en el primer turno y se reutiliza. |
| Herramienta | Turno | Una de nueve; máximo 10 rondas por turno. |
| Fuente | Turno | De memoria (id del objeto) o web (dirección). |
| Uso | Registro de uso | Duración, herramientas, tokens y costo. |

## Referencias

- Cockburn, Alistair. *Writing Effective Use Cases*.
- Wiegers, Karl y Beatty, Joy. *Software Requirements*.
- [[PENDIENTE: página o edición del PDF del curso]]
- Archivos del repositorio: `agents/src/api/assistant_router.py`; `agents/src/application/assistant/toolbox.py`; `agents/src/main.py`; `agents/src/config.py`; `schemas/mindos_schemas/api/v1/assistant_dto.py`; `gateway/src/main.py`; `dashboard/src/app/(dashboard)/assistant/page.tsx`; `dashboard/src/components/assistant/Composer.tsx`; `telegram/src/main.py`; `telegram/src/application/services/conversation_service.py`; `agents/alembic/versions/0001_agent_tables.py`; `agents/alembic/versions/0002_usage_routine.py`.

## Uso de IA

| Pregunta | Respuesta |
|---|---|
| ¿Qué herramienta se usó? | Claude (Anthropic) en Claude Code. |
| ¿Para qué? | Generar la estructura y un primer borrador a partir del código y la documentación del repositorio. En la versión 1.0, reescribirlo con el formato que pide la profesora. |
| ¿Qué cambió el equipo? | [[PENDIENTE: qué partes reescribiste, qué estaba mal o faltaba, qué decidiste distinto]] |
| ¿Quién lo revisó? | [[PENDIENTE: responsable]] lo reescribió; [[PENDIENTE: otra persona]] lo revisó. |
| ¿Qué partes son 100 % del equipo? | [[PENDIENTE]] |
