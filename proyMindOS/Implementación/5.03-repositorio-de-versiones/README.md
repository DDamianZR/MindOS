# Repositorio de versiones

| Campo | Valor |
|---|---|
| Proyecto | MindOS |
| Disciplina | Implementación y pruebas |
| Responsable | Israel |

## Carátula de versiones

> **Eq Zero Tokens · MindOS**  
> **Documento:** 5.1 Código y repositorio de versiones  
> **Historial de revisiones**
>
> 🟩 **I4 · Israel Arguello** (aportación 4 de 4): Código, repositorio de versiones y pruebas

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Israel Arguello (con IA) |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Israel Arguello (con IA) |

## Contenido

Repositorio público en GitHub: **https://github.com/DDamianZR/MindOS** (rama `master`). Al ser público, la profesora puede verlo sin pedir acceso.

- Historial: 167 commits entre el 21/07/2026 y el 09/12/2026, y 15 pull requests.
- Integración continua: GitHub Actions corre Ruff, las pruebas de Python, las de WhatsApp y el build de las imágenes Docker en cada cambio.
- Entregables: carpeta `proyMindOS/`, una subcarpeta por artefacto. Cada diagrama tiene su archivo fuente editable junto a su imagen.

<!-- word-table: caption=Carpetas del código; widths=4.4,12.0 -->
| Carpeta | Contenido |
|---|---|
| `gateway/` | Autenticación, límite de peticiones y reenvío |
| `memory/` | Ingesta, búsqueda, contexto, contradicciones y razonamiento |
| `agents/` | Asistente, rutinas, aprobaciones y agente |
| `comms/`, `whatsapp/`, `telegram/`, `mcp_server/` | Canales y servidor MCP |
| `dashboard/` | Consola web (Next.js) |
| `schemas/`, `common/` | Contratos y utilidades compartidas |
| `infra/` | Docker Compose del despliegue objetivo |

