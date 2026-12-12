# Estado de los entregables de Análisis y Diseño de Sistemas: MindOS

Esta carpeta reúne la coordinación del equipo **Zero Tokens** (grupo 4BV1, ESCOM-IPN), la guía de demo y el [documento Word consolidado](../documento-word/Entregables_MindOS_AyDS.docx). Los artefactos finales viven en [`proyMindOS/`](../../proyMindOS/README.md).

| Fase | Contenido | Estado |
|---|---|---|
| [2. Requerimientos](../../proyMindOS/Requerimientos/README.md) | Visión, stakeholders, actores, SRS (RF y RNF), reglas de negocio y backlog/tablero. | Completo |
| [3. Modelo de análisis](../../proyMindOS/ModAnalisis/README.md) | Ambiente, contexto, casos de uso (Fig. 3), CRC, dominio, diccionario, especificación CU-01..CU-05, comportamiento, algoritmo, navegación y storyboard. | Completo |
| [4. Modelo de diseño](../../proyMindOS/ModDise%C3%B1o/README.md) | Estilo arquitectónico, objetos, robustez, interacción, clases/contenedores/componentes, despliegue y diseño de GUI. | Completo |
| [5. Implementación y pruebas](../../proyMindOS/Implementaci%C3%B3n/README.md) | Código, pruebas verificadas (`pytest` y `whatsapp`), repositorio de versiones y manual de usuario. | Completo |
| [7. Producto funcionando](../../proyMindOS/VideoEntrega/README.md) | Presentación con 10 capturas de IU (`Capturas IU_MindOS_ZeroTokens_4BV1.pptx`) y video guía. | Parcial (pendiente video final en Teams y 4 fotos en carátula) |

Todos los diagramas definitivos de análisis y diseño están exportados en PNG desde **StarUML** en la subcarpeta `diagramas/` de cada artefacto, y los editables `.mdj` están en [`proyMindOS/ModAnalisis/diagramas-staruml/`](../../proyMindOS/ModAnalisis/diagramas-staruml/Casos_de_uso.mdj) y [`proyMindOS/ModDiseño/diagramas-staruml/`](../../proyMindOS/ModDise%C3%B1o/diagramas-staruml/MindOs.mdj).

---

## 1. Estado actual por artefacto (al 11/12/2026)

### Requerimientos (10 %)

| Artefacto | Estado | Dónde está | Responsable |
|---|---|---|---|
| Carátula de versiones (todos) | Completo | Encabezado de cada artefacto y del Word | Equipo Zero Tokens |
| Visión del producto (Wiegers + Product Box) | Completo | [2.1 Visión del producto](../../proyMindOS/Requerimientos/2.01-vision-del-producto/README.md) | Aldo Zamora |
| Definición de stakeholders | Completo | [2.2 Stakeholders](../../proyMindOS/Requerimientos/2.02-stakeholders/README.md) | Aldo Zamora |
| Definición de actores | Completo | [2.3 Actores](../../proyMindOS/Requerimientos/2.03-actores/README.md) | Aldo Zamora |
| SRS (RF y RNF, taxonomía de Sommerville) | Completo | [2.4 SRS](../../proyMindOS/Requerimientos/2.04-srs/README.md) | Aldo Zamora |
| Reglas de negocio (formato de Ambler) | Completo | [2.5 Reglas de negocio](../../proyMindOS/Requerimientos/2.05-reglas-de-negocio/README.md) | Aldo Zamora |
| Gestión del proyecto (backlog y tablero) | Completo | [2.6 Backlog y tablero](../../proyMindOS/Requerimientos/2.07-backlog-y-tablero/README.md) | Aldo Zamora |

### Análisis (10 %)

| Artefacto | Estado | Dónde está | Responsable |
|---|---|---|---|
| Modelo de ambiente (C4 System Landscape, Fig. 1) | Completo | [3.1 Modelo de ambiente](../../proyMindOS/ModAnalisis/3.01-modelo-de-ambiente/README.md) | Israel Arguello |
| Modelo de contexto (C4 Nivel 1, Fig. 2) | Completo | [3.2 Modelo de contexto](../../proyMindOS/ModAnalisis/3.02-modelo-de-contexto/README.md) | Israel Arguello |
| Características de alto nivel (DCU general, Fig. 3) | Completo | [3.3 Casos de uso](../../proyMindOS/ModAnalisis/3.03-casos-de-uso/README.md) | Aldo Zamora |
| Modelo CRC | Completo | [3.4 Modelo CRC](../../proyMindOS/ModAnalisis/3.04-modelo-crc/README.md) | Diego Canales |
| Modelo de dominio (clases UML, Fig. 4) | Completo | [3.5 Modelo de dominio](../../proyMindOS/ModAnalisis/3.05-modelo-de-dominio/README.md) | Diego Canales |
| Diccionario de datos (Wiegers) | Completo | [3.6 Diccionario de datos](../../proyMindOS/ModAnalisis/3.06-diccionario-de-datos/README.md) | Aldo Zamora y Jennifer Rueda |
| Especificación de casos de uso (CU-01 a CU-05, pruebas, GUI, datos y RNF) | Completo | [3.7 Especificación de CU](../../proyMindOS/ModAnalisis/3.07-especificacion-de-casos-de-uso/README.md) | Aldo Zamora, Jennifer Rueda y Diego Canales |
| Modelo de comportamiento (Fig. 10, 11 y 12) | Completo | [3.8 Modelo de comportamiento](../../proyMindOS/ModAnalisis/3.08-modelo-de-comportamiento/README.md) | Diego Canales |
| Algoritmos (flujograma ISO 5807, Fig. 13) | Completo | [3.9 Algoritmos](../../proyMindOS/ModAnalisis/3.09-algoritmos/README.md) | Aldo Zamora |
| Flujo de navegación y storyboard (Fig. 14) | Completo | [3.10 Navegación](../../proyMindOS/ModAnalisis/3.10-flujo-de-navegacion/README.md) y [3.11 Storyboard](../../proyMindOS/ModAnalisis/3.11-storyboard/README.md) | Jennifer Rueda |

