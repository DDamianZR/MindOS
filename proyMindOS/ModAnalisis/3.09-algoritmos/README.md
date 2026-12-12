# 3.9 Algoritmos

| Campo | Valor |
|---|---|
| Proyecto | MindOS |
| Equipo | Zero Tokens (Grupo 4BV1, ESCOM-IPN) |
| Disciplina | Modelo de análisis |
| Responsable | Aldo Hermilo Zamora Gonzalez |
| Revisó | Diego Damian Canales Zendreros |

## Carátula de versiones

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador asistido con IA a partir del código y del plan. | Aldo Zamora |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Aldo Zamora |
| 10/12/2026 | 1.1 | Versión resumida y diagramas con una plantilla común; redacción asistida con IA. | Diego Canales |

## Contenido

De las opciones de la guía usamos un diagrama de flujo (ISO 5807) para el algoritmo que más decisiones tiene: un turno del asistente. Los círculos A y E son conectores para no cruzar líneas: A regresa a pedir la respuesta y E manda al manejo de error.

![Figura 13. Diagrama de flujo de un turno del asistente.](diagramas/Fig.%2013%20-%20Diagrama%20de%20flujo%20turno%20del%20asistente.png)

*Figura 13. Diagrama de flujo de un turno del asistente.*

Hay dos límites para que un turno no se quede dando vueltas. Si la respuesta llega rota, se reintenta como máximo dos veces. Y si el modelo sigue pidiendo herramientas, se corta a las 10 rondas. En cualquier error el turno se deshace completo: la conversación queda como estaba antes del mensaje, para que no se guarde una respuesta a medias.

- Archivo editable StarUML: [Arquitectura_C4_y_Flujograma.mdj](../../ModDise%C3%B1o/diagramas-staruml/Arquitectura_C4_y_Flujograma.mdj)

## Declaración de uso de IA

Usamos Claude (Anthropic) en Claude Code como apoyo para redactar los borradores iniciales a partir del código y del plan del proyecto y para sintetizar esta entrega; los diagramas finales de arquitectura, análisis y diseño se modelaron manualmente en StarUML. Los datos (requerimientos, reglas, pruebas y cifras) provienen del código y del repositorio, y el equipo revisó y validó cada artefacto antes de la entrega. Debido a que los cuatro integrantes trabajaron desde la cuenta de Diego en GitHub y Claude Code, la autoría individual de cada artefacto se registra en su carátula de versiones.
