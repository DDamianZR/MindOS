# Especificación de requerimientos — CU-01 Capturar conocimiento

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

<!-- word-table: caption=Ficha de CU-01; widths=3.4,13.0 -->
| Campo | Valor |
|---|---|
| Actores | Dueño (o asistente externo por MCP); secundarios: WhatsApp y Ollama |
| Pre / poscondición | Sesión iniciada o clave de servicio válida / existe una versión nueva con su origen; nada se borra. |
| Reglas | RN-01, RN-03, RN-05, RN-06 |

**Flujo básico**

1. El dueño abre Capturar, escribe una nota y, si quiere, adjunta una imagen, audio o PDF.
2. Pulsa Guardar.
3. El sistema responde «Capturado. Se procesará en segundo plano.»
4. Si hay archivo, extrae su texto (OCR o transcripción) y lo une a la nota.
5. Calcula el embedding y lo compara con lo guardado.
6. Guarda el objeto con su primera versión y su origen.
7. Lo enlaza con las notas parecidas que confirme el modelo.

**Alternativas**

- **A1 WhatsApp.** En 1 el dueño manda el mensaje al número enlazado; sigue en 3 con origen WhatsApp.
- **A2 Casi duplicado.** En 5, si la similitud con un objeto activo es ≥ 0.92, se enlaza como duplicado.
- **A3 Hecho o hipótesis.** Después de 6 se compara con los cinco más parecidos de esos tipos y, si el modelo lo confirma, se marca «contradice».
- **A4 Sin conexión.** En 3 la consola guarda la captura en una cola local y la manda al volver la red.
- **A5 Vacía.** En 4, si no queda texto, se descarta.
- **A6 Sesión vencida.** En 3 se muestra «Credenciales inválidas o ausentes» y no se guarda nada.

**Historias de usuario** (del backlog, 2.6). HU-03 guardar una nota con su tipo y su versión; HU-04 que la captura guarde de dónde vino; HU-07 que un reenvío casi idéntico quede enlazado y no como copia; HU-14 que un hecho o hipótesis que choca con otro quede marcado; HU-18 capturar por consola, CLI o API con el mismo proceso; HU-19 mandar texto, fotos, audios o PDF por WhatsApp; HU-21 que imágenes, PDF y audios se vuelvan texto; HU-24 guardar desde un asistente externo por MCP; HU-25 capturar sin conexión y que la nota espere a la red.

<!-- word-table: caption=Pruebas de aceptación de CU-01; widths=3.2,3.4,4.4,5.4 -->
| Prueba | Condición | Pasos | Resultado esperado |
|---|---|---|---|
| PA-01.1 Captura normal | Sesión iniciada. | Escribir «Idea de prueba» y guardar. | Sale «Capturado (id …)» y la nota aparece en Buscar. |
| PA-01.2 Formulario vacío | Sesión iniciada. | Abrir Capturar sin texto ni archivo. | Guardar está deshabilitado. |
| PA-01.3 PDF | Un PDF con texto. | Adjuntarlo con una nota corta. | El objeto tiene la nota más el texto del PDF; origen «pdf». |
| PA-01.4 Casi idéntico | Existe «Reunión el viernes a las 10». | Capturar «reunión el viernes a las 10». | Queda enlazada como duplicado; no salen dos notas sueltas. |
| PA-01.5 Sin conexión | Red desconectada. | Guardar y reconectar. | «Se sincronizaron 1 captura(s) pendiente(s).» |
| PA-01.6 WhatsApp | Número enlazado. | Mandar un texto. | Aparece en Buscar con origen WhatsApp. |

![Interfaz de CU-01: vista Capturar](../../Implementación/manual-de-usuario/capturas/11-capturar.png "max_h=8")

<!-- word-table: caption=Datos de CU-01; widths=3.4,3.6,9.4 -->
| Dato | Entidad | Regla |
|---|---|---|
| Título | Versión | Hasta 255 caracteres; por los canales se toman los primeros 80 del texto. |
| Contenido | Versión | Obligatorio: nota más el texto extraído. |
| Tipo | Objeto | Nota por omisión; hecho o hipótesis activan A3. |
| Origen | Fuente | Consola, WhatsApp, CLI, agente, imagen, audio o PDF. |
| Duplicado de | Relación | Solo si la similitud es ≥ 0.92. |

## Referencias

- Cockburn, Alistair. *Writing Effective Use Cases*. El texto de la sección 1 sigue ese esquema (actor, precondiciones, disparador, flujo básico, extensiones, postcondiciones).
- Wiegers, Karl y Beatty, Joy. *Software Requirements*. Historias, criterios de aceptación y pruebas de aceptación.
- [[PENDIENTE: página o edición del PDF del curso que pide esta especificación]]
- Archivos del repositorio: `comms/src/main.py`; `comms/src/cli.py`; `whatsapp/src/message_utils.js`; `telegram/src/application/services/conversation_service.py`; `mcp_server/mindos_mcp/server.py`; `mcp_server/mindos_mcp/mindos_client.py`; `memory/src/main.py`; `memory/src/application/services/ingestion_pipeline.py`; `memory/src/config.py`; `memory/src/application/services/contradiction_detector.py`; `gateway/src/main.py`; `gateway/src/config.py`; `agents/src/application/assistant/toolbox.py`; `schemas/mindos_schemas/api/v1/memory_dto.py`; `schemas/mindos_schemas/domain/source.py`; `schemas/mindos_schemas/domain/object_type.py`; `dashboard/src/app/(dashboard)/capture/page.tsx`; `dashboard/src/lib/api-client.ts`.

## Uso de IA

| Pregunta | Respuesta |
|---|---|
| ¿Qué herramienta se usó? | Claude (Anthropic) en Claude Code. |
| ¿Para qué? | Generar la estructura y un primer borrador a partir del código y la documentación del repositorio. En la versión 1.0, reescribirlo con el formato que pide la profesora. |
| ¿Qué cambió el equipo? | [[PENDIENTE: qué partes reescribiste, qué estaba mal o faltaba, qué decidiste distinto]] |
| ¿Quién lo revisó? | [[PENDIENTE: responsable]] lo reescribió; [[PENDIENTE: otra persona]] lo revisó. |
| ¿Qué partes son 100 % del equipo? | [[PENDIENTE]] |
