# Algoritmos

| Campo | Valor |
|---|---|
| Proyecto | MindOS |
| Disciplina | Análisis |
| Responsable | Aldo |

## Carátula de versiones

> **Eq Zero Tokens · MindOS**  
> **Documento:** 3.9 Algoritmos  
> **Historial de revisiones**
>
> 🟦 **A3 · Aldo Zamora** (aportación 3 de 4): Backlog, características de alto nivel y algoritmos

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Aldo Zamora (con IA) |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Aldo Zamora (con IA) |

## Contenido

De las opciones de la guía usamos un diagrama de flujo (ISO 5807) para el algoritmo que más decisiones tiene: un turno del asistente. Los círculos A y E son conectores para no cruzar líneas: A regresa a pedir la respuesta y E manda al manejo de error.

![Diagrama de flujo de un turno del asistente](diagramas/d-algoritmo-turno.png "max_h=16")

Hay dos límites para que un turno no se quede dando vueltas. Si la respuesta llega rota, se reintenta como máximo dos veces. Y si el modelo sigue pidiendo herramientas, se corta a las 10 rondas. En cualquier error el turno se deshace completo: la conversación queda como estaba antes del mensaje, para que no se guarde una respuesta a medias.

