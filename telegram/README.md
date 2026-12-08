# Canal de Telegram

Permite hablarle a MindOS desde un chat de Telegram. Cada mensaje es una pregunta al asistente,
con las mismas herramientas y fuentes que en la consola: buscar en la memoria, guardar algo
(«guarda que…»), investigar en la web.

Es un servicio aparte de `comms/` y `whatsapp/`. Habla con MindOS como cualquier cliente externo:
por el Gateway y con la API key de servicio, nunca directo con Agents o Memory.

## Cómo funciona

- **Long polling** (`getUpdates`) en lugar de webhook: no abre puertos ni necesita dominio o TLS
  público, así que funciona en una laptop detrás de cualquier red.
- **Una conversación por chat.** Los mensajes de un mismo chat se atienden en orden, uno a la vez,
  porque el historial del asistente es solo-anexar. Si Agents se reinició y olvidó la conversación,
  el canal sigue en una nueva sin avisar.
- **Respuesta completa, no a medias.** Telegram no muestra texto mientras se escribe, así que el
  canal junta el stream SSE del asistente y responde en HTML, partido en mensajes si es largo, con
  las fuentes al final. Mientras tanto muestra «escribiendo…».
- **Canal y autor.** Cada conversación se crea con `channel="telegram"` y el nombre de quien
  escribe, para que la vista **Telegram** de la consola la muestre con su autor.
- **Notas de voz.** El canal descarga la nota (o el audio), la manda a
  `POST /api/v1/memory/transcribe` y Memory la transcribe en la misma máquina con faster-whisper:
  la voz no sale a ningún servicio externo. Antes de responder, el bot repite lo que escuchó
  («🎤 Escuché: …») para que se note si entendió mal. Límite: 10 minutos o 20 MB (lo que deja
  descargar la Bot API).
- **Lista blanca.** Solo las cuentas de `TELEGRAM_ALLOWED_USER_IDS` llegan al asistente. A
  cualquier otra se le contesta solo con su ID, para que la persona dueña pueda autorizarse sin
  buscarlo en otro lado.
- **El token no aparece en los logs:** el logger de httpx se sube a WARNING (registra la URL, que
  lleva el token) y los errores de la Bot API no incluyen la URL.

## Comandos del bot

| Comando | Qué hace |
|---|---|
| `/nueva` | Cierra la conversación; la siguiente pregunta abre otra. |
| `/ayuda`, `/start` | Muestra la bienvenida y los comandos. |

Fotos y documentos reciben un aviso: por ahora el canal entiende texto y notas de voz.

## Configuración

Todo se lee del `.env` de la raíz, compartido con el resto de los servicios.

| Variable | Valor por defecto | Para qué |
|---|---|---|
| `TELEGRAM_BOT_TOKEN` | — | Token de @BotFather. Sin él el canal no arranca. |
| `TELEGRAM_ALLOWED_USER_IDS` | vacío (nadie) | IDs numéricos autorizados, separados por comas. |
| `MINDOS_API_KEY` | — | API key de servicio para el Gateway. |
| `GATEWAY_URL` | `http://localhost:8000` | Dónde está el Gateway. |
| `ASSISTANT_TIMEOUT_SECONDS` | `300` | Cuánto esperar una respuesta (una investigación web puede tardar más de un minuto). |
| `TELEGRAM_POLL_TIMEOUT_SECONDS` | `50` | Espera de cada `getUpdates` antes de volver vacío. |
| `TELEGRAM_API_URL` | `https://api.telegram.org` | Configurable para probar contra una Bot API simulada. |

La transcripción se configura en Memory: `STT_PROVIDER`, `STT_MODEL_SIZE` y `STT_LANGUAGE`.
`scripts/dev_stack.py` usa faster-whisper con el modelo `base` en español si el paquete está
instalado, y el transcriptor simulado si no.

## Arrancar

`python scripts/dev_stack.py` levanta el canal junto con el resto del stack si hay
`TELEGRAM_BOT_TOKEN`; si el canal se cae, lo demás sigue en marcha. Para arrancarlo solo, contra un
stack que ya está corriendo:

```powershell
python scripts/dev_stack.py telegram
```

La preparación del bot (crear el token, autorizar tu cuenta) está paso a paso en
[`docs/demo/guia-demo.md`](../docs/demo/guia-demo.md#telegram).

## Estructura

```
src/
  application/
    ports/        assistant.py, chat_channel.py, transcriber.py
    services/     conversation_service.py (reglas del chat), formatting.py (Markdown → HTML de Telegram)
  infrastructure/
    adapters/     telegram_bot_api.py, gateway_assistant.py, gateway_transcriber.py
  config.py
  main.py         bucle de long polling con reintentos
tests/
```

El servicio de conversación solo conoce los puertos; los adaptadores hablan HTTP con la Bot API y
con el Gateway.

## Pruebas

```powershell
python -m pytest telegram/tests
```

No llaman a Telegram ni al Gateway: usan dobles de los puertos y transportes HTTP simulados.

## Pendiente

- Entregar por Telegram los resultados de las rutinas (un adaptador de salida en `comms`, como el
  de WhatsApp).
- Imagen Docker y servicio en `docker-compose` cuando MindOS viva en un servidor.
