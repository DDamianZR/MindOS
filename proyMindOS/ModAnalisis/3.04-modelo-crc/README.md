# 3.4 Modelo CRC

| Campo | Valor |
|---|---|
| Proyecto | MindOS |
| Equipo | Zero Tokens (Grupo 4BV1, ESCOM-IPN) |
| Disciplina | Modelo de análisis |
| Responsable | Diego Damian Canales Zendreros |
| Revisó | Israel Arguello Ruelas |

## Carátula de versiones

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador asistido con IA a partir del código y del plan. | Diego Canales |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Diego Canales |
| 10/12/2026 | 1.1 | Versión resumida y diagramas con una plantilla común; redacción asistida con IA. | Diego Canales |

## Contenido

Tarjetas CRC (Clase, Responsabilidades, Colaboradores) como en el ejemplo de Ambler. Las sacamos de los sustantivos de CU-01 a CU-05. Cada fila es una tarjeta. Las tres primeras guardan datos; las demás hacen el trabajo. Varias pasaron casi igual al código: Memoria terminó siendo el servicio Memory y ArmadorDeContexto es ContextBuilder.

**Tabla 12. Tarjetas CRC**

| Clase | Responsabilidades | Colaboradores |
|---|---|---|
| ObjetoCognitivo | Saber qué es: nota, tarea, decisión, hecho…; saber cuál es su versión actual; archivarse sin borrarse; restaurarse si se archivó por error. | VersionDelObjeto, Relacion, Fuente |
| VersionDelObjeto | Guardar el texto de cada cambio; recordar cuál era la versión anterior; decir desde cuándo y hasta cuándo valió; guardar qué tan segura es la información. | ObjetoCognitivo, Fuente, Evidencia |
| Relacion | Unir dos objetos; decir qué tipo de unión es (apoya, contradice, viene de…); guardar hasta cuándo fue válida. | ObjetoCognitivo |
| ServicioDeCaptura | Recibir lo que llega por WhatsApp, Telegram, la consola o la CLI; sacar el texto de fotos, PDF y audios; mandar la nota a la memoria; proponer enlaces con notas parecidas; avisar al asistente si la nota era una pregunta. | Memoria, LectorDeArchivos, AsistentePersonal |
| Memoria | Guardar cada nota con su versión y su fuente; revisar si la nota ya estaba guardada; buscar notas por significado; avisar cuando se crea o cambia una nota. | ObjetoCognitivo, VersionDelObjeto, DetectorDeContradicciones |
| DetectorDeContradicciones | Comparar un hecho nuevo con los que se parecen; preguntarle al modelo si los dos pueden ser ciertos; marcar la contradicción con su explicación. | Memoria, Relacion |
| ArmadorDeContexto | Juntar las notas que sirven para una pregunta; ordenarlas por parecido, importancia y fecha; darle a cada nota una cita (n1, n2…). | Memoria, Relacion, AsistentePersonal |
| AsistentePersonal | Contestar lo que pregunta el usuario; citar las notas de donde saca la respuesta; usar herramientas: buscar, guardar, proponer rutinas; deshacer el turno si algo falla. | ArmadorDeContexto, Conversacion, Aprobacion |
| Aprobacion | Pausar una acción delicada hasta que el dueño la revise; ejecutarla si el dueño la aprueba; guardar quién la resolvió y cuándo. | AsistentePersonal, EpisodioDeRazonamiento |

## Declaración de uso de IA

Usamos Claude (Anthropic) en Claude Code como apoyo para redactar los borradores iniciales a partir del código y del plan del proyecto y para sintetizar esta entrega; los diagramas finales de arquitectura, análisis y diseño se modelaron manualmente en StarUML. Los datos (requerimientos, reglas, pruebas y cifras) provienen del código y del repositorio, y el equipo revisó y validó cada artefacto antes de la entrega. Debido a que los cuatro integrantes trabajaron desde la cuenta de Diego en GitHub y Claude Code, la autoría individual de cada artefacto se registra en su carátula de versiones.
