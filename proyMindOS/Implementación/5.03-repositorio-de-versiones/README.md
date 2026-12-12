# 5.3 Repositorio de versiones

| Campo | Valor |
|---|---|
| Proyecto | MindOS |
| Equipo | Zero Tokens (Grupo 4BV1, ESCOM-IPN) |
| Disciplina | Implementación y pruebas |
| Responsable | Israel Arguello Ruelas |
| Revisó | Diego Damian Canales Zendreros |

## Carátula de versiones

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador asistido con IA a partir del código y del plan. | Israel Arguello |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Israel Arguello |
| 10/12/2026 | 1.1 | Versión resumida y diagramas con una plantilla común; redacción asistida con IA. | Diego Canales |

## Contenido

- **Repositorio:** https://github.com/DDamianZR/MindOS
- **Rama principal de entrega:** `master`
- **Acceso para evaluación:** cuenta `remabarca@gmail.com` como colaboradora para revisión.
- **Integración continua (CI):** `.github/workflows/ci.yml` ejecuta `ruff check .`, `pytest -m "not integration"`, `npm test` (en `whatsapp/`), verificación de tipos/lint/build en `dashboard/` y construcción de imágenes Docker.

### Nota de autoría en el historial de Git

Por falta de coordinación inicial, los cuatro integrantes trabajaron desde la cuenta de GitHub de Diego (`DDamianZR`) y en Claude Code; por ello el historial de commits muestra un único usuario. La autoría real de cada artefacto está asentada en su carátula de versiones y en el documento consolidado.

## Declaración de uso de IA

Usamos Claude (Anthropic) en Claude Code como apoyo para redactar los borradores iniciales a partir del código y del plan del proyecto y para sintetizar esta entrega; los diagramas finales de arquitectura, análisis y diseño se modelaron manualmente en StarUML. Los datos (requerimientos, reglas, pruebas y cifras) provienen del código y del repositorio, y el equipo revisó y validó cada artefacto antes de la entrega. Debido a que los cuatro integrantes trabajaron desde la cuenta de Diego en GitHub y Claude Code, la autoría individual de cada artefacto se registra en su carátula de versiones.
