# Especificación de requerimientos — CU-05 Programar una rutina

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

<!-- word-table: caption=Ficha de CU-05; widths=3.4,13.0 -->
| Campo | Valor |
|---|---|
| Actores | Dueño; secundarios: planificador de rutinas y API de Claude |
| Pre / poscondición | Sesión iniciada / la rutina existe con su próxima ejecución. |
| Reglas | RN-08 a RN-10, RN-12 a RN-15 |

**Flujo básico**

1. El dueño abre Rutinas y pulsa «Nueva rutina».
2. Escribe título, «Qué debe hacer» y elige «Cuándo» (por ejemplo, cada lunes a las 9:00); pulsa Guardar.
3. El sistema valida el horario y la zona horaria.
4. Crea la rutina activa, calcula la próxima ejecución y la describe en español.
5. A la hora, el planificador ejecuta la instrucción como un turno del asistente y guarda el resultado.

**Alternativas.** **A1 La propone el asistente** (desde CU-03): nace pendiente; el dueño pulsa Activar y sigue en 4. **A2 Horario inválido:** «La programación no es válida. Usa cinco campos…». **A3 Pausar o archivar:** el planificador la salta; archivada ya no corre. **A4 Ejecutar ahora:** corre una vez en segundo plano. **A5 Falla:** la ejecución queda con error y la rutina sigue programada.

**Historias de usuario** (del backlog, 2.6). HU-28 programar una tarea con un horario sencillo y activar, pausar o archivar sin borrar las rutinas, incluidas las que propone el asistente; HU-17 que activar una rutina exija mi sesión.

<!-- word-table: caption=Pruebas de aceptación de CU-05; widths=3.2,3.4,4.4,5.4 -->
| Prueba | Condición | Pasos | Resultado esperado |
|---|---|---|---|
| PA-05.1 Crear | Sesión iniciada. | «Resumen semanal», cada lunes 9:00. | Activa, con próxima ejecución el lunes a las 9:00. |
| PA-05.2 Propuesta | Conversación abierta. | Pedir al asistente un resumen cada lunes y aceptar. | Queda pendiente y no corre hasta Activar. |
| PA-05.3 Horario inválido | Sesión iniciada. | «Personalizado»: «mañana a las 9». | No se crea; mensaje de A2. |
| PA-05.4 Ejecutar ahora | Una activa. | Pulsar «Ejecutar ahora». | Ejecución correcta con su resultado. |

![Interfaz de CU-05: vista Rutinas](../../Implementación/manual-de-usuario/capturas/12-rutinas.png "max_h=8")

<!-- word-table: caption=Datos de CU-05; widths=3.4,3.6,9.4 -->
| Dato | Entidad | Regla |
|---|---|---|
| Título / instrucción | Rutina | 1 a 120 / 1 a 4000 caracteres. |
| Horario y zona | Rutina | Cron de cinco campos; zona IANA del navegador por omisión. |
| Estado | Rutina | Pendiente de activación, activa, pausada o archivada. |
| Creada por | Rutina | Dueño o asistente. |
| Ejecución | Ejecución de rutina | En curso, correcta o error; resultado, tokens y costo. |

## Referencias

- Cockburn, Alistair. *Writing Effective Use Cases*.
- Wiegers, Karl y Beatty, Joy. *Software Requirements*.
- [[PENDIENTE: página o edición del PDF del curso]]
- Archivos del repositorio: `agents/src/api/routines_router.py`; `agents/src/application/assistant/routines.py`; `agents/src/application/assistant/toolbox.py`; `agents/src/main.py`; `agents/src/config.py`; `agents/src/infrastructure/adapters/pg_routine_store.py`; `schemas/mindos_schemas/api/v1/routine_dto.py`; `gateway/src/main.py`; `agents/alembic/versions/0001_agent_tables.py`; `agents/alembic/versions/0002_usage_routine.py`; `dashboard/src/app/(dashboard)/routines/page.tsx`.

## Uso de IA

| Pregunta | Respuesta |
|---|---|
| ¿Qué herramienta se usó? | Claude (Anthropic) en Claude Code. |
| ¿Para qué? | Generar la estructura y un primer borrador a partir del código y la documentación del repositorio. En la versión 1.0, reescribirlo con el formato que pide la profesora. |
| ¿Qué cambió el equipo? | [[PENDIENTE: qué partes reescribiste, qué estaba mal o faltaba, qué decidiste distinto]] |
| ¿Quién lo revisó? | [[PENDIENTE: responsable]] lo reescribió; [[PENDIENTE: otra persona]] lo revisó. |
| ¿Qué partes son 100 % del equipo? | [[PENDIENTE]] |
