# Entregables de Análisis y Diseño de Sistemas: MindOS

Material de apoyo para entregar el proyecto según el PDF *Artefactos & Entregables, Proyecto de
Desarrollo* del curso. Aquí está qué pide el curso, qué ya existe en el repositorio, qué falta, quién
lo hace y cómo se entrega.

> **Sobre el uso de IA.** El curso permite usar IA si se referencia; el uso sin referenciar resta 5 %.
> Los archivos de `borradores/` se generaron con IA a partir del repositorio y así lo dicen en su
> encabezado. **No se entregan tal cual:** cada responsable los revisa contra el sistema, los
> reescribe con sus palabras, completa los `[[PENDIENTE]]`, llena la sección «Uso de IA» y los sube
> desde su propia cuenta de GitHub.

Contenido de esta carpeta:

| Archivo | Para qué |
|---|---|
| [`README.md`](README.md) | Gap analysis, reparto, flujo de trabajo y checklist final (este archivo). |
| [`guia-de-commits.md`](guia-de-commits.md) | Cómo escribir commits y trabajar con ramas y PR. |
| [`preguntas-de-defensa.md`](preguntas-de-defensa.md) | Preguntas por artefacto y por persona para preparar el video. |
| [`guion-del-video.md`](guion-del-video.md) | Plantilla de guion del video ejecutivo (5 ± 2 min). |
| [`como-mostrar-el-avance.md`](como-mostrar-el-avance.md) (y [en Word](como-mostrar-el-avance.docx)) | Cómo enseñar el avance: enlaces, levantar el sistema en tu laptop y el recorrido. |
| [`video/`](video/) | Video de presentación de 40 s (MP4) y su código fuente para cambiar las voces. |
| [`documento-word/`](documento-word/) | Documento de artefactos, entregables y manual de usuario en Word (`Entregables_MindOS_AyDS.docx`). Los diagramas van como capturas de draw.io; sus archivos editables están en `drawio/`. El script `generar_documento.py` lo arma a partir de los borradores. |
| [`plantillas/artefacto.md`](plantillas/artefacto.md) | Formato común: carátula de versiones y sección «Uso de IA». |
| `borradores/<persona>/` | Borradores de los artefactos que faltan, uno por archivo. |

---

## 1. Gap analysis contra el PDF

**Estado:** ✅ existe y basta con revisarlo y presentarlo · 🟡 existe a medias · ❌ falta.
**Prioridad** según el peso en la calificación y lo que el PDF marca como «MUY IMPORTANTE».
**Esfuerzo** en horas de trabajo de una persona para dejarlo listo para entregar (borrador incluido).

### Requerimientos (10 %)

| Artefacto | Estado | Dónde está o estará | Responsable | Prioridad | Esfuerzo |
|---|---|---|---|---|---|
| Carátula de versiones (todos) | ❌ | Tabla al inicio de cada artefacto ([plantilla](plantillas/artefacto.md)) | Cada responsable | Alta | 0,5 h c/u |
| Visión del producto | ❌ | `borradores/aldo-requerimientos/vision-del-producto.md` | Aldo | Alta | 3 h |
| SRS (RF y RNF, taxonomía extendida) | ❌ | `borradores/aldo-requerimientos/srs.md` | Aldo | Alta | 6 h |
| Definición de stakeholders | ❌ | `borradores/aldo-requerimientos/stakeholders.md` | Aldo | Media | 1,5 h |
| Definición de actores | ❌ | `borradores/aldo-requerimientos/actores.md` | Aldo | Media | 1,5 h |
| Reglas de negocio (formato de Ambler) | ❌ | `borradores/aldo-requerimientos/reglas-de-negocio.md` | Aldo | Media | 3 h |
| Gestión del proyecto (tablero y backlog) | 🟡 | El plan en `plan/` tiene las tareas; falta como backlog de HU: `borradores/aldo-requerimientos/backlog-y-tablero.md` | Aldo | Media | 3 h |

### Análisis (10 %)

