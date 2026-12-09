# MindOS

MindOS es un sistema de memoria personal con un agente. Cada captura queda como un objeto con tipo, origen y versiones; el agente, con la API de Claude, responde citando esas notas, busca en la web y programa rutinas.

## Servicios

| Servicio | Qué hace |
|---|---|
| [memory](memory/) | Guarda los objetos con tipo, versiones y origen; busca en el grafo, arma el contexto, detecta contradicciones y responde las preguntas cognitivas. También transcribe audio y saca texto de imágenes y PDF. |
| [agents](agents/) | Corre el asistente personal (API de Claude, o modo demostración si no hay clave), el planificador de rutinas y la bandeja de aprobaciones. |
| [gateway](gateway/) | Recibe todas las peticiones de fuera: autentica con clave de API o JWT, limita el ritmo y reenvía cada ruta al servicio interno. |
| [comms](comms/) | Recibe capturas de CLI, REST y WhatsApp y las pasa a Memory. La entrega de respuesta está hecha para WhatsApp. |
| [telegram](telegram/) | Lee el bot por long polling, manda las notas de voz a Memory para transcribirlas y contesta con el asistente a través del Gateway. |
| [whatsapp](whatsapp/) | Puente en Node con Baileys: traduce los mensajes del teléfono al formato de Comms y expone `/health` y `/send`. |
| [mcp_server](mcp_server/) | Publica cinco herramientas MCP (buscar, capturar, contexto, preguntas cognitivas y explicar) y llama a MindOS solo por el Gateway. |

## Entrega del curso

La narrativa de la entrega, el índice de artefactos y cómo revisar el video, el documento y la demo están en [proyMindOS/README.md](proyMindOS/README.md).

## Pruebas y consola

Desde la raíz del repositorio:

```bash
python -m pytest
```

`pyproject.toml` busca pruebas en `schemas`, `common`, `memory`, `agents`, `gateway`, `comms`, `mcp_server`, `telegram` y `scripts`. La marca `integration` deja fuera las que necesitan Ollama, Postgres o Redis. El CI corre `pytest -m "not integration"`.

La consola Next.js está en [dashboard/](dashboard/). Con el stack local en marcha (`python scripts/dev_stack.py`):

```bash
npm --prefix dashboard run dev
```

Abre http://localhost:3000. Sin credenciales propias, el acceso de desarrollo es `admin` / `mindos-dev`. El detalle está en [dashboard/README.md](dashboard/README.md).

## Documentación

[docs/](docs/) guarda lo que no es código de un servicio: el generador y el documento consolidado en [docs/documento-word/](docs/documento-word/), el material de trabajo del equipo en [docs/equipo/](docs/equipo/) y la guía de la demo en [docs/demo/guia-demo.md](docs/demo/guia-demo.md).
