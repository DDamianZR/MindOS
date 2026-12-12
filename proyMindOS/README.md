# MindOS — Entrega Final (Análisis y Diseño de Sistemas)

Narrativa ejecutiva y mapa de artefactos del proyecto **MindOS**, desarrollado por el equipo **Zero Tokens**.

| Campo | Valor |
|---|---|
| Escuela | Instituto Politécnico Nacional — Escuela Superior de Cómputo (ESCOM) |
| Materia | Análisis y Diseño de Sistemas |
| Grupo | 4BV1 |
| Profesora | Reyna Elia Melara Abarca |
| Equipo | Zero Tokens |
| Fecha de entrega | Diciembre de 2026 |

## Integrantes

| Integrante | Rol principal |
|---|---|
| Arguello Ruelas Israel | Servidores, arquitectura e infraestructura |
| Canales Zendreros Diego Damian | Programación, modelos de diseño y pruebas |
| Rueda Manzano Jennifer | Diseño UX/UI, navegación y capturas |
| Zamora Gonzalez Aldo Hermilo | Requerimientos, reglas de negocio y casos de uso |

## Carátula de versiones

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador del documento. | Equipo Zero Tokens |
| 10/12/2026 | 1.0 | Formato de la guía de la profesora. | Equipo Zero Tokens |
| 10/12/2026 | 1.1 | Versión resumida, diagramas rehechos con una plantilla común y formato sencillo. | Diego Canales |
| 11/12/2026 | 1.2 | Diagramas remodelados en StarUML (UML 2.x, ISO 5807 y C4) y actualización de evidencias y resultados de pruebas (11/12/2026). | Israel Arguello Ruelas |

## Carátulas de cambios por integrante (4 aportaciones)

Para repartir la revisión y reflejar la autoría real de cada integrante (ya que los commits se realizaron desde una sola cuenta), el trabajo de la entrega se agrupa en **4 aportaciones por persona**, en correspondencia con las carátulas de versión de cada artefacto y del documento consolidado:

| Integrante | Aportación | Artefactos |
|---|---|---|
| Aldo Zamora | **A1** Visión, stakeholders y actores | [2.1 Visión del producto](Requerimientos/2.01-vision-del-producto/README.md), [2.2 Stakeholders](Requerimientos/2.02-stakeholders/README.md), [2.3 Actores](Requerimientos/2.03-actores/README.md) |
| Aldo Zamora | **A2** SRS y reglas de negocio | [2.4 SRS](Requerimientos/2.04-srs/README.md), [2.5 Reglas de negocio](Requerimientos/2.05-reglas-de-negocio/README.md) |
| Aldo Zamora | **A3** Backlog, características de alto nivel y algoritmos | [2.6 Backlog y tablero](Requerimientos/2.07-backlog-y-tablero/README.md), [3.3 Casos de uso general](ModAnalisis/3.03-casos-de-uso/README.md), [3.9 Algoritmos](ModAnalisis/3.09-algoritmos/README.md) |
| Aldo Zamora | **A4** Dominio, diccionario de datos y especificación de casos de uso | [3.5 Modelo de dominio](ModAnalisis/3.05-modelo-de-dominio/README.md), [3.6 Diccionario de datos](ModAnalisis/3.06-diccionario-de-datos/README.md), [3.7 Especificación CU](ModAnalisis/3.07-especificacion-de-casos-de-uso/README.md) |
| Israel Arguello | **I1** Modelo de ambiente y modelo de contexto | [3.1 Modelo de ambiente](ModAnalisis/3.01-modelo-de-ambiente/README.md), [3.2 Modelo de contexto](ModAnalisis/3.02-modelo-de-contexto/README.md) |
| Israel Arguello | **I2** Estilo arquitectónico y modelo de despliegue | [4.1 Estilo arquitectónico](ModDise%C3%B1o/4.01-estilo-arquitectonico/README.md), [4.6 Modelo de despliegue](ModDise%C3%B1o/4.06-modelo-de-despliegue/README.md) |
| Israel Arguello | **I3** Modelo de interacción, contenedores y componentes | [4.4 Modelo de interacción](ModDise%C3%B1o/4.04-modelo-de-interaccion/README.md), [4.5 Contenedores y componentes](ModDise%C3%B1o/4.05-componentes/README.md) |
| Israel Arguello | **I4** Código, repositorio de versiones y pruebas | [5.1 Código](Implementaci%C3%B3n/5.01-codigo/README.md), [5.2 Pruebas](Implementaci%C3%B3n/5.02-pruebas/README.md), [5.3 Repositorio](Implementaci%C3%B3n/5.03-repositorio-de-versiones/README.md) |
| Diego Canales | **D1** Modelo CRC | [3.4 Modelo CRC](ModAnalisis/3.04-modelo-crc/README.md) |
| Diego Canales | **D2** Modelo de comportamiento | [3.8 Modelo de comportamiento](ModAnalisis/3.08-modelo-de-comportamiento/README.md) |
| Diego Canales | **D3** Modelo de objetos y modelo de robustez | [4.2 Modelo de objetos](ModDise%C3%B1o/4.02-modelo-de-objetos/README.md), [4.3 Modelo de robustez](ModDise%C3%B1o/4.03-modelo-de-robustez/README.md) |
| Diego Canales | **D4** Clases de software e integración v1.1 | [4.5 Clases de software](ModDise%C3%B1o/4.05-componentes/README.md), [5.1 Código](Implementaci%C3%B3n/5.01-codigo/README.md) |
| Jennifer Rueda | **J1** Diccionario de datos (con Aldo) | [3.6 Diccionario de datos](ModAnalisis/3.06-diccionario-de-datos/README.md) |
| Jennifer Rueda | **J2** Especificación de casos de uso — GUI (con Aldo) | [3.7 Especificación CU](ModAnalisis/3.07-especificacion-de-casos-de-uso/README.md), [4.7 Diseño de la GUI](ModDise%C3%B1o/4.07-diseno-de-gui/README.md) |
| Jennifer Rueda | **J3** Flujo de navegación y storyboard | [3.10 Flujo de navegación](ModAnalisis/3.10-flujo-de-navegacion/README.md), [3.11 Storyboard](ModAnalisis/3.11-storyboard/README.md) |
| Jennifer Rueda | **J4** Video-demo y capturas de la interfaz | [7.1 Capturas y diapositivas](VideoEntrega/7.01-capturas-y-diapositivas/README.md), [Presentación PPTX](VideoEntrega/Capturas%20IU_MindOS_ZeroTokens_4BV1.pptx) |

