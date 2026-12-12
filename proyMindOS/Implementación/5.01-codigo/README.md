# 5.1 Código y clases de software

| Campo | Valor |
|---|---|
| Proyecto | MindOS |
| Equipo | Zero Tokens (Grupo 4BV1, ESCOM-IPN) |
| Disciplina | Implementación |
| Responsable | Israel Arguello Ruelas y Diego Damian Canales Zendreros |
| Revisó | Equipo Zero Tokens |

## Carátula de versiones

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador asistido con IA a partir del código y del plan. | Israel Arguello |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Israel Arguello |
| 10/12/2026 | 1.1 | Versión resumida y diagramas con una plantilla común; redacción asistida con IA. | Diego Canales |

## Contenido

Repositorio público en GitHub: https://github.com/DDamianZR/MindOS (rama master). Al ser público, la profesora puede verlo sin pedir acceso.

Historial: 167 commits entre el 21/07/2026 y el 09/12/2026, y 15 pull requests.

Integración continua: GitHub Actions corre Ruff, las pruebas de Python, las de WhatsApp y el build de las imágenes Docker en cada cambio.

Entregables: carpeta proyMindOS/, una subcarpeta por artefacto. Cada diagrama tiene su archivo fuente editable junto a su imagen.

**Tabla 32. Carpetas del código**

| Carpeta | Contenido |
|---|---|
| gateway/ | Autenticación, límite de peticiones y reenvío |
| memory/ | Ingesta, búsqueda, contexto, contradicciones y razonamiento |
| agents/ | Asistente, rutinas, aprobaciones y agente |
| comms/, whatsapp/, telegram/, mcp_server/ | Canales y servidor MCP |
| dashboard/ | Consola web (Next.js) |
| schemas/, common/ | Contratos y utilidades compartidas |
| infra/ | Docker Compose del despliegue objetivo |

### Diagrama de clases de software de referencia (C4, nivel 4)

![Figura 21. Clases de software de la captura (C4, nivel 4).](../../ModDise%C3%B1o/4.05-componentes/diagramas/Fig.%2021%20-%20Clases%20de%20software%20de%20la%20captura.png)

- Archivo editable StarUML: [MindOs.mdj](../../ModDise%C3%B1o/diagramas-staruml/MindOs.mdj)

## Declaración de uso de IA

Usamos Claude (Anthropic) en Claude Code como apoyo para redactar los borradores iniciales a partir del código y del plan del proyecto y para sintetizar esta entrega; los diagramas finales de arquitectura, análisis y diseño se modelaron manualmente en StarUML. Los datos (requerimientos, reglas, pruebas y cifras) provienen del código y del repositorio, y el equipo revisó y validó cada artefacto antes de la entrega. Debido a que los cuatro integrantes trabajaron desde la cuenta de Diego en GitHub y Claude Code, la autoría individual de cada artefacto se registra en su carátula de versiones.
