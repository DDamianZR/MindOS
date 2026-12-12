# MindOS

Narrativa del proyecto. Equipo Zero Tokens.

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

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 09/12/2026 | 0.1 | Narrativa del proyecto y organización de la entrega. | Equipo Zero Tokens (con IA) |
| 10/12/2026 | 1.0 | Ajustada al documento reescrito con el formato de la profesora. | Equipo Zero Tokens (con IA) |
| 11/12/2026 | 1.1 | Carátulas de cambios repartidas en 4 aportaciones por integrante. | Diego Canales (con IA) |

## Carátulas de cambios por integrante

Cada artefacto lleva su carátula de cambios con solo las personas que hicieron el trabajo, tomadas de las carátulas del documento entregado (Entregables_MindOS_AyDS.docx). Para repartir la revisión, el trabajo de cada integrante se agrupa en **4 aportaciones**; una aportación puede abarcar más de un artefacto. Todo se hizo con apoyo de IA, como dice la sección «Uso de IA».

Color por integrante: 🟦 Aldo Zamora · 🟩 Israel Arguello · 🟧 Diego Canales · 🟪 Jennifer Rueda.

### Resumen

| Integrante | Aportación | Artefactos |
|---|---|---|
| 🟦 Aldo Zamora | **A1** Visión, stakeholders y actores | [2.1 Visión del producto](Requerimientos/2.01-vision-del-producto/), [2.2 Stakeholders](Requerimientos/2.02-stakeholders/), [2.3 Actores](Requerimientos/2.03-actores/) |
| 🟦 Aldo Zamora | **A2** SRS y reglas de negocio | [2.4 Especificación de requerimientos (SRS)](Requerimientos/2.04-srs/), [2.5 Reglas de negocio](Requerimientos/2.05-reglas-de-negocio/) |
| 🟦 Aldo Zamora | **A3** Backlog, características de alto nivel y algoritmos | [Mapa de características](Requerimientos/2.06-mapa-de-caracteristicas/), [2.6 Backlog y tablero de requerimientos](Requerimientos/2.07-backlog-y-tablero/), [3.3 Características de alto nivel](ModAnalisis/3.03-casos-de-uso/), [3.9 Algoritmos](ModAnalisis/3.09-algoritmos/) |
| 🟦 Aldo Zamora | **A4** Dominio, diccionario de datos y especificación de casos de uso | [3.5 Modelo de dominio](ModAnalisis/3.05-modelo-de-dominio/), [3.6 Diccionario de datos](ModAnalisis/3.06-diccionario-de-datos/), [3.7 Especificación de requerimientos](ModAnalisis/3.07-especificacion-de-casos-de-uso/) |
| 🟩 Israel Arguello | **I1** Modelo de ambiente y modelo de contexto | [3.1 Modelo de ambiente](ModAnalisis/3.01-modelo-de-ambiente/), [3.2 Modelo de contexto](ModAnalisis/3.02-modelo-de-contexto/) |
| 🟩 Israel Arguello | **I2** Estilo arquitectónico y modelo de despliegue | [4.1 Estilo arquitectónico](ModDiseño/4.01-estilo-arquitectonico/), [4.7 Modelo de despliegue](ModDiseño/4.06-modelo-de-despliegue/) |
| 🟩 Israel Arguello | **I3** Modelo de interacción, contenedores y componentes | [4.4 Modelo de interacción](ModDiseño/4.04-modelo-de-interaccion/), [4.6 Contenedores y componentes](ModDiseño/4.05-componentes/) |
| 🟩 Israel Arguello | **I4** Código, repositorio de versiones y pruebas | [5.2 Datos de prueba y pruebas de aceptación](Implementación/5.02-pruebas/), [5.1 Código y repositorio de versiones](Implementación/5.03-repositorio-de-versiones/) |
| 🟧 Diego Canales | **D1** Modelo CRC | [3.4 Modelo CRC](ModAnalisis/3.04-modelo-crc/) |
| 🟧 Diego Canales | **D2** Modelo de comportamiento | [3.8 Modelo de comportamiento](ModAnalisis/3.08-modelo-de-comportamiento/) |
| 🟧 Diego Canales | **D3** Modelo de objetos y modelo de robustez | [4.2 Modelo de objetos](ModDiseño/4.02-modelo-de-objetos/), [4.3 Modelo de robustez](ModDiseño/4.03-modelo-de-robustez/) |
| 🟧 Diego Canales | **D4** Clases de software | [4.5 Clases de software](Implementación/5.01-codigo/) |
| 🟪 Jennifer Rueda | **J1** Diccionario de datos (con Aldo) | [3.6 Diccionario de datos](ModAnalisis/3.06-diccionario-de-datos/) |
| 🟪 Jennifer Rueda | **J2** Especificación de casos de uso (con Aldo) | [3.7 Especificación de requerimientos](ModAnalisis/3.07-especificacion-de-casos-de-uso/) |
| 🟪 Jennifer Rueda | **J3** Flujo de navegación y storyboard | [3.10 Flujo de navegación](ModAnalisis/3.10-flujo-de-navegacion/), [Storyboard](ModAnalisis/3.11-storyboard/) |
| 🟪 Jennifer Rueda | **J4** Video-demo y capturas de la interfaz | [5.3 Video-demo y capturas de la interfaz](VideoEntrega/7.01-capturas-y-diapositivas/) |

