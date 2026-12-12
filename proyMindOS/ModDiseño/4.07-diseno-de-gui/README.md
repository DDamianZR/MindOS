# 4.7 Diseño de la interfaz gráfica (GUI)

| Campo | Valor |
|---|---|
| Proyecto | MindOS |
| Equipo | Zero Tokens (Grupo 4BV1, ESCOM-IPN) |
| Disciplina | Modelo de diseño |
| Responsable | Jennifer Rueda Manzano |
| Revisó | Diego Damian Canales Zendreros |

## Carátula de versiones

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador asistido con IA a partir del código y del plan. | Jennifer Rueda |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Jennifer Rueda |
| 10/12/2026 | 1.1 | Versión resumida y diagramas con una plantilla común; redacción asistida con IA. | Diego Canales |

## Contenido

La consola web de MindOS está construida en Next.js (`dashboard/`) con un menú superior (`dashboard/src/components/TopNav.tsx`) que organiza las vistas por intención del dueño:

- **Inicio (`/inicio`)**: resumen de nodos, versiones, contradicciones, turnos del asistente y actividad reciente.
- **Asistente (`/assistant`)**: conversación en streaming con citas a la memoria entre `«»` y enlaces web con título y dominio, más el panel lateral de fuentes consultadas.
- **Memoria**: **Buscar** (`/search`), **Grafo** (`/graph`), **Línea de tiempo** (`/timeline`) y **Capturar** (`/capture`).
- **Pensamiento**: **Razonamiento** (`/explain`), **Siete preguntas** (`/ask`) y **Contradicciones** (`/contradictions`).
- **Agentes**: **Rutinas** (`/routines`) y **Aprobaciones** (`/approvals`).
- **Diagramas (`/diagrams`)** y **Producción (`/produccion`)**: esta última a dos clics (desde Diagramas) y el resto de las vistas a un clic, cumpliendo **RNF-14**.

### Referencias visuales

- Las pantallas específicas de los cinco casos de uso se detallan en [3.7 Especificación de casos de uso](../../ModAnalisis/3.07-especificacion-de-casos-de-uso/README.md) (Fig. 5 a Fig. 9).
- Las capturas completas del sistema en funcionamiento están en [Manual de usuario](../../Implementaci%C3%B3n/manual-de-usuario/README.md) y en [Capturas IU_MindOS_ZeroTokens_4BV1.pptx](../../VideoEntrega/Capturas%20IU_MindOS_ZeroTokens_4BV1.pptx).

## Declaración de uso de IA

Usamos Claude (Anthropic) en Claude Code como apoyo para redactar los borradores iniciales a partir del código y del plan del proyecto y para sintetizar esta entrega; los diagramas finales de arquitectura, análisis y diseño se modelaron manualmente en StarUML. Los datos (requerimientos, reglas, pruebas y cifras) provienen del código y del repositorio, y el equipo revisó y validó cada artefacto antes de la entrega. Debido a que los cuatro integrantes trabajaron desde la cuenta de Diego en GitHub y Claude Code, la autoría individual de cada artefacto se registra en su carátula de versiones.
