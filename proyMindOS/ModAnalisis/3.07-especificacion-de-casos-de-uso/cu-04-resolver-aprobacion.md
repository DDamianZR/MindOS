# 3.7.4 CU-04 Resolver una aprobación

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

**Tabla 25. Ficha de CU-04**

| Campo | Valor |
|---|---|
| Actores | Dueño; secundario: WhatsApp (aviso) |
| Pre / poscondición | Hay una aprobación pendiente y sesión del dueño / queda aprobada o rechazada y el razonamiento del agente registra la decisión. |
| Reglas | RN-07, RN-08 |

### Flujo básico

1. El dueño abre Aprobaciones; el sistema lista las pendientes (más recientes primero) con acción, fecha y parámetros.

2. El dueño revisa una y pulsa Aprobar.

3. El sistema revisa que la petición venga de la sesión del dueño.

4. Ejecuta la acción con los parámetros guardados.

5. Marca la aprobación como aprobada y agrega el paso al razonamiento del agente; la tarjeta dice «Aprobada».

Alternativas. A1 Rechazar: no se ejecuta y la meta del agente se cierra como rechazada. A2 Bandeja vacía: «No hay nada esperando tu aprobación.» A3 Ya resuelta en otra pestaña: se avisa. A4 Clave de servicio: 403, «Esta acción la tiene que confirmar una persona con su sesión». A5 La acción falla: queda aprobada, pero la meta se cierra como fallida.

Historias de usuario (del backlog, 2.6). HU-22 que una acción sensible espere mi aprobación y pueda ver con qué parámetros, para aprobarla o rechazarla; HU-17 que aprobar exija mi sesión, para que ningún canal apruebe por mí.

**Tabla 26. Pruebas de aceptación de CU-04**

| Prueba | Condición | Pasos | Resultado esperado |
|---|---|---|---|
| PA-04.1 Aprobar | Una pendiente. | Pulsar Aprobar. | «Aprobada» y la acción se ejecutó. |
| PA-04.2 Rechazar | Una pendiente. | Pulsar Rechazar. | «Rechazada» y no se ejecutó nada. |
| PA-04.3 Clave de servicio | Una pendiente. | Resolverla con la clave de un servicio. | 403 con el mensaje de A4. |
| PA-04.4 Vacía | Sin pendientes. | Abrir Aprobaciones. | Mensaje de A2. |

![Figura 8. Interfaz de CU-04: vista Aprobaciones.](../../Implementaci%C3%B3n/manual-de-usuario/capturas/13-aprobaciones.png)

*Figura 8. Interfaz de CU-04: vista Aprobaciones.*

**Tabla 27. Datos de CU-04**

| Dato | Entidad | Regla |
|---|---|---|
| Acción y parámetros | Aprobación | La capacidad sensible detenida y los datos con que se ejecutará. |
| Estado | Aprobación | Pendiente, aprobada o rechazada. |
| Resuelta por | Aprobación | Usuario de la sesión que decidió. |

## Declaración de uso de IA

Usamos Claude (Anthropic) en Claude Code como apoyo para redactar los borradores iniciales a partir del código y del plan del proyecto y para sintetizar esta entrega; los diagramas finales de arquitectura, análisis y diseño se modelaron manualmente en StarUML. Los datos (requerimientos, reglas, pruebas y cifras) provienen del código y del repositorio, y el equipo revisó y validó cada artefacto antes de la entrega. Debido a que los cuatro integrantes trabajaron desde la cuenta de Diego en GitHub y Claude Code, la autoría individual de cada artefacto se registra en su carátula de versiones.
