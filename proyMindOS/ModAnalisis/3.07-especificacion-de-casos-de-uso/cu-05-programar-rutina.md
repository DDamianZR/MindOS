# 3.7.5 CU-05 Programar una rutina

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

**Tabla 28. Ficha de CU-05**

| Campo | Valor |
|---|---|
| Actores | Dueño; secundarios: planificador de rutinas y API de Claude |
| Pre / poscondición | Sesión iniciada / la rutina existe con su próxima ejecución. |
| Reglas | RN-08 a RN-10, RN-12 a RN-15 |

### Flujo básico

1. El dueño abre Rutinas y pulsa «Nueva rutina».

2. Escribe título, «Qué debe hacer» y elige «Cuándo» (por ejemplo, cada lunes a las 9:00); pulsa Guardar.

3. El sistema valida el horario y la zona horaria.

4. Crea la rutina activa, calcula la próxima ejecución y la describe en español.

5. A la hora, el planificador ejecuta la instrucción como un turno del asistente y guarda el resultado.

Alternativas. A1 La propone el asistente (desde CU-03): nace pendiente; el dueño pulsa Activar y sigue en 4. A2 Horario inválido: «La programación no es válida. Usa cinco campos…». A3 Pausar o archivar: el planificador la salta; archivada ya no corre. A4 Ejecutar ahora: corre una vez en segundo plano. A5 Falla: la ejecución queda con error y la rutina sigue programada.

Historias de usuario (del backlog, 2.6). HU-28 programar una tarea con un horario sencillo y activar, pausar o archivar sin borrar las rutinas, incluidas las que propone el asistente; HU-17 que activar una rutina exija mi sesión.

**Tabla 29. Pruebas de aceptación de CU-05**

| Prueba | Condición | Pasos | Resultado esperado |
|---|---|---|---|
| PA-05.1 Crear | Sesión iniciada. | «Resumen semanal», cada lunes 9:00. | Activa, con próxima ejecución el lunes a las 9:00. |
| PA-05.2 Propuesta | Conversación abierta. | Pedir al asistente un resumen cada lunes y aceptar. | Queda pendiente y no corre hasta Activar. |
| PA-05.3 Horario inválido | Sesión iniciada. | «Personalizado»: «mañana a las 9». | No se crea; mensaje de A2. |
| PA-05.4 Ejecutar ahora | Una activa. | Pulsar «Ejecutar ahora». | Ejecución correcta con su resultado. |

![Figura 9. Interfaz de CU-05: vista Rutinas.](../../Implementaci%C3%B3n/manual-de-usuario/capturas/12-rutinas.png)

*Figura 9. Interfaz de CU-05: vista Rutinas.*

**Tabla 30. Datos de CU-05**

| Dato | Entidad | Regla |
|---|---|---|
| Título / instrucción | Rutina | 1 a 120 / 1 a 4000 caracteres. |
| Horario y zona | Rutina | Cron de cinco campos; zona IANA del navegador por omisión. |
| Estado | Rutina | Pendiente de activación, activa, pausada o archivada. |
| Creada por | Rutina | Dueño o asistente. |
| Ejecución | Ejecución de rutina | En curso, correcta o error; resultado, tokens y costo. |

## Declaración de uso de IA

Usamos Claude (Anthropic) en Claude Code como apoyo para redactar los borradores iniciales a partir del código y del plan del proyecto y para sintetizar esta entrega; los diagramas finales de arquitectura, análisis y diseño se modelaron manualmente en StarUML. Los datos (requerimientos, reglas, pruebas y cifras) provienen del código y del repositorio, y el equipo revisó y validó cada artefacto antes de la entrega. Debido a que los cuatro integrantes trabajaron desde la cuenta de Diego en GitHub y Claude Code, la autoría individual de cada artefacto se registra en su carátula de versiones.