### Diseño (20 %)

| Artefacto | Estado | Dónde está | Responsable |
|---|---|---|---|
| Estilo arquitectónico (Fig. 15) | Completo | [4.1 Estilo arquitectónico](../../proyMindOS/ModDise%C3%B1o/4.01-estilo-arquitectonico/README.md) | Israel Arguello |
| Modelo de objetos (Fig. 16) | Completo | [4.2 Modelo de objetos](../../proyMindOS/ModDise%C3%B1o/4.02-modelo-de-objetos/README.md) | Diego Canales |
| Modelo de robustez (Fig. 17) | Completo | [4.3 Modelo de robustez](../../proyMindOS/ModDise%C3%B1o/4.03-modelo-de-robustez/README.md) | Diego Canales |
| Modelo de interacción y dinámico (Fig. 18, 19 y 20) | Completo | [4.4 Modelo de interacción](../../proyMindOS/ModDise%C3%B1o/4.04-modelo-de-interaccion/README.md) | Israel Arguello / Diego Canales |
| Clases de software, contenedores y componentes (Fig. 21, 22 y 23) | Completo | [4.5 Componentes](../../proyMindOS/ModDise%C3%B1o/4.05-componentes/README.md) | Diego Canales e Israel Arguello |
| Modelo de despliegue (Fig. 24) | Completo | [4.6 Modelo de despliegue](../../proyMindOS/ModDise%C3%B1o/4.06-modelo-de-despliegue/README.md) | Israel Arguello |
| Diseño de la GUI | Completo | [4.7 Diseño de la GUI](../../proyMindOS/ModDise%C3%B1o/4.07-diseno-de-gui/README.md) | Jennifer Rueda |

### Implementación y pruebas (10 %)

| Artefacto | Estado | Dónde está | Responsable |
|---|---|---|---|
| Código y clases de nivel código (Fig. 21) | Completo | [5.1 Código](../../proyMindOS/Implementaci%C3%B3n/5.01-codigo/README.md) | Israel Arguello y Diego Canales |
| Pruebas automáticas y de aceptación (`368` Python + `14` WhatsApp + `ruff` en verde) | Completo | [5.2 Pruebas](../../proyMindOS/Implementaci%C3%B3n/5.02-pruebas/README.md) | Israel Arguello y Diego Canales |
| Repositorio de versiones (`master`, CI y guía Teams) | Completo (falta confirmar alta de `remabarca@gmail.com` en GitHub) | [5.3 Repositorio](../../proyMindOS/Implementaci%C3%B3n/5.03-repositorio-de-versiones/README.md) | Israel Arguello |
| Manual de usuario y narrativa ejecutiva | Completo | [Manual](../../proyMindOS/Implementaci%C3%B3n/manual-de-usuario/README.md), [narrativaEqZeroTokens.docx](../../proyMindOS/narrativaEqZeroTokens.docx) | Equipo Zero Tokens |

### Video-entrega (10 %)

| Artefacto | Estado | Dónde está | Responsable |
|---|---|---|---|
| Capturas de IU (10 pantallas en diapositivas) | Completo (falta pegar 4 fotos en los recuadros de carátula) | [`Capturas IU_MindOS_ZeroTokens_4BV1.pptx`](../../proyMindOS/VideoEntrega/Capturas%20IU_MindOS_ZeroTokens_4BV1.pptx) | Jennifer Rueda |
| Video ejecutivo (5 ± 2 min, cámara abierta en Teams) | **Pendiente** (corte guía listo; falta grabar la versión definitiva en Teams) | [`VideoEntrega/video/`](../../proyMindOS/VideoEntrega/video/mindos-agente-personal.mp4) y [guion-del-video.md](guion-del-video.md) | Equipo Zero Tokens |

---

## 2. Pendientes manuales del equipo antes de subir a Teams

- [ ] Pegar las **4 fotografías** de los integrantes en los recuadros `[Insertar foto]` de la diapositiva 1 de `proyMindOS/VideoEntrega/Capturas IU_MindOS_ZeroTokens_4BV1.pptx` (y exportar a PDF si se entrega también en PDF).
- [ ] Grabar el **video definitivo en Microsoft Teams** con los cuatro integrantes y cámaras abiertas (`Video_MindOS_ZeroTokens_4BV1.mp4`) siguiendo `docs/equipo/guion-del-video.md`.
- [ ] Confirmar que `remabarca@gmail.com` tiene acceso de lectura/colaboración al repositorio `https://github.com/DDamianZR/MindOS` (rama `master`).
- [ ] Hacer `git push` de la rama revisada hacia `master` y subir los entregables finales (`Entregables_MindOS_AyDS.docx`, `narrativaEqZeroTokens.docx`, `README_Teams.docx`, `Capturas IU_MindOS_ZeroTokens_4BV1.pptx` y el video grabado) al canal privado de Teams.
