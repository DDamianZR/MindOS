# 2.3 Actores

| Campo | Valor |
|---|---|
| Proyecto | MindOS |
| Equipo | Zero Tokens (Grupo 4BV1, ESCOM-IPN) |
| Disciplina | Requerimientos |
| Responsable | Aldo Hermilo Zamora Gonzalez |
| Revisó | Diego Damian Canales Zendreros |

## Carátula de versiones

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador asistido con IA a partir del código y del plan. | Aldo Zamora |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Aldo Zamora |
| 10/12/2026 | 1.1 | Versión resumida y diagramas con una plantilla común; redacción asistida con IA. | Diego Canales |

## Contenido

Un actor es alguien o algo fuera del sistema que interactúa con él. El principal inicia el caso de uso; el secundario le da un servicio.

**Tabla 5. Actores**

| Actor | Tipo | Descripción | Casos de uso |
|---|---|---|---|
| Dueño de MindOS | Persona, principal | Única persona usuaria. Entra con contraseña y usa la consola, WhatsApp, Telegram o la línea de comandos. | Todos los de la figura de la sección 3.3, menos «Ejecutar una rutina». |
| Asistente externo (MCP) | Sistema, principal | Otro asistente, como Claude Desktop, que usa MindOS con una clave de servicio. | CU-01, CU-02 y las siete preguntas. No puede aprobar ni activar rutinas. |
| Planificador de rutinas | Tiempo, principal | Proceso interno que cada 30 segundos revisa qué rutinas activas ya llegaron a su hora. | Ejecutar una rutina. |
| WhatsApp | Sistema, secundario | Entrega los mensajes de texto, imagen, audio o documento del dueño. | CU-01. |
| Telegram | Sistema, secundario | Lleva el texto de un chat autorizado al asistente y devuelve la respuesta. | CU-03. |
| API de Claude | Sistema, secundario | Genera las respuestas del asistente y puede buscar en la web. | CU-03 y CU-05. |
| Ollama | Sistema, secundario | Calcula los embeddings y confirma contradicciones. | CU-01 y CU-02. |

La consola, la línea de comandos y la API REST no son actores: son los medios con los que el dueño llega al sistema.

Nota: La representación gráfica de los actores y sus relaciones con el sistema se encuentra en el [Diagrama general de casos de uso](../../ModAnalisis/3.03-casos-de-uso/README.md).

## Declaración de uso de IA

Usamos Claude (Anthropic) en Claude Code como apoyo para redactar los borradores iniciales a partir del código y del plan del proyecto y para sintetizar esta entrega; los diagramas finales de arquitectura, análisis y diseño se modelaron manualmente en StarUML. Los datos (requerimientos, reglas, pruebas y cifras) provienen del código y del repositorio, y el equipo revisó y validó cada artefacto antes de la entrega. Debido a que los cuatro integrantes trabajaron desde la cuenta de Diego en GitHub y Claude Code, la autoría individual de cada artefacto se registra en su carátula de versiones.
