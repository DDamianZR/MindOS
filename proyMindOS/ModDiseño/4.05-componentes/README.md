# 4.5 Clases de software, contenedores y componentes

| Campo | Valor |
|---|---|
| Proyecto | MindOS |
| Equipo | Zero Tokens (Grupo 4BV1, ESCOM-IPN) |
| Disciplina | Modelo de diseño |
| Responsable | Diego Damian Canales Zendreros (4.5 Clases) e Israel Arguello Ruelas (4.6 Contenedores y componentes) |
| Revisó | Diego Damian Canales Zendreros / Israel Arguello Ruelas |

## Carátula de versiones

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador asistido con IA a partir del código y del plan. | Diego Canales |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Diego Canales |
| 10/12/2026 | 1.1 | Versión resumida y diagramas con una plantilla común; redacción asistida con IA. | Diego Canales |

## Contenido

### Clases de software (C4, nivel 4)

Es el nivel 4 de C4: un zoom al componente IngestionPipelineService y a la ruta de ingesta del contenedor Memory (figura de componentes, 4.6). Elegimos esta parte porque es la más usada (todo lo que entra pasa por aquí) y la que mejor muestra los puertos. Las clases y firmas son las del código (memory/src).

![Figura 21. Clases de software de la captura (C4, nivel 4).](diagramas/Fig.%2021%20-%20Clases%20de%20software%20de%20la%20captura.png)

*Figura 21. Clases de software de la captura (C4, nivel 4).*

La ruta ingest_knowledge solo conoce interfaces: EmbeddingPort, VectorStorePort y DatabasePort. En la demo esas interfaces las implementan adaptadores en memoria; en el servidor, OllamaEmbedding y los repositorios de Postgres. Las pruebas usan los adaptadores en memoria, por eso corren sin base de datos.

### Contenedores y componentes (C4, niveles 2 y 3)

Usamos los niveles 2 y 3 de C4. El de contenedores muestra los procesos que se despliegan por separado; el de componentes abre el contenedor Memory, que es el que tiene más piezas.

![Figura 22. Diagrama de contenedores (C4, nivel 2).](diagramas/Fig.%2022%20-%20Diagrama%20de%20contenedores%20%28C4%20Nivel%202%29.png)

*Figura 22. Diagrama de contenedores (C4, nivel 2).*

Todos los clientes entran por el Gateway menos el puente de WhatsApp, que habla directo con Comms porque es un proceso de Node.js dentro de la misma red. Agents no toca Redis: le pide a Memory por HTTP lo que necesita.

![Figura 23. Diagrama de componentes de Memory (C4, nivel 3).](diagramas/Fig.%2023%20-%20Componentes%20de%20Memory%20%28C4%20Nivel%203%29.png)

*Figura 23. Diagrama de componentes de Memory (C4, nivel 3).*

Los componentes de arriba dependen hacia abajo, hacia los puertos, y los adaptadores implementan esos puertos. Así, cambiar Postgres por los adaptadores en memoria (lo que hace la demo) no toca ni las rutas ni los servicios.

### Editables de StarUML

- [MindOs.mdj](../diagramas-staruml/MindOs.mdj) — contiene **Fig. 21** (Clases de software de la captura).
- [Arquitectura_C4_y_Flujograma.mdj](../diagramas-staruml/Arquitectura_C4_y_Flujograma.mdj) — contiene **Fig. 22** (Contenedores C4) y **Fig. 23** (Componentes de Memory C4).

## Declaración de uso de IA

Usamos Claude (Anthropic) en Claude Code como apoyo para redactar los borradores iniciales a partir del código y del plan del proyecto y para sintetizar esta entrega; los diagramas finales de arquitectura, análisis y diseño se modelaron manualmente en StarUML. Los datos (requerimientos, reglas, pruebas y cifras) provienen del código y del repositorio, y el equipo revisó y validó cada artefacto antes de la entrega. Debido a que los cuatro integrantes trabajaron desde la cuenta de Diego en GitHub y Claude Code, la autoría individual de cada artefacto se registra en su carátula de versiones.