## Qué es MindOS

MindOS es una memoria personal: guarda lo que el dueño captura por la consola web, WhatsApp, Telegram o un asistente externo (MCP), conserva cada versión, busca por significado y tiene un asistente que contesta citando de dónde sacó cada dato. Esta carpeta reúne los artefactos que pide la guía «Artefactos y entregables del proyecto» en su mismo orden: requerimientos, modelo de análisis, modelo de diseño, implementación y video-entrega.

Todos los diagramas definitivos fueron modelados en **StarUML**: los de estructura siguen los niveles del modelo C4 (contexto, contenedores, componentes y código), el algoritmo usa diagrama de flujo ISO 5807 y los de comportamiento e interacción siguen UML 2.x.

## Organización de la entrega (`proyMindOS/`)

| Carpeta / Archivo | Qué contiene | Artefactos incluidos |
|---|---|---|
| [Requerimientos](Requerimientos/README.md) | Definición del producto, participantes, SRS, reglas y tablero. | [2.1 Visión](Requerimientos/2.01-vision-del-producto/README.md), [2.2 Stakeholders](Requerimientos/2.02-stakeholders/README.md), [2.3 Actores](Requerimientos/2.03-actores/README.md), [2.4 SRS](Requerimientos/2.04-srs/README.md), [2.5 Reglas](Requerimientos/2.05-reglas-de-negocio/README.md), [2.6 Backlog y tablero](Requerimientos/2.07-backlog-y-tablero/README.md) |
| [ModAnalisis](ModAnalisis/README.md) | Entorno, dominio, especificación de CU y comportamiento en StarUML. | [3.1 Ambiente](ModAnalisis/3.01-modelo-de-ambiente/README.md), [3.2 Contexto](ModAnalisis/3.02-modelo-de-contexto/README.md), [3.3 Casos de uso](ModAnalisis/3.03-casos-de-uso/README.md), [3.4 CRC](ModAnalisis/3.04-modelo-crc/README.md), [3.5 Dominio](ModAnalisis/3.05-modelo-de-dominio/README.md), [3.6 Diccionario](ModAnalisis/3.06-diccionario-de-datos/README.md), [3.7 Especificación CU](ModAnalisis/3.07-especificacion-de-casos-de-uso/README.md), [3.8 Comportamiento](ModAnalisis/3.08-modelo-de-comportamiento/README.md), [3.9 Algoritmos](ModAnalisis/3.09-algoritmos/README.md), [3.10 Navegación](ModAnalisis/3.10-flujo-de-navegacion/README.md), [3.11 Storyboard](ModAnalisis/3.11-storyboard/README.md) |
| [ModDiseño](ModDise%C3%B1o/README.md) | Arquitectura, objetos, robustez, interacción, componentes y despliegue en StarUML. | [4.1 Estilo](ModDise%C3%B1o/4.01-estilo-arquitectonico/README.md), [4.2 Objetos](ModDise%C3%B1o/4.02-modelo-de-objetos/README.md), [4.3 Robustez](ModDise%C3%B1o/4.03-modelo-de-robustez/README.md), [4.4 Interacción](ModDise%C3%B1o/4.04-modelo-de-interaccion/README.md), [4.5 Componentes](ModDise%C3%B1o/4.05-componentes/README.md), [4.6 Despliegue](ModDise%C3%B1o/4.06-modelo-de-despliegue/README.md), [4.7 Diseño GUI](ModDise%C3%B1o/4.07-diseno-de-gui/README.md) |
| [Implementación](Implementaci%C3%B3n/README.md) | Código, pruebas reales, repositorio y manual de usuario. | [5.1 Código](Implementaci%C3%B3n/5.01-codigo/README.md), [5.2 Pruebas](Implementaci%C3%B3n/5.02-pruebas/README.md), [5.3 Repositorio](Implementaci%C3%B3n/5.03-repositorio-de-versiones/README.md), [6 Manual de usuario](Implementaci%C3%B3n/manual-de-usuario/README.md) |
| [VideoEntrega](VideoEntrega/README.md) | Diapositivas con 10 capturas de IU y video demostrativo. | [7.1 Capturas](VideoEntrega/7.01-capturas-y-diapositivas/README.md), [Presentación PPTX](VideoEntrega/Capturas%20IU_MindOS_ZeroTokens_4BV1.pptx), [Video guía](VideoEntrega/video/mindos-agente-personal.mp4) |
| Documentos raíz en `proyMindOS/` | Archivos ejecutivos listos para entrega. | [narrativaEqZeroTokens.docx](narrativaEqZeroTokens.docx), [README_Teams.docx](README_Teams.docx) |

