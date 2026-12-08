# Algoritmos

| Campo | Valor |
|---|---|
| Proyecto | MindOS |
| Disciplina | Análisis |
| Responsable | Diego |

## Contenido

Elegimos diagrama de flujo (ISO 5807) para el turno del asistente, que es el algoritmo más difícil del sistema: el modelo puede pedir herramientas varias veces antes de responder, y hay que cortar si se pasa de las rondas permitidas, si la respuesta se corta o si la API falla. Los círculos «A» y «E» son conectores: «A» regresa a pedir otra respuesta y «E» lleva a revertir el turno.

![Diagrama de flujo del turno del asistente. Captura de draw.io.](diagramas/d-algoritmo.png)
