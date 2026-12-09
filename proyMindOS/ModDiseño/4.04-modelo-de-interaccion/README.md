# Modelo de interacción y dinámico

| Campo | Valor |
|---|---|
| Proyecto | MindOS |
| Disciplina | Diseño |
| Responsable | Diego |

## Carátula de versiones

| Versión | Fecha | Autor | Descripción del cambio |
|---|---|---|---|
| 0.1 | [[PENDIENTE: fecha]] | [[PENDIENTE: autor]] | Primera versión a partir del repositorio. |
| 1.0 | [[PENDIENTE]] | [[PENDIENTE]] | [[PENDIENTE: qué se revisó o cambió]] |

## Contenido

Del análisis de robustez sacamos los diagramas de secuencia y de comunicación. El de secuencia muestra cómo el Gateway autentica, limita peticiones y reenvía al servicio interno; el de comunicación, un turno del asistente desde la consola hasta la API de Claude y Memory.

![Diagrama de secuencia de autenticación y proxy en el Gateway. Captura de draw.io.](diagramas/d-secuencia.png)

Cómo se lee: los números dan el orden de los mensajes. La consola abre el turno (1), el Gateway lo pasa a Agents (2), Agents le pide la respuesta a Claude (3) y, cuando el modelo pide herramientas, consulta Memory (5 a 9). Las respuestas regresan como eventos SSE (10 a 12).

![Diagrama de comunicación de un turno del asistente. Captura de draw.io.](diagramas/d-comunicacion.png)
