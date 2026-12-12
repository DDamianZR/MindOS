# 4.6 Modelo de despliegue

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

Diagrama de despliegue en estilo C4: nodos de despliegue con los contenedores que corren en cada uno.

PC del dueño (lo que se usa en la demo). Windows 11 sin Docker. Los servicios corren como procesos de Python en 127.0.0.1 y la consola en localhost:3000. Memory usa adaptadores en memoria, así que no hace falta Postgres. Telegram solo arranca si hay token.

Servidor Ubuntu (despliegue objetivo). infra/docker-compose.yml levanta todo en la red mindos-net. Solo Traefik publica puertos (80 y 443); PostgreSQL, Redis y los adjuntos guardan sus datos en volúmenes. Ollama corre en el anfitrión. Este despliegue está escrito pero falta probarlo en un servidor real (HU-38 a HU-40, «En revisión»).

![Figura 24. Diagrama de despliegue.](diagramas/Fig.%2024%20-%20Diagrama%20de%20despliegue%20%28C4%29.png)

*Figura 24. Diagrama de despliegue.*

- Archivo editable StarUML: [Arquitectura_C4_y_Flujograma.mdj](../diagramas-staruml/Arquitectura_C4_y_Flujograma.mdj)

## Declaración de uso de IA

Usamos Claude (Anthropic) en Claude Code como apoyo para redactar los borradores iniciales a partir del código y del plan del proyecto y para sintetizar esta entrega; los diagramas finales de arquitectura, análisis y diseño se modelaron manualmente en StarUML. Los datos (requerimientos, reglas, pruebas y cifras) provienen del código y del repositorio, y el equipo revisó y validó cada artefacto antes de la entrega. Debido a que los cuatro integrantes trabajaron desde la cuenta de Diego en GitHub y Claude Code, la autoría individual de cada artefacto se registra en su carátula de versiones.
