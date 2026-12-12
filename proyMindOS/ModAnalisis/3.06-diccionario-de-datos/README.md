# Diccionario de datos — versión 1

> **Borrador generado con IA — pendiente de revisión y reescritura por el equipo.**
> Este archivo es un punto de partida. Antes de entregarlo, la persona responsable lo revisa contra
> el sistema, lo reescribe con sus palabras, completa los `[[PENDIENTE: …]]` y borra este aviso.

| Campo | Valor |
|---|---|
| Proyecto | MindOS |
| Disciplina | Requerimientos |
| Responsable | Aldo (con Jennifer para la GUI) |
| Revisó | [[PENDIENTE]] |

## Carátula de versiones

> **Eq Zero Tokens · MindOS**  
> **Documento:** 3.6 Diccionario de datos  
> **Historial de revisiones**
>
> 🟦 **A4 · Aldo Zamora** (aportación 4 de 4): Dominio, diccionario de datos y especificación de casos de uso  
> 🟪 **J1 · Jennifer Rueda** (aportación 1 de 4): Diccionario de datos (con Aldo)

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Aldo Zamora y Jennifer Rueda (con IA) |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Aldo Zamora y Jennifer Rueda (con IA) |

## Contenido

Seguimos el formato de Wiegers y Beatty (cap. 13, fig. 13-4). Es la versión 1: describe los datos como los ve el dueño, no las columnas de la base. Notación: `=` se compone de, `+` y, `{ }` repetición (mín:máx), `( )` opcional, `[ | ]` una opción.

### Estructuras de datos

<!-- word-table: caption=Estructuras de datos; widths=3.4,5.2,7.8 -->
| Elemento | Descripción | Composición |
|---|---|---|
| Objeto cognitivo | Una pieza de conocimiento del dueño que conserva su identidad aunque cambie. | Identificador + Tipo de objeto + Fecha de creación + {Versión}1:n |
| Versión | Estado del objeto en un momento; cada cambio crea una nueva. | Número de versión + Título + Contenido + Confianza + Importancia + Estado + Autor + Fecha de la versión + (Fuente) + {Evidencia}0:n + (Fecha de archivo) |
| Fuente | De dónde vino una versión. | Tipo de origen + (Dirección) + (Referencia) + Fecha de captura |
| Evidencia | Cita que respalda una versión. | [Identificador de objeto \| Dirección] + (Cita textual) + Peso |
| Relación | Vínculo con significado entre dos objetos. | Objeto origen + Objeto destino + Tipo de relación + Vigente desde + (Vigente hasta) |
| Episodio de razonamiento | Registro de una corrida del agente. | Meta + Agente + Estado del episodio + Inicio + (Fin) + (Resultado final) + {Paso de razonamiento}1:n |
| Paso de razonamiento | Lo que el agente hizo en un momento del episodio. | Orden + Tipo de paso + (Entrada) + (Salida) + (Capacidad) + (Aprobado) + {Identificador de objeto}0:n |
| Aprobación | Acción sensible detenida hasta que el dueño decida. | Identificador + Capacidad + Parámetros + Estado de aprobación + Fecha de creación + (Resuelta por) + (Fecha de resolución) |
| Rutina | Tarea que el asistente ejecuta según un horario. | Identificador + Título + Instrucción + Horario + Zona horaria + Estado de rutina + Creada por + (Próxima ejecución) + {Ejecución de rutina}0:n |
| Ejecución de rutina | Una corrida de una rutina. | Inicio + (Fin) + Estado de ejecución + (Resultado) + (Tokens) + (Costo) |
| Conversación | Hilo de mensajes entre el dueño y el asistente. | Identificador + {Mensaje}0:n |
| Mensaje | Un turno de la conversación. | Rol + Texto + {Fuente citada}0:n |

### Elementos de datos

