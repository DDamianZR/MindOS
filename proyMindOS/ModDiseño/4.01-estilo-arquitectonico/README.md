# 4.1 Estilo arquitectónico

| Campo | Valor |
|---|---|
| Proyecto | MindOS |
| Equipo | Zero Tokens (Grupo 4BV1, ESCOM-IPN) |
| Disciplina | Modelo de diseño |
| Responsable | Israel Arguello Ruelas |
| Revisó | Diego Damian Canales Zendreros |

## Carátula de versiones

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador asistido con IA a partir del código y del plan. | Israel Arguello |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Israel Arguello |
| 10/12/2026 | 1.1 | Versión resumida y diagramas con una plantilla común; redacción asistida con IA. | Diego Canales |

## Contenido

Tomamos como referencia los estilos del capítulo 6 de Bruegge y Dutoit. MindOS combina tres:

Microservicios (cliente/servidor): Gateway, Memory, Agents y Comms son procesos separados con su API REST. El Gateway es la única entrada.

Capas cerradas con puertos y adaptadores (hexagonal): dentro de cada servicio, el dominio y la aplicación no importan nada de infraestructura; la base, Ollama o Claude entran por un puerto.

Publicar/suscribir: Comms publica message.received en Redis Streams y Memory lo consume con su grupo de consumidores.

![Figura 15. Estilo arquitectónico de MindOS.](diagramas/Fig.%2015%20-%20Estilo%20arquitect%C3%B3nico%20de%20MindOS.png)

*Figura 15. Estilo arquitectónico de MindOS.*

Por qué así: lo que más cambia son los proveedores. El modelo puede ser Claude, Ollama o uno simulado para pruebas, y la demo usa adaptadores en memoria en lugar de Postgres; con puertos eso es cambiar un adaptador y no tocar el dominio. El bus deja que un mensaje de WhatsApp se acepte aunque Memory esté ocupado. El costo es que hay más procesos que levantar; para la demo hay un script (scripts/dev_stack.py) que arranca todo en local.

- Archivo editable StarUML: [Arquitectura_C4_y_Flujograma.mdj](../diagramas-staruml/Arquitectura_C4_y_Flujograma.mdj)

## Declaración de uso de IA

Usamos Claude (Anthropic) en Claude Code como apoyo para redactar los borradores iniciales a partir del código y del plan del proyecto y para sintetizar esta entrega; los diagramas finales de arquitectura, análisis y diseño se modelaron manualmente en StarUML. Los datos (requerimientos, reglas, pruebas y cifras) provienen del código y del repositorio, y el equipo revisó y validó cada artefacto antes de la entrega. Debido a que los cuatro integrantes trabajaron desde la cuenta de Diego en GitHub y Claude Code, la autoría individual de cada artefacto se registra en su carátula de versiones.
