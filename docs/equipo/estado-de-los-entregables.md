# Estado de los entregables de Análisis y Diseño de Sistemas: MindOS

Esta carpeta reúne los artefactos del curso, sus diagramas editables, el documento Word, el manual de usuario y el material de coordinación del equipo. Cada fase tiene un índice propio.

| Fase | Contenido |
|---|---|
| [2. Requerimientos](../../proyMindOS/Requerimientos/) | Visión, participantes, especificación, reglas de negocio y planificación. |
| [3. Modelo de análisis](../../proyMindOS/ModAnalisis/) | Entorno, dominio, casos de uso, comportamiento y navegación. |
| [4. Modelo de diseño](../../proyMindOS/ModDise%C3%B1o/) | Arquitectura, objetos, interacción, componentes, despliegue e interfaz. |
| [5. Implementación y pruebas](../../proyMindOS/Implementaci%C3%B3n/) | Código, pruebas y repositorio de versiones. |
| [6. Manual de usuario](../../proyMindOS/Implementaci%C3%B3n/manual-de-usuario/) | Manual incluido en el Word y capturas de sus procedimientos. |
| [7. Producto funcionando](../../proyMindOS/VideoEntrega/) | Capturas, diapositivas y video de presentación. |

El [documento Word](../documento-word/) se genera desde su propia carpeta:

```powershell
cd ../documento-word
python generar_documento.py
python generar_documento.py --completo
```

Cada diagrama tiene su archivo `.drawio` en la subcarpeta `diagramas/` del artefacto correspondiente. Las guías, el diálogo de avance, los guiones y las plantillas están en el [índice del equipo](README.md).

---

## 1. Gap analysis contra el PDF

**Estado:** Completo: existe y basta con revisarlo y presentarlo · Parcial: existe a medias · Pendiente: falta.
**Prioridad** según el peso en la calificación y lo que el PDF marca como «MUY IMPORTANTE».
**Esfuerzo** en horas de trabajo de una persona para dejarlo listo para entregar (borrador incluido).

### Requerimientos (10 %)

| Artefacto | Estado | Dónde está o estará | Responsable | Prioridad | Esfuerzo |
|---|---|---|---|---|---|
| Carátula de versiones (todos) | Pendiente | Tabla al inicio de cada artefacto ([plantilla](plantillas/artefacto.md)) | Cada responsable | Alta | 0,5 h c/u |
| Visión del producto | Pendiente | [2.1 Visión del producto](../../proyMindOS/Requerimientos/2.01-vision-del-producto/) | Aldo | Alta | 3 h |
| SRS (RF y RNF, taxonomía extendida) | Pendiente | [2.4 SRS](../../proyMindOS/Requerimientos/2.04-srs/) | Aldo | Alta | 6 h |
| Definición de stakeholders | Pendiente | [2.2 Stakeholders](../../proyMindOS/Requerimientos/2.02-stakeholders/) | Aldo | Media | 1,5 h |
| Definición de actores | Pendiente | [2.3 Actores](../../proyMindOS/Requerimientos/2.03-actores/) | Aldo | Media | 1,5 h |
| Reglas de negocio (formato de Ambler) | Pendiente | [2.5 Reglas de negocio](../../proyMindOS/Requerimientos/2.05-reglas-de-negocio/) | Aldo | Media | 3 h |
| Gestión del proyecto (tablero y backlog) | Parcial | El plan en `plan/` tiene las tareas; falta como backlog de HU: [2.7 Backlog y tablero](../../proyMindOS/Requerimientos/2.07-backlog-y-tablero/) | Aldo | Media | 3 h |

### Análisis (10 %)

