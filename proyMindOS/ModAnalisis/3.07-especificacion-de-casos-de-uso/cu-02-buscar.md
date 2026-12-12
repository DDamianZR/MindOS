# 3.7.2 CU-02 Buscar conocimiento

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

**Tabla 19. Ficha de CU-02**

| Campo | Valor |
|---|---|
| Actores | Dueño (o asistente externo por MCP); secundario: Ollama |
| Pre / poscondición | Sesión iniciada / la memoria no cambia. |
| Reglas | RN-01 |

### Flujo básico

1. El dueño abre Buscar, escribe una frase, elige cuántos resultados (1 a 20; 5 por omisión) y pulsa Buscar.

2. El sistema busca los objetos más parecidos en significado, sin archivados.

3. Muestra cada resultado con tipo, extracto, coincidencia, confianza, importancia y estado.

4. Debajo muestra el «Contexto para citar» con su etiqueta de cita.

5. El dueño abre un resultado y ve su historial de versiones, su procedencia y sus conexiones.

Alternativas. A1 Sin coincidencias: «No encontré nada con esas palabras.» A2 Frase vacía: la consola pide escribir una. A3 En 5 el dueño abre una conexión y pasa al panel de ese objeto.

Historias de usuario (del backlog, 2.6). HU-09 buscar con una frase por significado, aunque no recuerde el título, y ver la cita de cada resultado; HU-04 ver de dónde salió cada resultado; HU-24 buscar desde un asistente externo por MCP.

**Tabla 20. Pruebas de aceptación de CU-02**

| Prueba | Condición | Pasos | Resultado esperado |
|---|---|---|---|
| PA-02.1 Por significado | Datos de demostración. | Buscar «qué base de datos elegimos» con 5. | Máximo 5 resultados ordenados por coincidencia. |
| PA-02.2 Sin coincidencias | Memoria vacía. | Buscar cualquier frase. | Mensaje de «no encontré», sin error. |
| PA-02.3 Procedencia | Nota capturada por WhatsApp. | Abrirla. | Cada versión muestra autor, fecha y origen «whatsapp». |
| PA-02.4 Archivados | Una nota archivada. | Buscar su título exacto. | No aparece. |

![Figura 6. Interfaz de CU-02: vista Buscar.](../../Implementaci%C3%B3n/manual-de-usuario/capturas/04-buscar.png)

*Figura 6. Interfaz de CU-02: vista Buscar.*

**Tabla 21. Datos de CU-02**

| Dato | Entidad | Regla |
|---|---|---|
| Frase | Consulta | Obligatoria. |
| Resultados | Consulta | 1 a 20 en la consola; 3 si la API no recibe el número. |
| Coincidencia | Resultado | Similitud coseno entre embeddings (0 a 1). |
| Puntaje del contexto | Fragmento | 0.50 similitud + 0.20 importancia + 0.15 recencia + 0.15 confianza; un vecino del grafo vale 0.7 del de su origen. |

## Declaración de uso de IA

Usamos Claude (Anthropic) en Claude Code como apoyo para redactar los borradores iniciales a partir del código y del plan del proyecto y para sintetizar esta entrega; los diagramas finales de arquitectura, análisis y diseño se modelaron manualmente en StarUML. Los datos (requerimientos, reglas, pruebas y cifras) provienen del código y del repositorio, y el equipo revisó y validó cada artefacto antes de la entrega. Debido a que los cuatro integrantes trabajaron desde la cuenta de Diego en GitHub y Claude Code, la autoría individual de cada artefacto se registra en su carátula de versiones.
