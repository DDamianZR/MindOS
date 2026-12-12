# User Interface Flow Diagram (storyboard)

> **Borrador generado con IA — pendiente de revisión y reescritura por el equipo.**
> Este archivo es un punto de partida. Antes de entregarlo, la persona responsable lo revisa contra
> el sistema, lo reescribe con sus palabras, completa los `[[PENDIENTE: …]]` y borra este aviso.

| Campo | Valor |
|---|---|
| Proyecto | MindOS |
| Disciplina | Diseño |
| Responsable | Jennifer |
| Revisó | [[PENDIENTE]] |

## Carátula de versiones

> **Eq Zero Tokens · MindOS**  
> **Documento:** Storyboard (va dentro de 3.10)  
> **Historial de revisiones**
>
> 🟪 **J3 · Jennifer Rueda** (aportación 3 de 4): Flujo de navegación y storyboard

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Jennifer Rueda (con IA) |
| 03/12/2026 | 0.2 | Contenido completo y diagramas. | Jennifer Rueda (con IA) |
| 08/12/2026 | 0.3 | Carátula y carpeta propia del artefacto. | Jennifer Rueda (con IA) |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora; redacción asistida con IA. | Jennifer Rueda (con IA) |

## Contenido

Formato: storyboard de la interfaz. Cuenta, escena por escena, cómo el dueño usa la consola para una tarea completa: capturar una idea en el momento y recuperarla semanas después con su fuente.

![Storyboard «Capturar y recuperar»](diagramas/d-storyboard.png)

<!-- word-table: caption=Escenas del storyboard; widths=1.4,2.6,5.6,6.4 -->
| Escena | Pantalla | Qué hace el dueño | Qué muestra el sistema |
|---|---|---|---|
| 1 | Inicio | Abre la consola y pulsa «Capturar algo». | La portada con las cifras de su memoria y los accesos a Preguntar y Capturar. |
| 2 | Capturar | Escribe «La Dra. Ríos pidió agregar una sección de trabajos relacionados con al menos 10 artículos de 2023 en adelante.» y pulsa Guardar. | «Capturado (id …). Se procesará en segundo plano.» Si no hay red, la captura espera en la cola. |
| 3 | Buscar | Semanas después busca «trabajos relacionados artículos». | La nota aparece entre los resultados con su coincidencia, y el contexto para citar. |
| 4 | Asistente | Pregunta «¿Qué me pidió la Dra. Ríos?». | La respuesta cita la nota por su título y muestra la fuente. |
| 5 | Razonamiento | Abre la fuente citada. | La cadena que explica de dónde salió la nota: versión, autor, fecha y origen. |

Las pantallas de cada escena aparecen en el diseño de la interfaz de la especificación de requerimientos (CU-01, CU-02 y CU-03).

## Referencias

- Scott W. Ambler, *User Interface Flow Diagram* / storyboard (Agile Modeling). [[PENDIENTE: la fuente exacta que nombra el PDF del curso, con página]]
- Archivos del repositorio en los que se basa: `dashboard/src/content/guia-demo.ts`, `docs/demo/guia-demo.md`, `scripts/demo_escom.py`, `dashboard/src/app/(dashboard)/capture/page.tsx`, `dashboard/src/app/(dashboard)/search/page.tsx`, `dashboard/src/app/(dashboard)/assistant/page.tsx`, `dashboard/src/app/(dashboard)/explain/page.tsx`, `dashboard/src/app/(dashboard)/approvals/page.tsx`, `dashboard/src/components/TopNav.tsx`, `dashboard/src/components/assistant/Composer.tsx`, `dashboard/src/components/assistant/AnswerProse.tsx`, `dashboard/src/components/assistant/Marginalia.tsx`, `dashboard/src/lib/offline-queue.ts`, `telegram/src/application/services/conversation_service.py`, `agents/src/application/assistant/toolbox.py`, `agents/src/api/approvals_router.py`.

## Uso de IA

| Pregunta | Respuesta |
|---|---|
| ¿Qué herramienta se usó? | Claude (Anthropic) en Claude Code. |
| ¿Para qué? | Generar la estructura y un primer borrador a partir del código y la documentación del repositorio. En la versión 1.0, reescribirlo con el formato que pide la profesora. |
| ¿Qué cambió el equipo? | [[PENDIENTE: qué partes reescribiste, qué estaba mal o faltaba, qué decidiste distinto]] |
| ¿Quién lo revisó? | [[PENDIENTE: responsable]] lo reescribió; [[PENDIENTE: otra persona]] lo revisó. |
| ¿Qué partes son 100 % del equipo? | [[PENDIENTE]] |
