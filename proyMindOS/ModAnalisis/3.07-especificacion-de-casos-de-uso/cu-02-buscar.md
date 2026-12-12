# Especificación de requerimientos — CU-02 Buscar conocimiento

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

<!-- word-table: caption=Ficha de CU-02; widths=3.4,13.0 -->
| Campo | Valor |
|---|---|
| Actores | Dueño (o asistente externo por MCP); secundario: Ollama |
| Pre / poscondición | Sesión iniciada / la memoria no cambia. |
| Reglas | RN-01 |

**Flujo básico**

1. El dueño abre Buscar, escribe una frase, elige cuántos resultados (1 a 20; 5 por omisión) y pulsa Buscar.
2. El sistema busca los objetos más parecidos en significado, sin archivados.
3. Muestra cada resultado con tipo, extracto, coincidencia, confianza, importancia y estado.
4. Debajo muestra el «Contexto para citar» con su etiqueta de cita.
5. El dueño abre un resultado y ve su historial de versiones, su procedencia y sus conexiones.

**Alternativas.** **A1** Sin coincidencias: «No encontré nada con esas palabras.» **A2** Frase vacía: la consola pide escribir una. **A3** En 5 el dueño abre una conexión y pasa al panel de ese objeto.

**Historias de usuario** (del backlog, 2.6). HU-09 buscar con una frase por significado, aunque no recuerde el título, y ver la cita de cada resultado; HU-04 ver de dónde salió cada resultado; HU-24 buscar desde un asistente externo por MCP.

<!-- word-table: caption=Pruebas de aceptación de CU-02; widths=3.2,3.4,4.4,5.4 -->
| Prueba | Condición | Pasos | Resultado esperado |
|---|---|---|---|
| PA-02.1 Por significado | Datos de demostración. | Buscar «qué base de datos elegimos» con 5. | Máximo 5 resultados ordenados por coincidencia. |
| PA-02.2 Sin coincidencias | Memoria vacía. | Buscar cualquier frase. | Mensaje de «no encontré», sin error. |
| PA-02.3 Procedencia | Nota capturada por WhatsApp. | Abrirla. | Cada versión muestra autor, fecha y origen «whatsapp». |
| PA-02.4 Archivados | Una nota archivada. | Buscar su título exacto. | No aparece. |

![Interfaz de CU-02: vista Buscar](../../Implementación/manual-de-usuario/capturas/04-buscar.png "max_h=8")

<!-- word-table: caption=Datos de CU-02; widths=3.4,3.6,9.4 -->
| Dato | Entidad | Regla |
|---|---|---|
| Frase | Consulta | Obligatoria. |
| Resultados | Consulta | 1 a 20 en la consola; 3 si la API no recibe el número. |
| Coincidencia | Resultado | Similitud coseno entre embeddings (0 a 1). |
| Puntaje del contexto | Fragmento | 0.50 similitud + 0.20 importancia + 0.15 recencia + 0.15 confianza; un vecino del grafo vale 0.7 del de su origen. |

## Referencias

- Cockburn, Alistair. *Writing Effective Use Cases*.
- Wiegers, Karl y Beatty, Joy. *Software Requirements*. Historias y pruebas de aceptación.
- [[PENDIENTE: página o edición del PDF del curso]]
- Archivos del repositorio: `memory/src/main.py`; `memory/src/config.py`; `schemas/mindos_schemas/api/v1/memory_dto.py`; `schemas/mindos_schemas/domain/source.py`; `dashboard/src/app/(dashboard)/search/page.tsx`; `dashboard/src/components/NodeDetailPanel.tsx`; `dashboard/src/lib/api-client.ts`; `dashboard/src/components/TopNav.tsx`; `mcp_server/mindos_mcp/mindos_client.py`; `gateway/src/main.py`; `gateway/src/config.py`.

## Uso de IA

| Pregunta | Respuesta |
|---|---|
| ¿Qué herramienta se usó? | Claude (Anthropic) en Claude Code. |
| ¿Para qué? | Generar la estructura y un primer borrador a partir del código y la documentación del repositorio. En la versión 1.0, reescribirlo con el formato que pide la profesora. |
| ¿Qué cambió el equipo? | [[PENDIENTE: qué partes reescribiste, qué estaba mal o faltaba, qué decidiste distinto]] |
| ¿Quién lo revisó? | [[PENDIENTE: responsable]] lo reescribió; [[PENDIENTE: otra persona]] lo revisó. |
| ¿Qué partes son 100 % del equipo? | [[PENDIENTE]] |
