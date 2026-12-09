# MindOS

Narrativa del proyecto. Equipo [[PENDIENTE: número de equipo]].

| Campo | Valor |
|---|---|
| Escuela | Instituto Politécnico Nacional, Escuela Superior de Cómputo |
| Materia | Análisis y Diseño de Sistemas |
| Grupo | 4BV1 |
| Lugar y fecha | Ciudad de México, diciembre de 2026 |

| Integrante | Rol |
|---|---|
| Israel Arguello Ruelas | Servidores e infraestructura |
| Diego Damian Canales Zendreros | Programación |
| Jennifer Rueda Manzano | UX/UI |
| Aldo Hermilo Zamora Gonzalez | Requerimientos |

## Carátula de versiones

| Versión | Fecha | Autor | Descripción del cambio |
|---|---|---|---|
| 0.1 | [[PENDIENTE: fecha]] | [[PENDIENTE: autor]] | Primera versión a partir del repositorio. |
| 1.0 | [[PENDIENTE]] | [[PENDIENTE]] | [[PENDIENTE: qué se revisó o cambió]] |

## Qué es MindOS

MindOS es el proyecto del semestre. Parte de un problema común: las notas quedan repartidas en notas de voz, WhatsApp, capturas del SAES y PDFs. Cuando hacen falta, ya no se sabe dónde quedaron, de dónde salió el dato ni por qué se había decidido algo.

MindOS guarda esas capturas en un solo lugar. Cada una queda como un objeto con tipo (nota, decisión, hipótesis, tarea…), con su origen y con versiones. Si una idea cambia, la versión anterior se conserva. Sobre esa memoria hay un agente personal que usa Claude: responde citando las notas de las que sale la respuesta, busca en la web, propone rutinas que corren solas a una hora y avisa cuando dos cosas guardadas se contradicen.

Para la demostración se cargó la memoria de un estudiante ficticio de la ESCOM, a fin de semestre: Trabajo Terminal, parciales, beca y servicio social. Las capturas del documento salen del sistema corriendo en la computadora del equipo, con esa memoria cargada. Las personas, los profesores y las cifras de la demo son inventados.

## Organización de la entrega

| Carpeta | Qué contiene | Artefactos |
|---|---|---|
| [Requerimientos](Requerimientos/) ([README](Requerimientos/README.md)) | Definición del producto, participantes, reglas y planificación del trabajo. | [2.1 Visión del producto](Requerimientos/2.01-vision-del-producto/), [2.2 Stakeholders](Requerimientos/2.02-stakeholders/), [2.3 Actores](Requerimientos/2.03-actores/), [2.4 SRS](Requerimientos/2.04-srs/), [2.5 Reglas de negocio](Requerimientos/2.05-reglas-de-negocio/), [2.6 Mapa de características](Requerimientos/2.06-mapa-de-caracteristicas/), [2.7 Backlog y tablero](Requerimientos/2.07-backlog-y-tablero/) |
| [ModAnalisis](ModAnalisis/) ([README](ModAnalisis/README.md)) | Entorno, dominio y comportamiento, vistos desde los usuarios y los requerimientos. | [3.1 Modelo de ambiente](ModAnalisis/3.01-modelo-de-ambiente/), [3.2 Modelo de contexto](ModAnalisis/3.02-modelo-de-contexto/), [3.3 Casos de uso](ModAnalisis/3.03-casos-de-uso/), [3.4 Modelo CRC](ModAnalisis/3.04-modelo-crc/), [3.5 Modelo de dominio](ModAnalisis/3.05-modelo-de-dominio/), [3.6 Diccionario de datos](ModAnalisis/3.06-diccionario-de-datos/), [3.7 Especificación de casos de uso](ModAnalisis/3.07-especificacion-de-casos-de-uso/), [3.8 Modelo de comportamiento](ModAnalisis/3.08-modelo-de-comportamiento/), [3.9 Algoritmos](ModAnalisis/3.09-algoritmos/), [3.10 Flujo de navegación](ModAnalisis/3.10-flujo-de-navegacion/), [3.11 Storyboard](ModAnalisis/3.11-storyboard/) |
| [ModDiseño](ModDise%C3%B1o/) ([README](ModDise%C3%B1o/README.md)) | Decisiones de arquitectura y modelos que llevan el análisis a software desplegable. | [4.1 Estilo arquitectónico](ModDise%C3%B1o/4.01-estilo-arquitectonico/), [4.2 Modelo de objetos](ModDise%C3%B1o/4.02-modelo-de-objetos/), [4.3 Modelo de robustez](ModDise%C3%B1o/4.03-modelo-de-robustez/), [4.4 Modelo de interacción](ModDise%C3%B1o/4.04-modelo-de-interaccion/), [4.5 Componentes](ModDise%C3%B1o/4.05-componentes/), [4.6 Despliegue](ModDise%C3%B1o/4.06-modelo-de-despliegue/), [4.7 Diseño de la GUI](ModDise%C3%B1o/4.07-diseno-de-gui/) |
| [Implementación](Implementaci%C3%B3n/) ([README](Implementaci%C3%B3n/README.md)) | Clases del código, pruebas, repositorio de versiones y manual de usuario. | [5.1 Código](Implementaci%C3%B3n/5.01-codigo/), [5.2 Pruebas](Implementaci%C3%B3n/5.02-pruebas/), [5.3 Repositorio de versiones](Implementaci%C3%B3n/5.03-repositorio-de-versiones/), [6 Manual de usuario](Implementaci%C3%B3n/manual-de-usuario/) |
| [VideoEntrega](VideoEntrega/) ([README](VideoEntrega/README.md)) | Plan de capturas y diapositivas, y el video de presentación con sus fuentes. | [7.1 Plan de capturas y diapositivas](VideoEntrega/7.01-capturas-y-diapositivas/), [video](VideoEntrega/video/) |

