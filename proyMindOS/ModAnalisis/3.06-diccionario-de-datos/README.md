# 3.6 Diccionario de datos

| Campo | Valor |
|---|---|
| Proyecto | MindOS |
| Equipo | Zero Tokens (Grupo 4BV1, ESCOM-IPN) |
| Disciplina | Modelo de análisis |
| Responsable | Aldo Hermilo Zamora Gonzalez y Jennifer Rueda Manzano |
| Revisó | Diego Damian Canales Zendreros |

## Carátula de versiones

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador asistido con IA a partir del código y del plan. | Aldo Zamora y Jennifer Rueda |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Aldo Zamora y Jennifer Rueda |
| 10/12/2026 | 1.1 | Versión resumida y diagramas con una plantilla común; redacción asistida con IA. | Diego Canales |

## Contenido

Seguimos el formato de Wiegers y Beatty (cap. 13, fig. 13-4). Es la versión 1: describe los datos como los ve el dueño, no las columnas de la base. Notación: = se compone de, + y, { } repetición (mín:máx), ( ) opcional, [ | ] una opción.

### Estructuras de datos

**Tabla 13. Estructuras de datos**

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

**Tabla 14. Elementos de datos**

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

## Declaración de uso de IA

Usamos Claude (Anthropic) en Claude Code como apoyo para redactar los borradores iniciales a partir del código y del plan del proyecto y para sintetizar esta entrega; los diagramas finales de arquitectura, análisis y diseño se modelaron manualmente en StarUML. Los datos (requerimientos, reglas, pruebas y cifras) provienen del código y del repositorio, y el equipo revisó y validó cada artefacto antes de la entrega. Debido a que los cuatro integrantes trabajaron desde la cuenta de Diego en GitHub y Claude Code, la autoría individual de cada artefacto se registra en su carátula de versiones.
