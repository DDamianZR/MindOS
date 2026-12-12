# 3.5 Modelo de dominio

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
| 01/12/2026 | 0.1 | Primer borrador asistido con IA a partir del código y del plan. | Aldo Zamora |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Aldo Zamora |
| 10/12/2026 | 1.1 | Versión resumida y diagramas con una plantilla común; redacción asistida con IA. | Diego Canales |

## Contenido

Diagrama de clases UML conceptual: atributos principales y asociaciones con su multiplicidad, sin métodos ni detalles de la base.

![Figura 4. Modelo de dominio (versión 1).](diagramas/Fig.%204%20-%20Modelo%20de%20dominio%20MindOS.png)

*Figura 4. Modelo de dominio (versión 1).*

Hay dos partes. Arriba está lo que se sabe: un ObjetoCognitivo se compone de una o más versiones, y cada versión puede venir de una Fuente y tener evidencias. La identidad está en el objeto y el contenido en la versión; así un cambio nunca pisa lo anterior (RN-01). Abajo está cómo se llegó a algo: un episodio del agente con sus pasos, y cada paso cita los objetos que usó. Relacion une dos objetos y tiene su propia vigencia, por eso es una clase y no solo una línea.

- Archivo editable StarUML: [Casos_de_uso.mdj](../diagramas-staruml/Casos_de_uso.mdj)

## Declaración de uso de IA

Usamos Claude (Anthropic) en Claude Code como apoyo para redactar los borradores iniciales a partir del código y del plan del proyecto y para sintetizar esta entrega; los diagramas finales de arquitectura, análisis y diseño se modelaron manualmente en StarUML. Los datos (requerimientos, reglas, pruebas y cifras) provienen del código y del repositorio, y el equipo revisó y validó cada artefacto antes de la entrega. Debido a que los cuatro integrantes trabajaron desde la cuenta de Diego en GitHub y Claude Code, la autoría individual de cada artefacto se registra en su carátula de versiones.
