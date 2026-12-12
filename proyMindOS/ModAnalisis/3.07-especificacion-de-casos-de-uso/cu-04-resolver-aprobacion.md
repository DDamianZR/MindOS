# Especificación de requerimientos — CU-04 Resolver una aprobación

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

<!-- word-table: caption=Ficha de CU-04; widths=3.4,13.0 -->
| Campo | Valor |
|---|---|
| Actores | Dueño; secundario: WhatsApp (aviso) |
| Pre / poscondición | Hay una aprobación pendiente y sesión del dueño / queda aprobada o rechazada y el razonamiento del agente registra la decisión. |
| Reglas | RN-07, RN-08 |

**Flujo básico**

1. El dueño abre Aprobaciones; el sistema lista las pendientes (más recientes primero) con acción, fecha y parámetros.
2. El dueño revisa una y pulsa Aprobar.
3. El sistema revisa que la petición venga de la sesión del dueño.
4. Ejecuta la acción con los parámetros guardados.
5. Marca la aprobación como aprobada y agrega el paso al razonamiento del agente; la tarjeta dice «Aprobada».

**Alternativas.** **A1 Rechazar:** no se ejecuta y la meta del agente se cierra como rechazada. **A2 Bandeja vacía:** «No hay nada esperando tu aprobación.» **A3 Ya resuelta** en otra pestaña: se avisa. **A4 Clave de servicio:** 403, «Esta acción la tiene que confirmar una persona con su sesión». **A5 La acción falla:** queda aprobada, pero la meta se cierra como fallida.

**Historias de usuario** (del backlog, 2.6). HU-22 que una acción sensible espere mi aprobación y pueda ver con qué parámetros, para aprobarla o rechazarla; HU-17 que aprobar exija mi sesión, para que ningún canal apruebe por mí.

<!-- word-table: caption=Pruebas de aceptación de CU-04; widths=3.2,3.4,4.4,5.4 -->
| Prueba | Condición | Pasos | Resultado esperado |
|---|---|---|---|
| PA-04.1 Aprobar | Una pendiente. | Pulsar Aprobar. | «Aprobada» y la acción se ejecutó. |
| PA-04.2 Rechazar | Una pendiente. | Pulsar Rechazar. | «Rechazada» y no se ejecutó nada. |
| PA-04.3 Clave de servicio | Una pendiente. | Resolverla con la clave de un servicio. | 403 con el mensaje de A4. |
| PA-04.4 Vacía | Sin pendientes. | Abrir Aprobaciones. | Mensaje de A2. |

![Interfaz de CU-04: vista Aprobaciones](../../Implementación/manual-de-usuario/capturas/13-aprobaciones.png "max_h=7")

<!-- word-table: caption=Datos de CU-04; widths=3.4,3.6,9.4 -->
| Dato | Entidad | Regla |
|---|---|---|
| Acción y parámetros | Aprobación | La capacidad sensible detenida y los datos con que se ejecutará. |
| Estado | Aprobación | Pendiente, aprobada o rechazada. |
| Resuelta por | Aprobación | Usuario de la sesión que decidió. |

## Referencias

- Cockburn, Alistair. *Writing Effective Use Cases*.
- Wiegers, Karl y Beatty, Joy. *Software Requirements*.
- [[PENDIENTE: página o edición del PDF del curso]]
- Archivos del repositorio: `agents/src/api/approvals_router.py`; `agents/src/domain/executor/capability_executor.py`; `agents/src/domain/planner/agent_graph.py`; `agents/src/infrastructure/adapters/in_memory_approval_store.py`; `agents/src/main.py`; `schemas/mindos_schemas/api/v1/approval_dto.py`; `schemas/mindos_schemas/api/v1/thinking_dto.py`; `gateway/src/main.py`; `gateway/src/config.py`; `comms/src/main.py`; `dashboard/src/app/(dashboard)/approvals/page.tsx`; `dashboard/src/lib/api-client.ts`; `memory/alembic/versions/0004_thinking_graph.py`.

## Uso de IA

| Pregunta | Respuesta |
|---|---|
| ¿Qué herramienta se usó? | Claude (Anthropic) en Claude Code. |
| ¿Para qué? | Generar la estructura y un primer borrador a partir del código y la documentación del repositorio. En la versión 1.0, reescribirlo con el formato que pide la profesora. |
| ¿Qué cambió el equipo? | [[PENDIENTE: qué partes reescribiste, qué estaba mal o faltaba, qué decidiste distinto]] |
| ¿Quién lo revisó? | [[PENDIENTE: responsable]] lo reescribió; [[PENDIENTE: otra persona]] lo revisó. |
| ¿Qué partes son 100 % del equipo? | [[PENDIENTE]] |
