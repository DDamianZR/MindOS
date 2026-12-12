# 3.7.1 CU-01 Capturar conocimiento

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

**Tabla 16. Ficha de CU-01**

| Campo | Valor |
|---|---|
| Actores | Dueño (o asistente externo por MCP); secundarios: WhatsApp y Ollama |
| Pre / poscondición | Sesión iniciada o clave de servicio válida / existe una versión nueva con su origen; nada se borra. |
| Reglas | RN-01, RN-03, RN-05, RN-06 |

### Flujo básico

1. El dueño abre Capturar, escribe una nota y, si quiere, adjunta una imagen, audio o PDF.

2. Pulsa Guardar.

3. El sistema responde «Capturado. Se procesará en segundo plano.»

4. Si hay archivo, extrae su texto (OCR o transcripción) y lo une a la nota.

5. Calcula el embedding y lo compara con lo guardado.

6. Guarda el objeto con su primera versión y su origen.

7. Lo enlaza con las notas parecidas que confirme el modelo.

### Alternativas

A1 WhatsApp. En 1 el dueño manda el mensaje al número enlazado; sigue en 3 con origen WhatsApp.

A2 Casi duplicado. En 5, si la similitud con un objeto activo es ≥ 0.92, se enlaza como duplicado.

A3 Hecho o hipótesis. Después de 6 se compara con los cinco más parecidos de esos tipos y, si el modelo lo confirma, se marca «contradice».

A4 Sin conexión. En 3 la consola guarda la captura en una cola local y la manda al volver la red.

A5 Vacía. En 4, si no queda texto, se descarta.

A6 Sesión vencida. En 3 se muestra «Credenciales inválidas o ausentes» y no se guarda nada.

Historias de usuario (del backlog, 2.6). HU-03 guardar una nota con su tipo y su versión; HU-04 que la captura guarde de dónde vino; HU-07 que un reenvío casi idéntico quede enlazado y no como copia; HU-14 que un hecho o hipótesis que choca con otro quede marcado; HU-18 capturar por consola, CLI o API con el mismo proceso; HU-19 mandar texto, fotos, audios o PDF por WhatsApp; HU-21 que imágenes, PDF y audios se vuelvan texto; HU-24 guardar desde un asistente externo por MCP; HU-25 capturar sin conexión y que la nota espere a la red.

**Tabla 17. Pruebas de aceptación de CU-01**

| Prueba | Condición | Pasos | Resultado esperado |
|---|---|---|---|
| PA-01.1 Captura normal | Sesión iniciada. | Escribir «Idea de prueba» y guardar. | Sale «Capturado (id …)» y la nota aparece en Buscar. |
| PA-01.2 Formulario vacío | Sesión iniciada. | Abrir Capturar sin texto ni archivo. | Guardar está deshabilitado. |
| PA-01.3 PDF | Un PDF con texto. | Adjuntarlo con una nota corta. | El objeto tiene la nota más el texto del PDF; origen «pdf». |
| PA-01.4 Casi idéntico | Existe «Reunión el viernes a las 10». | Capturar «reunión el viernes a las 10». | Queda enlazada como duplicado; no salen dos notas sueltas. |
| PA-01.5 Sin conexión | Red desconectada. | Guardar y reconectar. | «Se sincronizaron 1 captura(s) pendiente(s).» |
| PA-01.6 WhatsApp | Número enlazado. | Mandar un texto. | Aparece en Buscar con origen WhatsApp. |

![Figura 5. Interfaz de CU-01: vista Capturar.](../../Implementaci%C3%B3n/manual-de-usuario/capturas/11-capturar.png)

*Figura 5. Interfaz de CU-01: vista Capturar.*

**Tabla 18. Datos de CU-01**

| Dato | Entidad | Regla |
|---|---|---|
| Título | Versión | Hasta 255 caracteres; por los canales se toman los primeros 80 del texto. |
| Contenido | Versión | Obligatorio: nota más el texto extraído. |
| Tipo | Objeto | Nota por omisión; hecho o hipótesis activan A3. |
| Origen | Fuente | Consola, WhatsApp, CLI, agente, imagen, audio o PDF. |
| Duplicado de | Relación | Solo si la similitud es ≥ 0.92. |

## Declaración de uso de IA

Usamos Claude (Anthropic) en Claude Code como apoyo para redactar los borradores iniciales a partir del código y del plan del proyecto y para sintetizar esta entrega; los diagramas finales de arquitectura, análisis y diseño se modelaron manualmente en StarUML. Los datos (requerimientos, reglas, pruebas y cifras) provienen del código y del repositorio, y el equipo revisó y validó cada artefacto antes de la entrega. Debido a que los cuatro integrantes trabajaron desde la cuenta de Diego en GitHub y Claude Code, la autoría individual de cada artefacto se registra en su carátula de versiones.
