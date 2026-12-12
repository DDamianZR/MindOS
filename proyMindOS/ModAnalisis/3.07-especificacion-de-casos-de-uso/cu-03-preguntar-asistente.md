# 3.7.3 CU-03 Preguntar al asistente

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

**Tabla 22. Ficha de CU-03**

| Campo | Valor |
|---|---|
| Actores | Dueño; secundarios: API de Claude y Telegram |
| Pre / poscondición | Sesión iniciada o cuenta autorizada de Telegram / la conversación queda guardada con sus fuentes. |
| Reglas | RN-09, RN-11 |

### Flujo básico

1. El dueño abre Asistente, escribe una pregunta y la envía.

2. El sistema abre o continúa la conversación y muestra la respuesta mientras se genera.

3. El asistente busca en la memoria («Buscando en tu memoria») y se muestran las fuentes.

4. La respuesta cita las notas por su título entre «».

5. El sistema guarda la conversación y registra el uso del turno.

### Alternativas

A1 Guardar. «Anota esto: …» hace que el asistente use la herramienta de guardar (CU-01).

A2 Web. Si el dato no está y la búsqueda web está activa, cita la página con título y sitio.

A3 Rutina. Si el dueño acepta una propuesta, se crea pendiente de activación (CU-05).

A4 Detener. El turno se corta y se revierte.

A5 Otro mensaje mientras responde. «El asistente todavía está respondiendo el mensaje anterior».

A6 Telegram. El dueño escribe al bot; /nueva abre otra conversación.

A7 Sin clave de Claude. Responde el asistente de demostración.

Historias de usuario (del backlog, 2.6). HU-26 un asistente que busque en mi memoria, responda por partes y cite de qué nota salió cada dato; HU-27 que consulte la web sin presentarlo como recuerdo; HU-20 preguntarle desde Telegram; HU-30 que la conversación sobreviva a un reinicio y pueda empezar otra.

**Tabla 23. Pruebas de aceptación de CU-03**

| Prueba | Condición | Pasos | Resultado esperado |
|---|---|---|---|
| PA-03.1 Con cita | Datos demo y clave de Claude. | «¿Qué decidí sobre la base de datos?» | Cita la decisión entre «» y lista la fuente. |
| PA-03.2 Guardar a pedido | Sesión iniciada. | «Anota esto: comprar el boleto el lunes». | Confirma y la nota aparece en Buscar. |
| PA-03.3 Sin permiso no guarda | Sesión iniciada. | Preguntar sin pedir guardar. | No se crea ningún objeto. |
| PA-03.4 Fuente web | Búsqueda web activa. | Preguntar algo que no está en la memoria. | Cita título y sitio, sin «». |
| PA-03.5 Turno simultáneo | Respuesta en curso. | Mandar otro mensaje. | Sale el aviso de A5. |

![Figura 7. Interfaz de CU-03: vista Asistente.](../../Implementaci%C3%B3n/manual-de-usuario/capturas/10-asistente.png)

*Figura 7. Interfaz de CU-03: vista Asistente.*

**Tabla 24. Datos de CU-03**

| Dato | Entidad | Regla |
|---|---|---|
| Mensaje | Turno | 1 a 50 000 caracteres. |
| Conversación | Conversación | Se crea en el primer turno y se reutiliza. |
| Herramienta | Turno | Una de nueve; máximo 10 rondas por turno. |
| Fuente | Turno | De memoria (id del objeto) o web (dirección). |
| Uso | Registro de uso | Duración, herramientas, tokens y costo. |

## Declaración de uso de IA

Usamos Claude (Anthropic) en Claude Code como apoyo para redactar los borradores iniciales a partir del código y del plan del proyecto y para sintetizar esta entrega; los diagramas finales de arquitectura, análisis y diseño se modelaron manualmente en StarUML. Los datos (requerimientos, reglas, pruebas y cifras) provienen del código y del repositorio, y el equipo revisó y validó cada artefacto antes de la entrega. Debido a que los cuatro integrantes trabajaron desde la cuenta de Diego en GitHub y Claude Code, la autoría individual de cada artefacto se registra en su carátula de versiones.
