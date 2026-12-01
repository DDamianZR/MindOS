# Convenciones de diagramación

Reglas comunes para los diagramas de MindOS: el catálogo de la consola
(`dashboard/src/content/diagrams/`), la página `/produccion` (`dashboard/src/content/produccion.ts`) y
los diagramas PlantUML de `docs/`. El objetivo es que todos se lean como un mismo juego de planos.

## 1. Trazo y acomodo

- Conectores **ortogonales** (ángulo recto). En Mermaid lo resuelve el render de la consola (ELK +
  `curve: linear`); no se agregan directivas `%%{init}%%` por diagrama.
- Sentido de lectura único por diagrama: `TB` para procesos y algoritmos, `LR` para arquitectura,
  flujo de datos y despliegue.
- Un diagrama cabe en una pantalla. Si pasa de ~18 nodos, se divide o se agrupa en subprocesos.
- Se evitan los cruces: el orden en que se declaran los nodos y las aristas define el acomodo (ELK
  respeta el orden del modelo), así que se declaran en el orden de lectura, empezando por `Inicio`.
- **Conectores** en lugar de líneas largas. Cuando varias salidas van al mismo destino lejano (todas
  las fallas a «Revertir turno», los reintentos de vuelta al principio), cada salida termina en un
  conector circular con letra, `x1(("E"))`, y el destino arranca desde otro conector con la misma
  letra, `x0(("E")) --> p9`. Letras: `A`, `B`, … para retornos; `E` para el manejo de error.
- **Carriles (BPMN, swimlane, procesos con actores):** Mermaid no sabe dibujarlos (los subgrafos
  encadenados quedan en escalera). Se escriben en PlantUML con `|Carril|` en
  `docs/diagramas/src/<categoría>/<id>-<slug>.puml`, se renderizan con
  `python docs/modelo-dominio/render.py --src docs/diagramas/src --out dashboard/public/diagrams/catalogo`
  y la entrada del catálogo lleva `plantuml` y `svgs` en lugar de `mermaid`.
- Los subgrafos de Mermaid se usan solo para **contener** (una red, un servidor, una capa), no para
  representar actores que se pasan el trabajo.
- PlantUML incluye siempre el tema común: `!include <ruta relativa>/tema.iuml` (`docs/diagramas/tema.iuml`).
  Sin `title` dentro del diagrama: el título lo pone la página o el documento.

## 2. Símbolos (ISO 5807 para diagramas de flujo)

| Elemento | Mermaid | Uso |
|---|---|---|
| Terminal | `([Inicio])`, `([Fin])` | Exactamente un inicio; uno o más fines con nombre (`([Fin: descartado])`). |
| Proceso | `[Validar token]` | Una acción. |
| Decisión | `{¿Token válido?}` | Pregunta cerrada; salidas `Sí` / `No`. |
| Entrada/salida | `[/Mensaje entrante/]` | Datos que entran o salen del sistema. |
| Subproceso | `[[Ingesta]]` | Proceso que se detalla en otro diagrama. |
| Almacenamiento | `[(PostgreSQL)]` | Base de datos o cola persistente. |
| Entidad externa (DFD) | `[Usuario]` | Fuera del sistema. |

Las salidas de una decisión se etiquetan **`Sí` / `No`**, con mayúscula y acento; si la pregunta
no es binaria, con el valor concreto (`fact`, `hypothesis`, `otro`).

## 3. Redacción

- **Procesos:** verbo en infinitivo + objeto, máximo 5 o 6 palabras. «Guardar versión», no «Se guarda
  la versión» ni «El servicio guarda la nueva versión del nodo».
- **Decisiones:** pregunta corta entre signos: «¿Hay adjunto?».
- **Aristas:** sustantivo o protocolo, en minúscula: `evento`, `HTTPS`, `JWT`, `SQL`. Sin frases.
- **Actores:** «Usuario» para la persona que usa MindOS. Nada de «Tú», «Dueño» o «la persona».
- **Componentes:** por su nombre en el código (`Gateway`, `Memory`, `Agents`, `Comms`). Si hace falta
  la tecnología, va en una segunda línea entre paréntesis: `Gateway<br/>(FastAPI)`. Nunca más de
  dos líneas por nodo.
- **Rutas HTTP:** método y ruta tal cual: `POST /api/v1/memory/ingest`.
- **Sin** claves internas del plan (`F1-T2`, `Stage 3`), etiquetas como «(IA)», emojis, flechas
  tipográficas (`→`) ni separadores decorativos (`·`) dentro del diagrama.

## 4. Abreviaturas admitidas

API, BD, CLI, CRUD, DFD, HTTP(S), JSON, JWT, LLM, MCP, OCR, PWA, REST, SQL, SSE, STT, TLS, UUID.
Cualquier otra se escribe completa. «BD» y no «DB»; «LLM» y no «modelo de IA».

## 5. Textos que acompañan al diagrama

- **Título:** el tipo de diagrama y, si hace falta, el tema: «Diagrama de flujo: turno del asistente».
- **Descripción:** una o dos oraciones en tercera persona, impersonales y en presente. Dicen qué
  muestra el diagrama y el dato que no se ve a simple vista (un umbral, un límite, una excepción).
  Sin «Sirve para…», «Aquí se ve…» ni preguntas retóricas.
