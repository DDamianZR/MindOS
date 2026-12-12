# 7.1 Capturas de interfaz y diapositivas para el video

| Campo | Valor |
|---|---|
| Proyecto | MindOS |
| Equipo | Zero Tokens (Grupo 4BV1, ESCOM-IPN) |
| Disciplina | Implementación y pruebas |
| Responsable | Jennifer Rueda Manzano |
| Revisó | Diego Damian Canales Zendreros |

## Carátula de versiones

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador asistido con IA a partir del código y del plan. | Jennifer Rueda |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Jennifer Rueda |
| 10/12/2026 | 1.1 | Versión resumida y diagramas con una plantilla común; redacción asistida con IA. | Diego Canales |

## Contenido

Se preparó la presentación [Capturas IU_MindOS_ZeroTokens_4BV1.pptx](../Capturas%20IU_MindOS_ZeroTokens_4BV1.pptx) con la carátula institucional del equipo **Zero Tokens** (incluidos los cuatro recuadros `[Insertar foto]` para pegar las fotografías de los integrantes antes de subirla a Teams) y exactamente **10 capturas de interfaz** tomadas sobre la consola con `scripts/demo_escom.py`.

### Orden de las 10 capturas en la presentación

| Diapositiva | Pantalla | Ruta | Archivo de captura | Qué se muestra |
|---:|---|---|---|---|
| 2 | Entrar | `/login` | [01-login.png](../../Implementaci%C3%B3n/manual-de-usuario/capturas/01-login.png) | Inicio de sesión del dueño en MindOS. |
| 3 | Inicio | `/inicio` | [02-inicio.png](../../Implementaci%C3%B3n/manual-de-usuario/capturas/02-inicio.png) | Banda de bienvenida, métricas y resumen por tipo y origen. |
| 4 | Buscar | `/search` | [04-buscar.png](../../Implementaci%C3%B3n/manual-de-usuario/capturas/04-buscar.png) | Resultados de búsqueda y puntuación de coincidencia/importancia. |
| 5 | Grafo | `/graph` | [06-grafo.png](../../Implementaci%C3%B3n/manual-de-usuario/capturas/06-grafo.png) | Conexiones del Trabajo Terminal con personas, pruebas y decisiones. |
| 6 | Línea de tiempo | `/timeline` | [07-timeline.png](../../Implementaci%C3%B3n/manual-de-usuario/capturas/07-timeline.png) | Evolución de las tres versiones del objetivo del TT. |
| 7 | Contradicciones | `/contradictions` | [08-contradicciones.png](../../Implementaci%C3%B3n/manual-de-usuario/capturas/08-contradicciones.png) | Pares de afirmaciones enfrentadas con nivel de confianza. |
| 8 | Razonamiento | `/explain` | [09-razonamiento.png](../../Implementaci%C3%B3n/manual-de-usuario/capturas/09-razonamiento.png) | Decisión YOLOv8s, evidencia de respaldo y episodio del agente. |
| 9 | Asistente | `/assistant` | [10-asistente.png](../../Implementaci%C3%B3n/manual-de-usuario/capturas/10-asistente.png) | Respuesta en streaming con citas `«»` y panel de fuentes. |
| 10 | Capturar | `/capture` | [11-capturar.png](../../Implementaci%C3%B3n/manual-de-usuario/capturas/11-capturar.png) | Registro de nueva nota con confirmación en segundo plano. |
| 11 | Rutinas | `/routines` | [12-rutinas.png](../../Implementaci%C3%B3n/manual-de-usuario/capturas/12-rutinas.png) | Rutinas programadas, cron y estado de ejecución. |

### Recorrido del video ejecutivo (Tabla 36)

| N.º | Pantalla | Qué se muestra |
|---|---|---|
| 1 | Título | El problema: lo que pensamos queda disperso en chats, notas y archivos. |
| 2 | Equipo | Los cuatro integrantes en Teams. |
| 3 | Inicio | La visión y las cifras de la memoria. |
| 4 | Capturar | Una nota nueva (CU-01). |
| 5 | Buscar | Búsqueda por significado con el origen de la nota (CU-02). |
| 6 | Grafo | Conexiones entre notas, personas y decisiones. |
| 7 | Línea de tiempo | Las versiones de un mismo objetivo. |
| 8 | Contradicciones | Dos fechas distintas para la misma evaluación. |
| 9 | Asistente | Una respuesta con citas (CU-03). |
| 10 | Razonamiento | Evidencia y pasos detrás de una decisión. |
| 11 | Rutinas y aprobaciones | CU-04 y CU-05. |
| 12 | Canales y arquitectura | WhatsApp, Telegram, MCP y el despliegue. |
| 13 | Cierre | Logo y equipo. |

**Estado del video:** el corte guía con voces sintéticas está en [video/mindos-agente-personal.mp4](../video/mindos-agente-personal.mp4). El video definitivo para entregar (`Video_MindOS_ZeroTokens_4BV1.mp4`) se graba en Microsoft Teams con los cuatro integrantes y sus cámaras abiertas siguiendo este recorrido.

## Declaración de uso de IA

Usamos Claude (Anthropic) en Claude Code como apoyo para redactar los borradores iniciales a partir del código y del plan del proyecto y para sintetizar esta entrega; los diagramas finales de arquitectura, análisis y diseño se modelaron manualmente en StarUML. Los datos (requerimientos, reglas, pruebas y cifras) provienen del código y del repositorio, y el equipo revisó y validó cada artefacto antes de la entrega. Debido a que los cuatro integrantes trabajaron desde la cuenta de Diego en GitHub y Claude Code, la autoría individual de cada artefacto se registra en su carátula de versiones.
