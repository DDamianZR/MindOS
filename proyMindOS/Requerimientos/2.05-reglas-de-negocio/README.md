# 2.5 Reglas de negocio

| Campo | Valor |
|---|---|
| Proyecto | MindOS |
| Equipo | Zero Tokens (Grupo 4BV1, ESCOM-IPN) |
| Disciplina | Requerimientos |
| Responsable | Aldo Hermilo Zamora Gonzalez |
| Revisó | Diego Damian Canales Zendreros |

## Carátula de versiones

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador asistido con IA a partir del código y del plan. | Aldo Zamora |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Aldo Zamora |
| 10/12/2026 | 1.1 | Versión resumida y diagramas con una plantilla común; redacción asistida con IA. | Diego Canales |

## Contenido

Usamos el Detailed Business Rule Format de Scott Ambler. Para que no ocupara una tabla por regla, juntamos sus campos (identificador, nombre, descripción, ejemplo, fuente y reglas relacionadas) en una sola tabla. La fuente de todas es el plan del proyecto; anotamos la fase. Los valores técnicos (umbrales, tiempos) se quedan en el SRS.

**Tabla 9. Reglas de negocio**

| ID | Regla | Ejemplo | Fuente | Relac. |
|---|---|---|---|---|
| RN-01 | Nada de lo capturado se borra. Cada cambio crea una versión; archivar solo oculta. El asistente no tiene herramienta para borrar ni archivar. | Una nota archivada no sale en la búsqueda normal, pero al restaurarla vuelve con todas sus versiones. | Principio | RN-02, RN-12 |
| RN-02 | Las relaciones se cierran, no se borran. Se les pone fecha de fin y el grafo solo usa las vigentes. | Se retira «respalda» entre dos notas; el historial guarda cuándo empezó y terminó. | F1 | RN-01 |
| RN-03 | Un reenvío casi idéntico no crea una copia suelta. Se enlaza como duplicado o se versiona. Lo archivado no cuenta. | La misma nota reenviada por WhatsApp no aparece dos veces en la búsqueda. | F1 | RN-04 |
| RN-04 | Cada decisión es un hecho aparte, aunque se parezca a una anterior. | «Usar PostgreSQL» registrado dos veces deja dos decisiones con su fecha. | F2 | RN-03 |
| RN-05 | Solo hechos e hipótesis se contradicen. Notas, ideas y decisiones no activan la revisión. | «La entrega es el viernes» (hecho) contra «es el lunes» (hipótesis) sí se revisa. | F2 | RN-06 |
| RN-06 | Una contradicción necesita confirmación del modelo de lenguaje; si no responde o no se entiende, no se marca. | Dos hechos parecidos pero compatibles no se marcan. | F2 | RN-05 |
| RN-07 | Lo sensible espera a una persona. Un paso con capacidad sensible crea una aprobación pendiente. | La meta se detiene hasta que el dueño pulsa Aprobar. | F3 | RN-08 |
| RN-08 | Un servicio no decide por el dueño. Aprobar y crear o activar rutinas exige la sesión del dueño. | Un cliente MCP intenta aprobar con su clave y se rechaza. | F8 | RN-07, RN-09 |
| RN-09 | Lo que propone el asistente no corre solo. Su rutina nace pendiente de activación. | El asistente crea «resumen cada lunes»; no corre hasta que el dueño la activa. | F8 | RN-08, RN-10 |
| RN-10 | Lo que crea el dueño nace activo. | Una rutina hecha en la consola ya tiene su próxima ejecución. | F8 | RN-09 |
| RN-11 | El asistente no guarda por su cuenta. Solo si el dueño lo pide o acepta; lo de la web se cita con título y sitio. | Encuentra un precio en la web y ofrece guardarlo; solo lo guarda si el dueño dice que sí. | F7 | RN-01 |
| RN-12 | Una rutina no se elimina: puede estar pendiente, activa, pausada o archivada. Archivada ya no cambia. | Activar una rutina archivada se rechaza. | F8 | RN-01 |
| RN-13 | Solo corre lo activo y vencido. Una pausada se puede ejecutar a mano una vez; nunca dos ejecuciones a la vez. | A las 9:01 corre la rutina de las 9:00 si está activa. | F8 | RN-14 |
| RN-14 | El horario es un cron de cinco campos en la zona horaria del dueño. | «0 9 * * 1» es lunes a las 9:00; «mañana a las 9» no se acepta. | F8 | RN-13 |
| RN-15 | Un fallo no apaga una rutina. La ejecución queda con error y sigue programada. | Si Claude no responde a las 9:00, la rutina sigue para el lunes siguiente. | F8 | RN-13 |
| RN-16 | Hay una sola persona. No hay registro de cuentas. | Quien tenga la contraseña entra a la única memoria. | Auth | RN-08 |
| RN-17 | El agente no reintenta sin fin: al tercer rechazo del revisor la meta termina. | Tres rechazos cierran la meta con mensaje de error. | F2 | RN-07 |
| RN-18 | Telegram solo conversa con cuentas autorizadas y solo con texto. | Un desconocido recibe su identificador, no al asistente. | Canal | RN-16 |

## Declaración de uso de IA

Usamos Claude (Anthropic) en Claude Code como apoyo para redactar los borradores iniciales a partir del código y del plan del proyecto y para sintetizar esta entrega; los diagramas finales de arquitectura, análisis y diseño se modelaron manualmente en StarUML. Los datos (requerimientos, reglas, pruebas y cifras) provienen del código y del repositorio, y el equipo revisó y validó cada artefacto antes de la entrega. Debido a que los cuatro integrantes trabajaron desde la cuenta de Diego en GitHub y Claude Code, la autoría individual de cada artefacto se registra en su carátula de versiones.
