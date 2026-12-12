# Backlog del producto y tablero de requerimientos

> **Borrador generado con IA — pendiente de revisión y reescritura por el equipo.**
> Este archivo es un punto de partida. Antes de entregarlo, la persona responsable lo revisa contra
> el sistema, lo reescribe con sus palabras, completa los `[[PENDIENTE: …]]` y borra este aviso.

| Campo | Valor |
|---|---|
| Proyecto | MindOS |
| Disciplina | Requerimientos |
| Responsable | Aldo |
| Revisó | [[PENDIENTE]] |

## Carátula de versiones

> **Eq Zero Tokens · MindOS**  
> **Documento:** 2.6 Backlog y tablero de requerimientos  
> **Historial de revisiones**
>
> 🟦 **A3 · Aldo Zamora** (aportación 3 de 4): Backlog, características de alto nivel y algoritmos

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Aldo Zamora (con IA) |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Aldo Zamora (con IA) |

## Contenido

Cada unidad de trabajo (UT) es una historia de usuario. La prioridad es MoSCoW (Must, Should, Could, Won't) y la iteración es la fase del plan donde se hizo: F0 fundaciones, F1 núcleo, F2 razonamiento, F3 canales y acceso, F4 consola y MCP, F5 automatización, F6 producción, F7 asistente, F8 agente y rutinas, F9 estadísticas. El backlog vive en el tablero del repositorio; aquí está su estado al 10/12/2026.

<!-- word-table: caption=Backlog del producto; widths=1.6,9.7,1.8,1.2,2.1 -->
| UT | Historia de usuario | Prioridad | Iter. | Estado |
|---|---|---|---|---|
| HU-01 | Como dueño, quiero que cada objeto tenga un id ordenado en el tiempo, para reconstruir lo que capturé. | Must | F0 | Hecho |
| HU-02 | Como dueño, quiero que cada cambio deje un evento, para saber qué cambió y cuándo. | Must | F0 | Hecho |
| HU-03 | Como dueño, quiero guardar notas, ideas, hechos o hipótesis con versión, confianza e importancia. (CU-01) | Must | F1 | Hecho |
| HU-04 | Como dueño, quiero que cada captura guarde de dónde vino. (CU-01) | Must | F1 | Hecho |
| HU-05 | Como dueño, quiero ver cómo estaba mi conocimiento en una fecha. | Must | F1 | Hecho |
| HU-06 | Como dueño, quiero archivar sin borrar y poder restaurar. | Must | F1 | Hecho |
| HU-07 | Como dueño, quiero que un reenvío casi idéntico quede enlazado y no como copia. (CU-01) | Must | F1 | Hecho |
| HU-08 | Como dueño, quiero relacionar notas con un tipo de relación, para recorrer el grafo. | Must | F1 | Hecho |
| HU-09 | Como dueño, quiero buscar por significado y ver la cita de cada resultado. (CU-02) | Must | F1 | Hecho |
| HU-10 | Como dueño, quiero que cada corrida del agente deje su razonamiento. | Must | F2 | Hecho |
| HU-11 | Como dueño, quiero ver cómo se llegó a una conclusión hasta sus fuentes. | Must | F2 | Hecho |
| HU-12 | Como dueño, quiero hacer las siete preguntas a mi memoria sin armar consultas a mano. | Must | F2 | Hecho |
| HU-13 | Como dueño, quiero ver qué tipos de cosas capturo cada mes. | Could | F2 | Hecho |
| HU-14 | Como dueño, quiero que un hecho o hipótesis nuevo se marque si choca con otro. (CU-01) | Must | F2 | Hecho |
| HU-15 | Como dueño, quiero registrar decisiones con su porqué y evidencias. | Must | F2 | Hecho |
| HU-16 | Como dueño, quiero entrar con contraseña y que nadie use la API sin credencial. | Must | F3 | Hecho |
| HU-17 | Como dueño, quiero que aprobar y activar rutinas exija mi sesión. | Must | F3 | Hecho |
| HU-18 | Como dueño, quiero capturar por consola, CLI o API con el mismo proceso. (CU-01) | Must | F3 | Hecho |
| HU-19 | Como dueño, quiero mandar texto, fotos, audios o PDF por WhatsApp. (CU-01) | Should | F3 | Hecho |
| HU-20 | Como dueño, quiero hablar con el asistente por Telegram. (CU-03) | Should | F3 | Hecho |
| HU-21 | Como dueño, quiero que imágenes, PDF y audios se vuelvan texto. | Should | F3 | Hecho |
| HU-22 | Como dueño, quiero que una acción sensible espere mi aprobación. (CU-04) | Must | F3 | Hecho |
| HU-23 | Como dueño, quiero ver grafo, línea de tiempo, contradicciones y aprobaciones en la consola. | Must | F4 | Hecho |
| HU-24 | Como asistente externo, quiero buscar, guardar y preguntar por MCP. | Should | F4 | Hecho |
| HU-25 | Como dueño, quiero instalar la consola en el teléfono y capturar sin conexión. | Could | F4 | En revisión |
| HU-26 | Como dueño, quiero un asistente que busque en mi memoria y cite títulos. (CU-03) | Must | F7 | Hecho |
| HU-27 | Como dueño, quiero que el asistente consulte la web sin presentarlo como recuerdo. (CU-03) | Should | F8 | Hecho |
| HU-28 | Como dueño, quiero activar, pausar o archivar las rutinas que propone el asistente. (CU-05) | Must | F8 | Hecho |
| HU-29 | Como dueño, quiero ver cuánta memoria hay y cuánto cuesta el asistente. | Should | F9 | Hecho |
| HU-30 | Como dueño, quiero que conversaciones y rutinas sobrevivan a un reinicio. | Should | F9 | Hecho |
| HU-31 | Como dueño, quiero conectar calendario o correo con aprobación. | Won't | F8 | Por hacer |
| HU-32 | Como operador, quiero decidir qué pasa con eventos que nadie consume. | Could | F8 | Por hacer |
| HU-33 | Como dueño, quiero que el sistema resuma y enlace lo guardado. | Could | F5 | Por hacer |
| HU-34 | Como dueño, quiero un resumen con ideas olvidadas que vuelven a importar. | Could | F5 | Por hacer |
| HU-35 | Como dueño, quiero pedir «investiga X» y guardar el hallazgo con evidencias. | Could | F5 | Por hacer |
| HU-36 | Como dueño, quiero promover una hipótesis a hecho con mi confirmación. | Could | F5 | Por hacer |
| HU-37 | Como operador, quiero un reporte de la calidad del razonamiento. | Won't | F5 | Por hacer |
| HU-38 | Como operador, quiero levantar todo con Docker y ver la salud en verde. | Should | F6 | En revisión |
| HU-39 | Como operador, quiero que desde fuera solo se alcance el proxy HTTPS. | Should | F6 | En revisión |
| HU-40 | Como operador, quiero respaldo automático y restauración probada. | Should | F6 | En revisión |
| HU-41 | Como operador, quiero métricas y alertas si cae un servicio. | Could | F6 | En revisión |
| HU-42 | Como equipo, quiero la integración continua en verde en cada push. | Should | F6 | En revisión |

<!-- word-table: caption=Tablero de requerimientos al 10/12/2026; widths=4.2,2.0,4.6,5.6 -->
| Por hacer | En curso | En revisión | Hecho |
|---|---|---|---|
| HU-31 a HU-37 | — | HU-25 y HU-38 a HU-42: el código está, falta probarlo en el servidor de la demo o en la CI remota. | HU-01 a HU-24 y HU-26 a HU-30 |

## Referencias

- El formato de historia («Como… quiero… para…») y la prioridad MoSCoW son los que pide este artefacto. El estado sale de las casillas del plan, no de una herramienta de gestión.
- Archivos del repositorio en los que se basa: `plan/README.md`, `plan/00-fundaciones.md`, `plan/01-knowledge-core.md`, `plan/02-thinking-graph.md`, `plan/03-gateway-comunicacion.md`, `plan/04-interfaces.md`, `plan/05-automatizacion.md`, `plan/06-produccion-despliegue.md`, `plan/07-runway-a-produccion.md`, `plan/08-asistente-personal-claude.md`, `plan/09-agente-y-consola.md`, `memory/src/application/services/cognitive_queries.py`.

## Uso de IA

| Pregunta | Respuesta |
|---|---|
| ¿Qué herramienta se usó? | Claude (Anthropic) en Claude Code. |
| ¿Para qué? | Generar la estructura y un primer borrador a partir del código y la documentación del repositorio. En la versión 1.0, reescribirlo con el formato que pide la profesora. |
| ¿Qué cambió el equipo? | [[PENDIENTE: qué partes reescribiste, qué estaba mal o faltaba, qué decidiste distinto]] |
| ¿Quién lo revisó? | [[PENDIENTE: responsable]] lo reescribió; [[PENDIENTE: otra persona]] lo revisó. |
| ¿Qué partes son 100 % del equipo? | [[PENDIENTE]] |
