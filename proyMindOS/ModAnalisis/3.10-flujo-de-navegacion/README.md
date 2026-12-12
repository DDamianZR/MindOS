# Flujo de navegación de la consola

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
> **Documento:** 3.10 Flujo de navegación  
> **Historial de revisiones**
>
> 🟪 **J3 · Jennifer Rueda** (aportación 3 de 4): Flujo de navegación y storyboard

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Jennifer Rueda (con IA) |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Jennifer Rueda (con IA) |

## Contenido

Modelamos la navegación como máquina de estados: cada pantalla es un estado y las flechas son lo que hace cambiar de pantalla.

![Flujo de navegación de la consola](diagramas/d-navegacion.png)

Como hay un menú lateral, desde cualquier pantalla se llega a cualquier otra; dibujar todas esas flechas daba más de cien líneas, así que las metimos en el estado compuesto «Con sesión». Lo que sí dibujamos son los saltos que no vienen del menú: la ficha o cita que abre Explicar, y el regreso a Login cuando la sesión vence.

Para el *storyboard* (User Interface Flow Diagram) no hicimos otra figura: las pantallas reales están en la especificación de cada caso de uso (3.7) y las diez capturas del video están en 5.3, en el mismo orden en que se recorre la consola.

## Referencias

- OMG, *OMG Unified Modeling Language*, diagrama de máquina de estados. [[PENDIENTE: edición y apartado que pide el PDF del curso]]
- Scott W. Ambler, *User Interface Flow Diagram* (Agile Modeling), como antecedente del flujo de pantallas. [[PENDIENTE: confirmar si el curso cita a Ambler o a otra fuente]]
- Archivos del repositorio en los que se basa: `dashboard/src/app/page.tsx`, `dashboard/src/app/login/page.tsx`, `dashboard/src/app/produccion/page.tsx`, `dashboard/src/app/(dashboard)/layout.tsx`, `dashboard/src/app/(dashboard)/inicio/page.tsx`, `dashboard/src/app/(dashboard)/assistant/page.tsx`, `dashboard/src/app/(dashboard)/search/page.tsx`, `dashboard/src/app/(dashboard)/graph/page.tsx`, `dashboard/src/app/(dashboard)/timeline/page.tsx`, `dashboard/src/app/(dashboard)/capture/page.tsx`, `dashboard/src/app/(dashboard)/explain/page.tsx`, `dashboard/src/app/(dashboard)/cognitive/page.tsx`, `dashboard/src/app/(dashboard)/contradictions/page.tsx`, `dashboard/src/app/(dashboard)/routines/page.tsx`, `dashboard/src/app/(dashboard)/approvals/page.tsx`, `dashboard/src/app/(dashboard)/diagrams/page.tsx`, `dashboard/src/components/TopNav.tsx`, `dashboard/src/components/NodeDetailPanel.tsx`, `dashboard/src/components/assistant/AnswerProse.tsx`, `dashboard/src/components/assistant/Marginalia.tsx`, `dashboard/src/components/guide/DemoGuide.tsx`, `dashboard/src/lib/auth.tsx`, `dashboard/src/app/manifest.ts`, `dashboard/src/app/api/share-target/route.ts`, `dashboard/public/sw.js`, `gateway/src/main.py`.

## Uso de IA

| Pregunta | Respuesta |
|---|---|
| ¿Qué herramienta se usó? | Claude (Anthropic) en Claude Code. |
| ¿Para qué? | Generar la estructura y un primer borrador a partir del código y la documentación del repositorio. En la versión 1.0, reescribirlo con el formato que pide la profesora. |
| ¿Qué cambió el equipo? | [[PENDIENTE: qué partes reescribiste, qué estaba mal o faltaba, qué decidiste distinto]] |
| ¿Quién lo revisó? | [[PENDIENTE: responsable]] lo reescribió; [[PENDIENTE: otra persona]] lo revisó. |
| ¿Qué partes son 100 % del equipo? | [[PENDIENTE]] |