Fuera del reparto: [Diseño de la GUI](ModDiseño/4.07-diseno-de-gui/) (Jennifer Rueda; no entra en el documento), el [manual de usuario](Implementación/manual-de-usuario/) y esta narrativa (Equipo Zero Tokens). La versión 1.1 del documento, el resumen de todos los artefactos, la hizo Diego Canales y está en la carátula general del documento.

### 🟦 Aldo Zamora

#### 🟦 A1 · Visión, stakeholders y actores (aportación 1 de 4)

**Documento:** [2.1 Visión del producto](Requerimientos/2.01-vision-del-producto/)

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Aldo Zamora (con IA) |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Aldo Zamora (con IA) |

**Documento:** [2.2 Stakeholders](Requerimientos/2.02-stakeholders/)

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Aldo Zamora (con IA) |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Aldo Zamora (con IA) |

**Documento:** [2.3 Actores](Requerimientos/2.03-actores/)

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Aldo Zamora (con IA) |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Aldo Zamora (con IA) |

#### 🟦 A2 · SRS y reglas de negocio (aportación 2 de 4)

**Documento:** [2.4 Especificación de requerimientos (SRS)](Requerimientos/2.04-srs/)

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Aldo Zamora (con IA) |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Aldo Zamora (con IA) |

**Documento:** [2.5 Reglas de negocio](Requerimientos/2.05-reglas-de-negocio/)

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Aldo Zamora (con IA) |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Aldo Zamora (con IA) |

#### 🟦 A3 · Backlog, características de alto nivel y algoritmos (aportación 3 de 4)

**Documento:** [Mapa de características (va dentro de 3.3)](Requerimientos/2.06-mapa-de-caracteristicas/)

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Aldo Zamora (con IA) |
| 03/12/2026 | 0.2 | Contenido completo y diagramas. | Aldo Zamora (con IA) |
| 08/12/2026 | 0.3 | Carátula y carpeta propia del artefacto. | Aldo Zamora (con IA) |

**Documento:** [2.6 Backlog y tablero de requerimientos](Requerimientos/2.07-backlog-y-tablero/)

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Aldo Zamora (con IA) |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Aldo Zamora (con IA) |

**Documento:** [3.3 Características de alto nivel](ModAnalisis/3.03-casos-de-uso/)

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Aldo Zamora (con IA) |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Aldo Zamora (con IA) |

**Documento:** [3.9 Algoritmos](ModAnalisis/3.09-algoritmos/)

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Aldo Zamora (con IA) |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Aldo Zamora (con IA) |

#### 🟦 A4 · Dominio, diccionario de datos y especificación de casos de uso (aportación 4 de 4)

**Documento:** [3.5 Modelo de dominio](ModAnalisis/3.05-modelo-de-dominio/)

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Aldo Zamora (con IA) |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Aldo Zamora (con IA) |

**Documento:** [3.6 Diccionario de datos](ModAnalisis/3.06-diccionario-de-datos/)

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Aldo Zamora y Jennifer Rueda (con IA) |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Aldo Zamora y Jennifer Rueda (con IA) |

**Documento:** [3.7 Especificación de requerimientos](ModAnalisis/3.07-especificacion-de-casos-de-uso/)

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Aldo Zamora y Jennifer Rueda (con IA) |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Aldo Zamora y Jennifer Rueda (con IA) |

### 🟩 Israel Arguello