<!-- word-table: caption=Elementos de datos; widths=3.0,4.0,2.6,1.9,4.9 -->
| Elemento | Descripción | Composición o tipo | Longitud | Valores |
|---|---|---|---|---|
| Identificador | Clave única, ordenada en el tiempo. | UUID versión 7 | 36 caracteres | Único |
| Tipo de objeto | Clase de conocimiento. | Texto | 50 | nota, idea, documento, conversación, concepto, persona, proyecto, tarea, recurso, tecnología, evento, observación, experiencia, pregunta, hipótesis, investigación, evidencia, decisión, resultado, aprendizaje, hecho, hallazgo |
| Número de versión | Lugar de la versión dentro del objeto. | Entero | — | 1 o mayor |
| Título | Nombre corto de la versión. | Texto | 255 | Obligatorio |
| Contenido | Cuerpo de la versión. | Texto | Sin límite | Obligatorio |
| Confianza | Qué tan seguro está el dueño del contenido. | Decimal | — | 0 a 1; 0.5 por omisión |
| Importancia | Qué tanto le importa al dueño. | Decimal | — | 0 a 1; 0.5 por omisión |
| Estado | Situación de la versión, distinta del tipo. | Texto | 20 | borrador, activo, hipótesis, hecho, reemplazado, archivado |
| Autor | Quién escribió la versión. | Texto | 100 | Obligatorio |
| Fecha de archivo | Momento en que el objeto se archivó. | Fecha y hora | — | Vacía si el objeto está visible |
| Tipo de origen | Canal de la captura. | Texto | 30 | whatsapp, pdf, imagen, audio, web, cli, api, agente |
| Dirección | Ubicación estable del origen. | Texto (URI) | Sin límite | Opcional |
| Peso | Cuánto aporta una evidencia. | Decimal | — | 0 o más; 1 por omisión |
| Tipo de relación | Significado del vínculo. | Texto | 50 | parte de, relacionado con, derivado de, respalda, contradice, causado por, duplicado de, menciona, responde, evidencia, decide, lleva a, personalizado |
| Estado del episodio | Situación de una corrida del agente. | Texto | 20 | en curso, completado, fallido, esperando aprobación, rechazado |
| Tipo de paso | Clase de paso del agente. | Texto | 20 | planear, ejecutar, revisar, replanear, concluir |
| Estado de aprobación | Situación de una aprobación. | Texto | 20 | pendiente, aprobada, rechazada |
| Título de rutina | Nombre de la rutina. | Texto | 120 | Obligatorio |
| Instrucción | Lo que el asistente debe hacer en cada ejecución. | Texto | 4000 | Obligatoria |
| Horario | Cuándo se ejecuta la rutina. | Minuto + Hora + Día del mes + Mes + Día de la semana (cron) | 5 campos | Expresión cron válida |
| Zona horaria | Zona en que se interpreta el horario. | Texto (nombre IANA) | — | Por ejemplo America/Mexico_City |
| Estado de rutina | Situación de la rutina. | Texto | 30 | pendiente de activación, activa, pausada, archivada |
| Creada por | Quién creó la rutina. | Texto | — | dueño, asistente |
| Estado de ejecución | Resultado de una corrida. | Texto | — | en curso, correcta, error |
| Rol | Quién habla en un mensaje. | Texto | — | usuario, asistente |
| Texto del mensaje | Lo que escribe el dueño al asistente. | Texto | 50 000 | Obligatorio |
| Embedding | Representación numérica del significado de una versión. | Vector de decimales | 768 | Calculado por Ollama con nomic-embed-text |

## Referencias

- Wiegers, Karl y Beatty, Joy. *Software Requirements*, capítulo 13, figura 13-4. El diccionario de esta versión usa sus cinco columnas: elemento, descripción, composición o tipo, longitud y valores permitidos.
- [[PENDIENTE: edición y páginas del PDF del curso]]
- Archivos del repositorio: `memory/alembic/versions/0001_initial_schema.py`; `memory/alembic/versions/0002_cognitive_fields.py`; `memory/alembic/versions/0003_provenance.py`; `memory/alembic/versions/0004_thinking_graph.py`; `agents/alembic/versions/0001_agent_tables.py`; `agents/alembic/versions/0002_usage_routine.py`; `memory/src/infrastructure/database/models.py`; `memory/src/config.py`; `schemas/mindos_schemas/domain/object_type.py`; `schemas/mindos_schemas/domain/source.py`; `schemas/mindos_schemas/domain/relation_type.py`; `schemas/mindos_schemas/api/v1/memory_dto.py`; `schemas/mindos_schemas/api/v1/thinking_dto.py`; `schemas/mindos_schemas/api/v1/approval_dto.py`; `schemas/mindos_schemas/api/v1/assistant_dto.py`; `schemas/mindos_schemas/api/v1/routine_dto.py`; `comms/src/main.py`; `agents/src/infrastructure/adapters/in_memory_approval_store.py`.

## Uso de IA

| Pregunta | Respuesta |
|---|---|
| ¿Qué herramienta se usó? | Claude (Anthropic) en Claude Code. |
| ¿Para qué? | Generar la estructura y un primer borrador a partir del código y la documentación del repositorio. En la versión 1.0, reescribirlo con el formato que pide la profesora. |
| ¿Qué cambió el equipo? | [[PENDIENTE: qué partes reescribiste, qué estaba mal o faltaba, qué decidiste distinto]] |
| ¿Quién lo revisó? | [[PENDIENTE: responsable]] lo reescribió; [[PENDIENTE: otra persona]] lo revisó. |
| ¿Qué partes son 100 % del equipo? | [[PENDIENTE]] |
