# 2.1 Visión del producto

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

Usamos el enunciado de visión de Wiegers. Antes de escribirlo hicimos la actividad Design the Product Box para ponernos de acuerdo en qué vendería el producto; abajo dejamos lo que salió de ahí.

**Tabla 2. Enunciado de visión**

| Cláusula | MindOS |
|---|---|
| Para | una persona que quiere conservar lo que piensa, decide y aprende, |
| que | anota sus ideas en varios lugares (consola, WhatsApp, Telegram) y necesita encontrarlas meses después sabiendo de dónde salieron, |
| el producto | MindOS |
| es un | sistema de memoria personal |
| que | guarda cada captura con sus versiones y su origen, avisa cuando dos ideas se contradicen y tiene un asistente que responde citando esa memoria. |
| A diferencia de | una app de notas o un chat con IA, que guardan texto suelto y sin historia, |
| nuestro producto | no borra nada, deja ver lo que se sabía en una fecha y pide permiso antes de una acción sensible. |

**Tabla 3. Caja del producto (Design the Product Box)**

| Cara | Contenido |
|---|---|
| Lema | «Recuerda lo que pensaste, y por qué.» |
| Frente | Captura desde donde ya escribes. Cada cambio crea una versión. Te avisa si una idea nueva choca con otra. Un asistente que cita tus notas. |
| Reverso | Búsqueda por significado, grafo de ideas, línea de tiempo, siete preguntas a tu memoria, rutinas programadas y conexión con otros asistentes por MCP. |
| Advertencias | Es para una sola persona. Lo que el asistente lee para contestar se manda a la API de Claude. WhatsApp funciona con una librería no oficial. |

Alcance. Un solo usuario con contraseña; captura desde consola, línea de comandos, WhatsApp, Telegram y clientes MCP (por WhatsApp también imagen, PDF y audio); conocimiento con tipo, versiones y origen; duplicados y contradicciones; búsqueda por significado; asistente sobre la API de Claude con búsqueda web; rutinas; consola web.

Fuera del alcance. Varias cuentas, borrar conocimiento, canal de correo, conexión con calendario o correo, y la consolidación automática de la memoria (queda para otra versión).

## Declaración de uso de IA

Usamos Claude (Anthropic) en Claude Code como apoyo para redactar los borradores iniciales a partir del código y del plan del proyecto y para sintetizar esta entrega; los diagramas finales de arquitectura, análisis y diseño se modelaron manualmente en StarUML. Los datos (requerimientos, reglas, pruebas y cifras) provienen del código y del repositorio, y el equipo revisó y validó cada artefacto antes de la entrega. Debido a que los cuatro integrantes trabajaron desde la cuenta de Diego en GitHub y Claude Code, la autoría individual de cada artefacto se registra en su carátula de versiones.