#### 🟩 I1 · Modelo de ambiente y modelo de contexto (aportación 1 de 4)

**Documento:** [3.1 Modelo de ambiente](ModAnalisis/3.01-modelo-de-ambiente/)

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Israel Arguello (con IA) |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Israel Arguello (con IA) |

**Documento:** [3.2 Modelo de contexto](ModAnalisis/3.02-modelo-de-contexto/)

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Israel Arguello (con IA) |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Israel Arguello (con IA) |

#### 🟩 I2 · Estilo arquitectónico y modelo de despliegue (aportación 2 de 4)

**Documento:** [4.1 Estilo arquitectónico](ModDiseño/4.01-estilo-arquitectonico/)

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Israel Arguello (con IA) |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Israel Arguello (con IA) |

**Documento:** [4.7 Modelo de despliegue](ModDiseño/4.06-modelo-de-despliegue/)

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Israel Arguello (con IA) |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Israel Arguello (con IA) |

#### 🟩 I3 · Modelo de interacción, contenedores y componentes (aportación 3 de 4)

**Documento:** [4.4 Modelo de interacción](ModDiseño/4.04-modelo-de-interaccion/)

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Israel Arguello (con IA) |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Israel Arguello (con IA) |

**Documento:** [4.6 Contenedores y componentes](ModDiseño/4.05-componentes/)

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Israel Arguello (con IA) |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Israel Arguello (con IA) |

#### 🟩 I4 · Código, repositorio de versiones y pruebas (aportación 4 de 4)

**Documento:** [5.2 Datos de prueba y pruebas de aceptación](Implementación/5.02-pruebas/)

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Israel Arguello (con IA) |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Israel Arguello (con IA) |

**Documento:** [5.1 Código y repositorio de versiones](Implementación/5.03-repositorio-de-versiones/)

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Israel Arguello (con IA) |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Israel Arguello (con IA) |

### 🟧 Diego Canales

#### 🟧 D1 · Modelo CRC (aportación 1 de 4)

**Documento:** [3.4 Modelo CRC](ModAnalisis/3.04-modelo-crc/)

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Diego Canales (con IA) |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Diego Canales (con IA) |

#### 🟧 D2 · Modelo de comportamiento (aportación 2 de 4)

**Documento:** [3.8 Modelo de comportamiento](ModAnalisis/3.08-modelo-de-comportamiento/)

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Diego Canales (con IA) |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Diego Canales (con IA) |

#### 🟧 D3 · Modelo de objetos y modelo de robustez (aportación 3 de 4)

**Documento:** [4.2 Modelo de objetos](ModDiseño/4.02-modelo-de-objetos/)

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Diego Canales (con IA) |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Diego Canales (con IA) |

**Documento:** [4.3 Modelo de robustez](ModDiseño/4.03-modelo-de-robustez/)

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Diego Canales (con IA) |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Diego Canales (con IA) |

#### 🟧 D4 · Clases de software (aportación 4 de 4)

**Documento:** [4.5 Clases de software](Implementación/5.01-codigo/)

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Diego Canales (con IA) |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Diego Canales (con IA) |

### 🟪 Jennifer Rueda

#### 🟪 J1 · Diccionario de datos (con Aldo) (aportación 1 de 4)

**Documento:** [3.6 Diccionario de datos](ModAnalisis/3.06-diccionario-de-datos/)

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Aldo Zamora y Jennifer Rueda (con IA) |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Aldo Zamora y Jennifer Rueda (con IA) |

#### 🟪 J2 · Especificación de casos de uso (con Aldo) (aportación 2 de 4)

**Documento:** [3.7 Especificación de requerimientos](ModAnalisis/3.07-especificacion-de-casos-de-uso/)

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Aldo Zamora y Jennifer Rueda (con IA) |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Aldo Zamora y Jennifer Rueda (con IA) |

#### 🟪 J3 · Flujo de navegación y storyboard (aportación 3 de 4)

**Documento:** [3.10 Flujo de navegación](ModAnalisis/3.10-flujo-de-navegacion/)

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Jennifer Rueda (con IA) |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Jennifer Rueda (con IA) |

**Documento:** [Storyboard (va dentro de 3.10)](ModAnalisis/3.11-storyboard/)

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Jennifer Rueda (con IA) |
| 03/12/2026 | 0.2 | Contenido completo y diagramas. | Jennifer Rueda (con IA) |
| 08/12/2026 | 0.3 | Carátula y carpeta propia del artefacto. | Jennifer Rueda (con IA) |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora; redacción asistida con IA. | Jennifer Rueda (con IA) |

