# Características de alto nivel: casos de uso

| Campo | Valor |
|---|---|
| Proyecto | MindOS |
| Disciplina | Análisis |
| Responsable | Aldo |

## Carátula de versiones

| Versión | Fecha | Autor | Descripción del cambio |
|---|---|---|---|
| 0.1 | [[PENDIENTE: fecha]] | [[PENDIENTE: autor]] | Primera versión a partir del repositorio. |
| 1.0 | [[PENDIENTE]] | [[PENDIENTE]] | [[PENDIENTE: qué se revisó o cambió]] |

## Contenido

Para las características de alto nivel, además del mapa de la sección 2.6, hicimos el diagrama general de casos de uso. Lo dividimos en dos: captura y consulta. Este es el de captura.

Cómo se lee: el dueño de MindOS y el asistente por MCP inician «Capturar conocimiento». Las relaciones «include» son pasos que siempre ocurren (registrar procedencia, deduplicar, autoenlazar); las «extend» solo ocurren con una condición (extraer texto si trae adjunto, detectar contradicciones si es un hecho o hipótesis). WhatsApp y Ollama son actores de sistema.

![Diagrama de casos de uso de captura de conocimiento. Captura de draw.io.](diagramas/d-casos-de-uso.png)
