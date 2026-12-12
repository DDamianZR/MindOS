# 4.2 Modelo de objetos

| Campo | Valor |
|---|---|
| Proyecto | MindOS |
| Equipo | Zero Tokens (Grupo 4BV1, ESCOM-IPN) |
| Disciplina | Modelo de diseño |
| Responsable | Diego Damian Canales Zendreros |
| Revisó | Israel Arguello Ruelas |

## Carátula de versiones

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador asistido con IA a partir del código y del plan. | Diego Canales |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Diego Canales |
| 10/12/2026 | 1.1 | Versión resumida y diagramas con una plantilla común; redacción asistida con IA. | Diego Canales |

## Contenido

Un diagrama de objetos (Weitzenfeld, cap. 4) con un caso real de los datos de demostración: una decisión que se corrigió una vez y tiene una evidencia.

![Figura 16. Diagrama de objetos.](diagramas/Fig.%2016%20-%20Diagrama%20de%20objetos.png)

*Figura 16. Diagrama de objetos.*

Aquí se ve por qué separamos objeto y versión: nodo es siempre el mismo (id 00a1) y lo que cambió fue la confianza, de 0.7 a 0.9, en una versión nueva que apunta a la anterior. La evidencia no es un campo de la decisión sino otro objeto, unido por una relación EVIDENCES con su fecha de inicio; si mañana deja de valer se le pone valid_to y no se borra.

## Declaración de uso de IA

Usamos Claude (Anthropic) en Claude Code como apoyo para redactar los borradores iniciales a partir del código y del plan del proyecto y para sintetizar esta entrega; los diagramas finales de arquitectura, análisis y diseño se modelaron manualmente en StarUML. Los datos (requerimientos, reglas, pruebas y cifras) provienen del código y del repositorio, y el equipo revisó y validó cada artefacto antes de la entrega. Debido a que los cuatro integrantes trabajaron desde la cuenta de Diego en GitHub y Claude Code, la autoría individual de cada artefacto se registra en su carátula de versiones.