#### 🟪 J4 · Video-demo y capturas de la interfaz (aportación 4 de 4)

**Documento:** [5.3 Video-demo y capturas de la interfaz](VideoEntrega/7.01-capturas-y-diapositivas/)

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Jennifer Rueda (con IA) |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Jennifer Rueda (con IA) |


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

La especificación de los casos de uso está en [ModAnalisis/3.07-especificacion-de-casos-de-uso](ModAnalisis/3.07-especificacion-de-casos-de-uso/) y el manual en [Implementación/manual-de-usuario](Implementaci%C3%B3n/manual-de-usuario/). Cada artefacto tiene su README con carátula de versiones; si tiene diagramas, la subcarpeta `diagramas/` guarda el archivo fuente editable y su imagen.

El documento consolidado sigue el orden de la guía de la profesora, así que algunos números cambian: el mapa de características (2.06) va dentro de 3.3 Características de alto nivel; el backlog (2.07) es la 2.6; las clases de código (5.01) son la 4.5 del diseño; componentes y despliegue son la 4.6 y la 4.7; el repositorio es la 5.1, las pruebas la 5.2 y el video la 5.3; el manual es el anexo I. El diseño de la GUI (4.07) no entra como sección propia: la interfaz de cada caso de uso está en su especificación (3.7).

## Estado del sistema

El SRS especifica 30 requerimientos funcionales y 22 no funcionales, y la sección 3.7 especifica los cinco casos de uso principales con sus pruebas de aceptación. En la demo funcionan el inicio de sesión, la captura con versión y origen, la búsqueda, las preguntas cognitivas, la línea de tiempo, las aprobaciones, el asistente con la API de Claude, las rutinas, Telegram, el servidor MCP y la consola. WhatsApp tiene el traductor y la API probados (14 pruebas) y falta el teléfono real. El texto de imágenes, PDF y audio corre simulado en la laptop. Lo pendiente son las pruebas con Ollama, con Docker y con un teléfono. Qué prueba de aceptación pasa y cuál falta por ejecutar está en la sección 5.2 del [PDF](../docs/documento-word/Entregables_MindOS_AyDS.pdf) y del [Word](../docs/documento-word/Entregables_MindOS_AyDS.docx).

La corrida del 10/12/2026, registrada en el README de [pruebas](Implementaci%C3%B3n/5.02-pruebas/README.md) y en la sección 5.2 del documento, dio 368 pruebas de Python que pasaron, 2 omitidas y 23 deseleccionadas (las de integración), y 14 de WhatsApp que pasaron. El job `lint-test` de [GitHub Actions](../.github/workflows/ci.yml) corre `pytest -m "not integration"`. El documento marca ese CI en verde en `master` (RNF-18).

## Cómo revisarlo

- Video: [mindos-agente-personal.mp4](VideoEntrega/video/mindos-agente-personal.mp4).
- Documento consolidado: [PDF](../docs/documento-word/Entregables_MindOS_AyDS.pdf), [Word](../docs/documento-word/Entregables_MindOS_AyDS.docx) y [Word con los diagramas en hojas horizontales](../docs/documento-word/Entregables_MindOS_AyDS_completo.docx).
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

Como herramienta de trabajo, usamos Claude Code para apoyarnos en la programación; para generar los primeros borradores de los artefactos a partir del código (los de las carpetas numeradas de `proyMindOS/`, que así lo dicen en su encabezado); para dibujar los diagramas con un script y exportarlos como imagen; para sacar las capturas de la consola; y para armar el documento consolidado, incluido el manual de usuario. El 10/12/2026 el documento se reescribió con IA en el orden y los formatos que pide la profesora. Las voces del corte guía del video se generaron con Qwen3-TTS.

Por falta de coordinación trabajamos los cuatro desde la cuenta de Diego, tanto en Claude Code como en GitHub; por eso el historial del repositorio muestra un solo autor, y la carátula de cada artefacto dice quién lo hizo. Cada integrante revisa su parte contra el sistema funcionando y la reescribe con sus palabras. El historial de revisiones de cada artefacto dice qué versiones se hicieron con IA; cada quien agrega su fila cuando revisa su parte.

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
- Anthropic. Claude (modelo de lenguaje) y Claude Code. https://www.anthropic.com