| Artefacto | Estado | Dónde está o estará | Responsable | Prioridad | Esfuerzo |
|---|---|---|---|---|---|
| Modelo de ambiente (C4 System Landscape) | 🟡 | Hay contexto C4 (`/diagrams?d=contexto-c4`); falta el landscape: `borradores/israel-infraestructura/modelo-de-ambiente.md` | Israel | Media | 2 h |
| Modelo de contexto | ✅ | C4 contexto `/diagrams?d=contexto-c4` y casos de uso `/diagrams?d=casos-de-uso` | Israel | Baja | 0,5 h |
| Características de alto nivel | 🟡 | Casos de uso `/diagrams?d=casos-de-uso`; falta el mapa: `borradores/aldo-requerimientos/mapa-de-caracteristicas.md` | Aldo | Media | 1,5 h |
| Modelo CRC | ❌ | `borradores/diego-software/modelo-crc.md` | Diego | Media | 3 h |
| Modelo de dominio (clases UML) | ✅ | `/diagrams?d=clases` | Diego | Baja | 1 h |
| Diccionario de datos (Wiegers) | 🟡 | Diagrama `/diagrams?d=diccionario`; falta en formato de tabla: `borradores/aldo-requerimientos/diccionario-de-datos.md` | Aldo | Media | 2 h |
| **Especificación de requerimientos** (CU + HU + pruebas de aceptación + GUI + datos) · **MUY IMPORTANTE** | ❌ | `borradores/aldo-requerimientos/especificacion-cu-0*.md` (5 casos de uso) | Aldo, con Jenifer en la GUI y Diego en las pruebas | **Muy alta** | 10 h |
| RNF: definición y forma de medición | ❌ | Dentro de `srs.md` | Aldo | Alta | incluido en SRS |
| Modelo de comportamiento (actividades y estados) | ✅ | Estados `/diagrams?d=estados` | Diego | Baja | 1 h |
| Algoritmos | ✅ | Flujo `/diagrams?d=algoritmo` | Diego | Baja | 0,5 h |
| Flujo de navegación (máquina de estados y storyboard) | 🟡 | `/diagrams?d=storyboard` y `/diagrams?d=navegacion`; faltan como documento: `borradores/jenifer-ux/flujo-de-navegacion.md` y `storyboard.md` | Jenifer | Alta | 4 h |

### Diseño (20 %)

| Artefacto | Estado | Dónde está o estará | Responsable | Prioridad | Esfuerzo |
|---|---|---|---|---|---|
| Estilo arquitectónico y su diagrama | 🟡 | Diagramas `/diagrams?d=arquitectura` y `/diagrams?d=estilo-arquitectonico`; falta la definición escrita con estilo de referencia: `borradores/israel-infraestructura/estilo-arquitectonico.md` | Israel | Alta | 3 h |
| Modelo de objetos | ✅ | `/diagrams?d=objetos` | Diego | Baja | 0,5 h |
| Modelo de robustez | ❌ | `borradores/diego-software/modelo-de-robustez.md` | Diego | Alta | 4 h |
| Modelo de interacción y dinámico | ✅ | Secuencia `/diagrams?d=secuencia`, comunicación `/diagrams?d=comunicacion`, estados `/diagrams?d=estados` | Diego | Baja | 1 h |
| Clases de software | ✅ | `/diagrams?d=clases` y `/diagrams?d=clases-capturar` (y las otras dos de clases de código) | Diego | Baja | 1 h |
| Componentes de software | 🟡 | `/diagrams?d=componentes` y `/diagrams?d=componentes-c4`; falta la tabla de puertos y adaptadores: `borradores/israel-infraestructura/componentes.md` | Israel | Media | 2 h |
| Modelo de despliegue | 🟡 | `/diagrams?d=despliegue`, `/diagrams?d=despliegue-nodos` y `/produccion`; falta el despliegue real de la demo: `borradores/israel-infraestructura/modelo-de-despliegue.md` | Israel | Alta | 3 h |
| Diseño de la GUI (parte de la especificación) | ❌ | `borradores/jenifer-ux/diseno-de-gui.md` | Jenifer | Alta | 4 h |

### Implementación y pruebas (10 %)

| Artefacto | Estado | Dónde está o estará | Responsable | Prioridad | Esfuerzo |
|---|---|---|---|---|---|
| Código (clases relevantes, nivel código C4) | 🟡 | El código existe; falta el documento que lo explica: `borradores/diego-software/clases-de-codigo.md` | Diego | Alta | 3 h |
| Pruebas (datos de prueba y pruebas de aceptación) | 🟡 | 337 pruebas automáticas; falta el documento: `borradores/diego-software/pruebas.md` | Diego | Alta | 3 h |
| Repositorio de versiones | ✅ | GitHub; dar acceso a la profesora | Israel | Alta | 0,5 h |

### Video-entrega (10 %) · MUY IMPORTANTE

| Artefacto | Estado | Dónde está o estará | Responsable | Prioridad | Esfuerzo |
|---|---|---|---|---|---|
| Video ejecutivo (5 ± 2 min, cámara abierta) | 🟡 | Apertura de 40 s lista en [`video/`](video/) (voces provisionales); falta grabar el ejecutivo con [`guion-del-video.md`](guion-del-video.md) | Los cuatro | **Muy alta** | 4 h (ensayo y grabación) |
| Capturas de IU (máx. 10, en diapositivas) | ❌ | `borradores/jenifer-ux/capturas-y-diapositivas.md` | Jenifer | Alta | 2 h |

**Resumen:** lo que más pesa y más falta es la **especificación de requerimientos** y el **video**,
ambos «MUY IMPORTANTE». El análisis y el diseño ya tienen casi todos sus diagramas; lo que les falta
es el documento que los explica y los relaciona.

---

## 2. Reparto