## Estado de pruebas verificadas (11/12/2026)

| Conjunto | Comando | Resultado |
|---|---|---|
| Servicios en Python | pytest -m "not integration" | 368 pasan, 2 omitidas, 23 deseleccionadas, 0 fallan |
| Puente de WhatsApp | npm test | 14 pasan, 0 fallan |

Además, el linter del monorepo (`ruff check .`) finalizó con **0 errores**. Las 23 pruebas marcadas como `integration` requieren PostgreSQL, Redis y Ollama en ejecución.

## Cómo ejecutarlo localmente

- **Documento consolidado:** [Entregables_MindOS_AyDS.docx](../docs/documento-word/Entregables_MindOS_AyDS.docx)
- **Repositorio:** https://github.com/DDamianZR/MindOS (rama `master`, cuenta `remabarca@gmail.com` como colaboradora)

```powershell
# 1. Servicios backend (en memoria o Postgres local)
python scripts/dev_stack.py

# 2. Consola web (http://localhost:3000)
npm --prefix dashboard run dev

# 3. Datos de demostración ESCOM
python scripts/demo_escom.py
```

Credenciales locales de desarrollo: usuario `admin` y contraseña `mindos-dev` (documentadas en [docs/demo/guia-demo.md](../docs/demo/guia-demo.md)).

## Declaración de uso de IA

Usamos Claude (Anthropic) en Claude Code como apoyo para redactar los borradores iniciales a partir del código y del plan del proyecto y para sintetizar esta entrega; los diagramas finales de arquitectura, análisis y diseño se modelaron manualmente en StarUML. Los datos (requerimientos, reglas, pruebas y cifras) provienen del código y del repositorio, y el equipo revisó y validó cada artefacto antes de la entrega. Debido a que los cuatro integrantes trabajaron desde la cuenta de Diego en GitHub y Claude Code, la autoría individual de cada artefacto se registra en su carátula de versiones.

## Referencias

- Ambler, S. W. (2004). The Object Primer: Agile Model-Driven Development with UML 2.0 (3.ª ed.). Cambridge University Press.
- Brown, S. (2018). The C4 model for visualising software architecture. https://c4model.com
- Bruegge, B. y Dutoit, A. H. (2010). Object-Oriented Software Engineering Using UML, Patterns, and Java (3.ª ed.). Prentice Hall.
- Cockburn, A. (2001). Writing Effective Use Cases. Addison-Wesley.
- IEEE (1998). IEEE Std 830-1998: Recommended Practice for Software Requirements Specifications.
- Jacobson, I., Spence, I. y Bittner, K. (2011). Use-Case 2.0. Ivar Jacobson International.
- Letelier, P. (2005). Pruebas de aceptación en metodologías ágiles. Universidad Politécnica de Valencia.
- Rosenberg, D. y Stephens, M. (2007). Use Case Driven Object Modeling with UML. Apress.
- Sommerville, I. (2011). Ingeniería de software (9.ª ed.). Pearson.
- Weitzenfeld, A. (2005). Ingeniería de software orientada a objetos con UML, Java e Internet. Thomson.
- Wiegers, K. y Beatty, J. (2013). Software Requirements (3.ª ed.). Microsoft Press.