La especificación de los casos de uso está en [ModAnalisis/3.07-especificacion-de-casos-de-uso](ModAnalisis/3.07-especificacion-de-casos-de-uso/) y el manual en [Implementación/manual-de-usuario](Implementaci%C3%B3n/manual-de-usuario/). Cada artefacto tiene su README con carátula de versiones; si tiene diagramas, la subcarpeta `diagramas/` guarda el archivo de draw.io y su captura.

## Estado del sistema

Los 30 requerimientos funcionales y los 22 no funcionales del SRS tienen avance. El generador del documento redondea el promedio a 96 % y 93 %. En la demo funcionan el inicio de sesión, la captura con versión y origen, la búsqueda, las preguntas cognitivas, la línea de tiempo, las aprobaciones, el asistente con la API de Claude, las rutinas, Telegram, el servidor MCP y la consola. WhatsApp tiene el traductor y la API probados (14 pruebas) y falta el teléfono real. El texto de imágenes, PDF y audio corre simulado en la laptop. El avance pendiente está en las pruebas con Ollama, con Docker y con un teléfono, y en decisiones que el documento deja abiertas. El detalle, requerimiento por requerimiento, está en la sección 2.8 del [PDF](../docs/documento-word/Entregables_MindOS_AyDS.pdf) y del [Word](../docs/documento-word/Entregables_MindOS_AyDS.docx).

El README de [pruebas](Implementaci%C3%B3n/5.02-pruebas/README.md) cuenta, leyendo los archivos y sin ejecutarlos, 318 funciones `test_*`, 362 ítems al sumar los parametrizados y 337 sin la marca `integration`, más 14 pruebas de Node en WhatsApp. La corrida del 03/12/2026, registrada en el documento, dio 342 pruebas de Python que pasaron, 2 omitidas y 21 deseleccionadas, y 14 de WhatsApp que pasaron. El job `lint-test` de [GitHub Actions](../.github/workflows/ci.yml) corre `pytest -m "not integration"`. El documento marca ese CI en verde en `master` (RNF-18).

## Cómo revisarlo

- Video: [mindos-agente-personal.mp4](VideoEntrega/video/mindos-agente-personal.mp4).
- Documento consolidado: [PDF](../docs/documento-word/Entregables_MindOS_AyDS.pdf), [Word](../docs/documento-word/Entregables_MindOS_AyDS.docx) y [Word completo](../docs/documento-word/Entregables_MindOS_AyDS_completo.docx).
- Repositorio: https://github.com/DDamianZR/MindOS

La demo local se levanta desde la raíz del repositorio, como lo documentan [scripts/dev_stack.py](../scripts/dev_stack.py) y [dashboard/README.md](../dashboard/README.md). El primer comando arranca memory, agents, comms y gateway, y también telegram si hay token. El segundo abre la consola. El tercero carga la memoria de la demo y necesita el stack ya en marcha.

```bash
python scripts/dev_stack.py
npm --prefix dashboard run dev
python scripts/demo_escom.py
```

La consola queda en http://localhost:3000. Sin credenciales propias, el acceso de desarrollo es `admin` / `mindos-dev`. Si `ANTHROPIC_API_KEY` no está en el entorno ni en el `.env` de la raíz, el asistente responde en modo demostración. El recorrido completo (credenciales, base local y guía en pantalla) está en [docs/demo/guia-demo.md](../docs/demo/guia-demo.md).

## Uso de IA

Usamos Claude (Anthropic) en dos sentidos.

Como parte del producto, el asistente de MindOS usa la API de Claude para responder, investigar en la web y ejecutar rutinas. Es una decisión de diseño documentada en la arquitectura.

Como herramienta de trabajo, usamos Claude Code para apoyarnos en la programación; para generar los primeros borradores de los artefactos a partir del código (los de las carpetas numeradas de `proyMindOS/`, que así lo dicen en su encabezado); para pasar el código de los diagramas a draw.io y capturarlos; para sacar las capturas de la consola; y para armar el documento consolidado, incluido el manual de usuario.

Cada integrante revisa su parte contra el sistema funcionando y la reescribe con sus palabras. La carátula de versiones dice cuándo lo hizo cada quien. Lo que cada uno escribe sobre por qué decidió algo y qué cambiaría es texto suyo. [[PENDIENTE: qué cambió cada quien al revisar su parte.]]

## Referencias

- Wiegers, K. y Beatty, J. (2013). Software Requirements, 3.ª ed. Microsoft Press.
- Sommerville, I. (2016). Software Engineering, 10.ª ed. Pearson. Cap. 4, Requirements engineering.
- Ambler, S. Detailed Business Rule Format. Agile Modeling. https://agilemodeling.com
- Brown, S. The C4 model for visualising software architecture. https://c4model.com
- Bruegge, B. y Dutoit, A. (2010). Object-Oriented Software Engineering Using UML, Patterns, and Java, 3.ª ed. Pearson. Cap. 6.
- Rosenberg, D. y Stephens, M. (2007). Use Case Driven Object Modeling with UML: Theory and Practice. Apress.
- Weitzenfeld, A. (2005). Ingeniería de software orientada a objetos con UML, Java e Internet. Thomson. Cap. 4.
- Seidl, M., Scholz, M., Huemer, C. y Kappel, G. (2015). UML @ Classroom. Springer.
- IEEE (1998). IEEE Std 830-1998, Recommended Practice for Software Requirements Specifications.
- ISO 5807:1985. Information processing — Documentation symbols and conventions for data, program and system flowcharts.
- JGraph. draw.io (diagrams.net). https://www.drawio.com
- Anthropic. Claude (modelo de lenguaje) y Claude Code. https://www.anthropic.com
