# 4.3 Modelo de robustez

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

Análisis de robustez de CU-01 según Rosenberg y Stephens: interfaces (lo que toca el actor), controles (la lógica) y entidades (lo que se guarda). Respetamos la regla de que los actores solo hablan con interfaces y las entidades solo con controles.

Lo importante del diagrama es que la pantalla y el puente de WhatsApp llegan al mismo control, «Recibir la captura», y que «Procesar la captura» ya no necesita al actor. Eso es justo lo que hace el código: Comms recibe y Memory procesa, con el evento message.received en medio. «Recibir la captura» es la ruta /comms/inbound de Comms; los otros controles son métodos de IngestionPipelineService (handle_event, _resolve_content, _ingest, _auto_link) y las entidades son las clases del dominio (3.5).

![Figura 17. Diagrama de robustez de CU-01.](diagramas/Fig.%2017%20-%20Modelo%20de%20robustez%20CU-01.png)

*Figura 17. Diagrama de robustez de CU-01.*

## Declaración de uso de IA

Usamos Claude (Anthropic) en Claude Code como apoyo para redactar los borradores iniciales a partir del código y del plan del proyecto y para sintetizar esta entrega; los diagramas finales de arquitectura, análisis y diseño se modelaron manualmente en StarUML. Los datos (requerimientos, reglas, pruebas y cifras) provienen del código y del repositorio, y el equipo revisó y validó cada artefacto antes de la entrega. Debido a que los cuatro integrantes trabajaron desde la cuenta de Diego en GitHub y Claude Code, la autoría individual de cada artefacto se registra en su carátula de versiones.
