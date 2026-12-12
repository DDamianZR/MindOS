# 3.3 Características de alto nivel y casos de uso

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

De las opciones que da la guía elegimos el diagrama general de casos de uso. Antes teníamos también un mapa de características, pero decía lo mismo con otra forma y lo quitamos.

![Figura 3. Diagrama general de casos de uso.](diagramas/Fig.%203%20-%20Casos%20de%20uso%20general%20MindOS.png)

*Figura 3. Diagrama general de casos de uso.*

Los cinco numerados (CU-01 a CU-05) son los que especificamos en 3.7 porque son los que más reglas tienen: capturar, buscar, preguntar al asistente, resolver una aprobación y programar una rutina. El asistente externo (MCP) solo llega a capturar, buscar y las siete preguntas; aprobar y activar rutinas exige la sesión del dueño (RN-08).

- Archivo editable StarUML: [Casos_de_uso.mdj](../diagramas-staruml/Casos_de_uso.mdj)

## Declaración de uso de IA

Usamos Claude (Anthropic) en Claude Code como apoyo para redactar los borradores iniciales a partir del código y del plan del proyecto y para sintetizar esta entrega; los diagramas finales de arquitectura, análisis y diseño se modelaron manualmente en StarUML. Los datos (requerimientos, reglas, pruebas y cifras) provienen del código y del repositorio, y el equipo revisó y validó cada artefacto antes de la entrega. Debido a que los cuatro integrantes trabajaron desde la cuenta de Diego en GitHub y Claude Code, la autoría individual de cada artefacto se registra en su carátula de versiones.