| Artefacto | Estado | Dónde está o estará | Responsable | Prioridad | Esfuerzo |
|---|---|---|---|---|---|
| Modelo de ambiente (C4 System Landscape) | Parcial | Hay contexto C4 (`/diagrams?d=contexto-c4`); falta el landscape: [3.1 Modelo de ambiente](../../proyMindOS/ModAnalisis/3.01-modelo-de-ambiente/) | Israel | Media | 2 h |
| Modelo de contexto | Completo | C4 contexto `/diagrams?d=contexto-c4` y casos de uso `/diagrams?d=casos-de-uso`; [3.2 Modelo de contexto](../../proyMindOS/ModAnalisis/3.02-modelo-de-contexto/) | Israel | Baja | 0,5 h |
| Características de alto nivel | Parcial | Casos de uso `/diagrams?d=casos-de-uso`; falta el mapa: [2.6 Mapa de características](../../proyMindOS/Requerimientos/2.06-mapa-de-caracteristicas/) | Aldo | Media | 1,5 h |
| Modelo CRC | Pendiente | [3.4 Modelo CRC](../../proyMindOS/ModAnalisis/3.04-modelo-crc/) | Diego | Media | 3 h |
| Modelo de dominio (clases UML) | Completo | `/diagrams?d=clases`; [3.5 Modelo de dominio](../../proyMindOS/ModAnalisis/3.05-modelo-de-dominio/) | Diego | Baja | 1 h |
| Diccionario de datos (Wiegers) | Parcial | Diagrama `/diagrams?d=diccionario`; falta en formato de tabla: [3.6 Diccionario de datos](../../proyMindOS/ModAnalisis/3.06-diccionario-de-datos/) | Aldo | Media | 2 h |
| **Especificación de requerimientos** (CU + HU + pruebas de aceptación + GUI + datos) · **MUY IMPORTANTE** | Pendiente | [3.7 Especificación de casos de uso](../../proyMindOS/ModAnalisis/3.07-especificacion-de-casos-de-uso/) (5 casos de uso) | Aldo, con Jenifer en la GUI y Diego en las pruebas | **Muy alta** | 10 h |
| RNF: definición y forma de medición | Pendiente | Dentro de [2.4 SRS](../../proyMindOS/Requerimientos/2.04-srs/) | Aldo | Alta | incluido en SRS |
| Modelo de comportamiento (actividades y estados) | Completo | Estados `/diagrams?d=estados`; [3.8 Modelo de comportamiento](../../proyMindOS/ModAnalisis/3.08-modelo-de-comportamiento/) | Diego | Baja | 1 h |
| Algoritmos | Completo | Flujo `/diagrams?d=algoritmo`; [3.9 Algoritmos](../../proyMindOS/ModAnalisis/3.09-algoritmos/) | Diego | Baja | 0,5 h |
| Flujo de navegación (máquina de estados y storyboard) | Parcial | `/diagrams?d=storyboard` y `/diagrams?d=navegacion`; faltan como documento: [3.10 Flujo de navegación](../../proyMindOS/ModAnalisis/3.10-flujo-de-navegacion/) y [3.11 Storyboard](../../proyMindOS/ModAnalisis/3.11-storyboard/) | Jenifer | Alta | 4 h |

### Diseño (20 %)