| Persona | Fortaleza | Artefactos |
|---|---|---|
| **Aldo** | Análisis de requerimientos | Visión, SRS (RF y RNF), stakeholders, actores, reglas de negocio, backlog y tablero, mapa de características, diccionario de datos y la **especificación de los 5 casos de uso** |
| **Jenifer** | UX/UI | Flujo de navegación, storyboard, diseño de GUI (incluida la sección GUI de cada caso de uso) y capturas para el video |
| **Diego** | Programación | CRC, robustez, clases de código, pruebas (incluidas las pruebas de aceptación de cada caso de uso), y presentar dominio, comportamiento, algoritmos, objetos e interacción |
| **Israel** | Servidores e infraestructura | Modelo de ambiente, estilo arquitectónico, componentes, despliegue, acceso al repositorio y que el sistema esté arriba el día del video |

Los artefactos que tocan a dos personas (la especificación de requerimientos) tienen un dueño que
integra (Aldo) y aportes con su nombre en la carátula de versiones.

---

## 3. Cómo se trabaja cada artefacto

1. **Rama propia** desde `master`: `git switch -c docs/vision-del-producto`.
2. **Revisar el borrador contra el sistema.** Abre la consola, corre lo que describe, lee el código
   que cita. Todo lo que no puedas explicar en voz alta, investígalo o quítalo.
3. **Reescribir con tus palabras.** No basta con cambiar sinónimos: decide qué se queda, qué sobra y
   qué falta. Completa todos los `[[PENDIENTE]]`, sobre todo los de «por qué» y «qué cambiarías».
4. **Mover el archivo** de `borradores/<persona>/` a la carpeta final del entregable (por ejemplo
   `entregables/requerimientos/`), quitar el aviso de borrador y subir la versión a 1.0 en la carátula.
5. **Llenar «Uso de IA»:** qué herramienta, qué cambiaste tú y quién lo revisó.
6. **Commits desde tu cuenta**, pequeños y con mensajes claros ([guía](guia-de-commits.md)).
7. **Pull request** y que **otra persona del equipo lo revise** antes de fusionar. Quien revisa
   pone su nombre en «Revisó».

---

## 4. Checklist final contra el PDF

Marcar solo cuando el artefacto esté **reescrito, revisado por otra persona y fusionado**.

### Requerimientos
- [ ] Todos los artefactos tienen carátula de versiones con al menos la versión 1.0 del equipo.
- [ ] Visión del producto (Wiegers, con elementos de la Product Box).
- [ ] SRS con RF y RNF; los RNF con la taxonomía extendida de Sommerville y su forma de medición.
- [ ] Stakeholders.
- [ ] Actores.
- [ ] Reglas de negocio en formato detallado de Ambler.
- [ ] Gestión del proyecto: tablero de requerimientos y backlog del producto.

### Análisis
- [ ] Modelo de ambiente (C4 System Landscape).
- [ ] Modelo de contexto (C4 contexto o DCU).
- [ ] Características de alto nivel (mapa, árbol o DCU general).
- [ ] Modelo CRC.
- [ ] Modelo de dominio (clases UML).
- [ ] Diccionario de datos (formato de Wiegers, versión 1).
- [ ] **Especificación de requerimientos:** cada CU con texto de especificación, HU, pruebas de aceptación, diseño de GUI y diseño de datos.
- [ ] RNF con definición y forma de medición o comprobación.
- [ ] Modelo de comportamiento: actividades de escenarios de CU y máquina de estados.
- [ ] Algoritmos (actividades, flowchart o pseudocódigo).
- [ ] Flujo de navegación (máquina de estados y storyboard).

### Diseño
- [ ] Estilo arquitectónico definido, con estilo de referencia y diagrama.
- [ ] Modelo de objetos.
- [ ] Modelo de robustez.
- [ ] Modelo de interacción y dinámico (secuencia o comunicación, estados).
- [ ] Clases de software.
- [ ] Componentes de software.
- [ ] Modelo de despliegue.

### Implementación y pruebas
- [ ] Clases de código de las partes más relevantes.
- [ ] Datos de prueba de las funciones más relevantes y pruebas de aceptación.
- [ ] Repositorio con acceso para la profesora.
- [ ] Video de 5 ± 2 min con cámara abierta de quienes presentan.
- [ ] Máximo 10 capturas de IU organizadas en diapositivas.

### Antes de entregar
- [ ] Ningún archivo entregado conserva el aviso «Borrador generado con IA» ni un `[[PENDIENTE]]`.
- [ ] Todos los artefactos tienen su sección «Uso de IA» llena.
- [ ] Cada integrante tiene commits propios en el historial de lo que le tocó.
- [ ] Cada integrante ensayó sus preguntas de [`preguntas-de-defensa.md`](preguntas-de-defensa.md).
- [ ] El sistema levanta en la PC de la demo siguiendo `borradores/israel-infraestructura/modelo-de-despliegue.md`.
- [ ] La entrega es antes de la fecha límite (la entrega tardía también resta).
