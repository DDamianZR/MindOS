# Modelo de contexto

| Campo | Valor |
|---|---|
| Proyecto | MindOS |
| Disciplina | Análisis |
| Responsable | Israel |

## Carátula de versiones

> **Eq Zero Tokens · MindOS**  
> **Documento:** 3.2 Modelo de contexto  
> **Historial de revisiones**
>
> 🟩 **I1 · Israel Arguello** (aportación 1 de 4): Modelo de ambiente y modelo de contexto

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Israel Arguello (con IA) |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Israel Arguello (con IA) |

## Contenido

Es el diagrama de contexto de C4 (nivel 1), que equivale al diagrama de contexto de Wiegers: MindOS al centro y alrededor quién le manda o le pide información. Entre corchetes va el medio.

![Diagrama de contexto (C4, nivel 1)](diagramas/d-contexto.png)

A diferencia del ambiente, aquí no aparece GitHub Actions porque no intercambia datos con el sistema en uso. Telegram funciona al revés que WhatsApp: MindOS es quien pregunta por mensajes nuevos (*long polling*), por eso la flecha sale de MindOS.

