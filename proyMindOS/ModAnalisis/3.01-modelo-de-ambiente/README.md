# 3.1 Modelo de ambiente

| Campo | Valor |
|---|---|
| Proyecto | MindOS |
| Equipo | Zero Tokens (Grupo 4BV1, ESCOM-IPN) |
| Disciplina | Modelo de análisis |
| Responsable | Israel Arguello Ruelas |
| Revisó | Diego Damian Canales Zendreros |

## Carátula de versiones

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador asistido con IA a partir del código y del plan. | Israel Arguello |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Israel Arguello |
| 10/12/2026 | 1.1 | Versión resumida y diagramas con una plantilla común; redacción asistida con IA. | Diego Canales |

## Contenido

Usamos el System Landscape de C4. MindOS aparece como una sola caja junto a las personas y sistemas con los que convive; sus partes internas (PostgreSQL, Redis, Traefik) se ven en el diagrama de contenedores (4.6) y en el despliegue (4.7).

![Figura 1. Modelo de ambiente (C4, System Landscape).](diagramas/Fig.%201%20-%20Modelo%20de%20ambiente%20%28C4%20Landscape%29.png)

*Figura 1. Modelo de ambiente (C4, System Landscape).*

El recuadro punteado es la PC del dueño: ahí corren MindOS y Ollama. Todo lo gris está fuera de nuestro control. GitHub Actions solo prueba y construye el código; no instala nada en la PC.

- Archivo editable StarUML: [Arquitectura_C4_y_Flujograma.mdj](../../ModDise%C3%B1o/diagramas-staruml/Arquitectura_C4_y_Flujograma.mdj)

## Declaración de uso de IA

Usamos Claude (Anthropic) en Claude Code como apoyo para redactar los borradores iniciales a partir del código y del plan del proyecto y para sintetizar esta entrega; los diagramas finales de arquitectura, análisis y diseño se modelaron manualmente en StarUML. Los datos (requerimientos, reglas, pruebas y cifras) provienen del código y del repositorio, y el equipo revisó y validó cada artefacto antes de la entrega. Debido a que los cuatro integrantes trabajaron desde la cuenta de Diego en GitHub y Claude Code, la autoría individual de cada artefacto se registra en su carátula de versiones.
