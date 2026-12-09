# Modelo de contexto

| Campo | Valor |
|---|---|
| Proyecto | MindOS |
| Disciplina | Análisis |
| Responsable | Israel |

## Carátula de versiones

| Versión | Fecha | Autor | Descripción del cambio |
|---|---|---|---|
| 0.1 | [[PENDIENTE: fecha]] | [[PENDIENTE: autor]] | Primera versión a partir del repositorio. |
| 1.0 | [[PENDIENTE]] | [[PENDIENTE]] | [[PENDIENTE: qué se revisó o cambió]] |

## Contenido

Usamos el diagrama de contexto de C4 (Simon Brown). En el centro está MindOS, a la izquierda el usuario y alrededor los sistemas externos con los que habla: WhatsApp, la API de Claude, Ollama y los asistentes externos que se conectan por MCP.

Cómo se lee: cada caja es un sistema completo, no un servicio. Las flechas dicen qué se pide y por qué medio (entre corchetes). El usuario captura y consulta por la consola y por REST; Ollama da los embeddings; la API de Claude responde; los asistentes externos buscan y capturan por MCP.

![Diagrama de contexto C4 de MindOS. Captura de draw.io.](diagramas/d-contexto-c4.png)