| Artefacto | Estado | Dónde está o estará | Responsable | Prioridad | Esfuerzo |
|---|---|---|---|---|---|
| Estilo arquitectónico y su diagrama | Parcial | Diagramas `/diagrams?d=arquitectura` y `/diagrams?d=estilo-arquitectonico`; falta la definición escrita con estilo de referencia: [4.1 Estilo arquitectónico](../../proyMindOS/ModDise%C3%B1o/4.01-estilo-arquitectonico/) | Israel | Alta | 3 h |
| Modelo de objetos | Completo | `/diagrams?d=objetos`; [4.2 Modelo de objetos](../../proyMindOS/ModDise%C3%B1o/4.02-modelo-de-objetos/) | Diego | Baja | 0,5 h |
| Modelo de robustez | Pendiente | [4.3 Modelo de robustez](../../proyMindOS/ModDise%C3%B1o/4.03-modelo-de-robustez/) | Diego | Alta | 4 h |
| Modelo de interacción y dinámico | Completo | Secuencia `/diagrams?d=secuencia`, comunicación `/diagrams?d=comunicacion`, estados `/diagrams?d=estados`; [4.4 Modelo de interacción](../../proyMindOS/ModDise%C3%B1o/4.04-modelo-de-interaccion/) | Diego | Baja | 1 h |
| Clases de software | Completo | `/diagrams?d=clases` y `/diagrams?d=clases-capturar` (y las otras dos de clases de código); [5.1 Código](../../proyMindOS/Implementaci%C3%B3n/5.01-codigo/) | Diego | Baja | 1 h |
| Componentes de software | Parcial | `/diagrams?d=componentes` y `/diagrams?d=componentes-c4`; falta la tabla de puertos y adaptadores: [4.5 Componentes](../../proyMindOS/ModDise%C3%B1o/4.05-componentes/) | Israel | Media | 2 h |
| Modelo de despliegue | Parcial | `/diagrams?d=despliegue`, `/diagrams?d=despliegue-nodos` y `/produccion`; falta el despliegue real de la demo: [4.6 Modelo de despliegue](../../proyMindOS/ModDise%C3%B1o/4.06-modelo-de-despliegue/) | Israel | Alta | 3 h |
| Diseño de la GUI (parte de la especificación) | Pendiente | [4.7 Diseño de la GUI](../../proyMindOS/ModDise%C3%B1o/4.07-diseno-de-gui/) | Jenifer | Alta | 4 h |

### Implementación y pruebas (10 %)

| Artefacto | Estado | Dónde está o estará | Responsable | Prioridad | Esfuerzo |
|---|---|---|---|---|---|
| Código (clases relevantes, nivel código C4) | Parcial | El código existe; falta el documento que lo explica: [5.1 Código](../../proyMindOS/Implementaci%C3%B3n/5.01-codigo/) | Diego | Alta | 3 h |
| Pruebas (datos de prueba y pruebas de aceptación) | Parcial | 337 pruebas automáticas; falta el documento: [5.2 Pruebas](../../proyMindOS/Implementaci%C3%B3n/5.02-pruebas/) | Diego | Alta | 3 h |
| Repositorio de versiones | Completo | [5.3 Repositorio de versiones](../../proyMindOS/Implementaci%C3%B3n/5.03-repositorio-de-versiones/); dar acceso a la profesora | Israel | Alta | 0,5 h |

### Video-entrega (10 %) · MUY IMPORTANTE

| Artefacto | Estado | Dónde está o estará | Responsable | Prioridad | Esfuerzo |
|---|---|---|---|---|---|
| Video ejecutivo (5 ± 2 min, cámara abierta) | Parcial | Apertura de 40 s lista en [VideoEntrega/video/](../../proyMindOS/VideoEntrega/video/) (voces provisionales); falta grabar el ejecutivo con [guion-del-video.md](guion-del-video.md) | Los cuatro | **Muy alta** | 4 h (ensayo y grabación) |
| Capturas de IU (máx. 10, en diapositivas) | Pendiente | [7.1 Capturas y diapositivas](../../proyMindOS/VideoEntrega/7.01-capturas-y-diapositivas/) | Jenifer | Alta | 2 h |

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

1. Abrir el artefacto desde el índice de su fase y revisarlo contra el sistema y el código que cita.
2. Completar los datos pendientes, verificar diagramas y actualizar la carátula de versiones cuando corresponda.
3. Hacer commits pequeños desde la cuenta de quien realizó el trabajo, siguiendo la [guía del equipo](guia-de-commits.md).
4. Solicitar la revisión de otra persona del equipo antes de integrar el cambio.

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
- [ ] Ningún archivo entregado conserva avisos provisionales ni un `[[PENDIENTE]]`.
- [ ] Cada integrante tiene commits propios en el historial de lo que le tocó.
- [ ] Cada integrante ensayó sus preguntas de [`preguntas-de-defensa.md`](preguntas-de-defensa.md).
- [ ] El sistema levanta en la PC de la demo siguiendo `proyMindOS/ModDiseño/4.06-modelo-de-despliegue/README.md`.
- [ ] La entrega es antes de la fecha límite (la entrega tardía también resta).
