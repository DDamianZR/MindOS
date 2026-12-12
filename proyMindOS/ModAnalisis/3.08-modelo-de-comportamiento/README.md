# 3.8 Modelo de comportamiento

| Campo | Valor |
|---|---|
| Proyecto | MindOS |
| Equipo | Zero Tokens (Grupo 4BV1, ESCOM-IPN) |
| Disciplina | Modelo de análisis |
| Responsable | Diego Damian Canales Zendreros |
| Revisó | Israel Arguello Ruelas |

## Carátula de versiones

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador asistido con IA a partir del código y del plan. | Diego Canales |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Diego Canales |
| 10/12/2026 | 1.1 | Versión resumida y diagramas con una plantilla común; redacción asistida con IA. | Diego Canales |

## Contenido

Hicimos diagramas de actividades para los dos escenarios con más caminos, CU-01 y CU-03, y una máquina de estados para el objeto cognitivo. La rutina también tiene máquina de estados, pero la pusimos en el modelo de interacción (4.4) porque ahí explica cómo reacciona el objeto a los eventos del planificador.

![Figura 10. Diagrama de actividades de CU-01 Capturar conocimiento.](diagramas/Fig.%2010%20-%20Actividades%20CU-01%20Capturar%20conocimiento.png)

*Figura 10. Diagrama de actividades de CU-01 Capturar conocimiento.*

La barra de bifurcación después de «Recibir la captura» refleja lo que pasa en el código: Comms contesta al instante y el procesamiento sigue en otro servicio. Por eso el dueño ve «Capturado» aunque todavía no se calcule el embedding, y si después resulta que el archivo no tenía texto, la captura se descarta sin avisarle.

![Figura 11. Diagrama de actividades de CU-03 Preguntar al asistente.](diagramas/Fig.%2011%20-%20Actividades%20CU-03%20Preguntar%20al%20asistente.png)

*Figura 11. Diagrama de actividades de CU-03 Preguntar al asistente.*

El ciclo de herramientas es el centro del asistente: el modelo puede pedir buscar en la memoria, después guardar, después volver a buscar, y cada vez se le regresa el resultado. El detalle de cuándo se corta ese ciclo está en el algoritmo (3.9).

![Figura 12. Diagrama de estados del objeto cognitivo.](diagramas/Fig.%2012%20-%20Estados%20del%20objeto%20cognitivo.png)

*Figura 12. Diagrama de estados del objeto cognitivo.*

El estado corresponde a la última versión. Cuando llega una versión nueva se incrementa el número y la versión previa pasa a Superado (superseded) sin borrarse, conservando el historial completo (RN-01).

## Declaración de uso de IA

Usamos Claude (Anthropic) en Claude Code como apoyo para redactar los borradores iniciales a partir del código y del plan del proyecto y para sintetizar esta entrega; los diagramas finales de arquitectura, análisis y diseño se modelaron manualmente en StarUML. Los datos (requerimientos, reglas, pruebas y cifras) provienen del código y del repositorio, y el equipo revisó y validó cada artefacto antes de la entrega. Debido a que los cuatro integrantes trabajaron desde la cuenta de Diego en GitHub y Claude Code, la autoría individual de cada artefacto se registra en su carátula de versiones.
