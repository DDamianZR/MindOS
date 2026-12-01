# Modelo de despliegue

> **Borrador generado con IA — pendiente de revisión y reescritura por el equipo.**
> Este archivo es un punto de partida. Antes de entregarlo, la persona responsable lo revisa contra
> el sistema, lo reescribe con sus palabras, completa los `[[PENDIENTE: …]]` y borra este aviso.

| Campo | Valor |
|---|---|
| Proyecto | MindOS |
| Disciplina | Diseño |
| Responsable | Israel |
| Revisó | [[PENDIENTE]] |

## Carátula de versiones

| Versión | Fecha | Autor | Descripción del cambio |
|---|---|---|---|
| 0.1 | [[PENDIENTE: fecha]] | Borrador con IA | Estructura inicial y primer contenido a partir del repositorio. |
| 1.0 | [[PENDIENTE]] | [[PENDIENTE]] | [[PENDIENTE: qué reescribiste, corregiste o agregaste]] |

## Contenido

Hay dos despliegues distintos y no hay que mezclarlos. El de las presentaciones corre en la PC con Windows, sin Docker, solo mientras dura la demo. El objetivo está descrito en `infra/docker-compose.yml`: Traefik publica 80 y 443, y el resto vive en la red `mindos-net`. La página [/produccion](/produccion) dibuja el plan de llegar a ese servidor; el catálogo dibuja lo que el repositorio hace hoy.

Diagramas ya hechos:

- Despliegue UML del compose, volúmenes, navegador y estación: [/diagrams?d=1.7](/diagrams?d=1.7) (`docs/uml/src/estructura/despliegue.puml`).
- Estación de trabajo frente al servidor Ubuntu: [/diagrams?d=6.1](/diagrams?d=6.1).
- Contenedores, memoria máxima y orden de arranque: [/diagrams?d=6.6](/diagrams?d=6.6).
- Plan y avance: [/produccion](/produccion) (`dashboard/src/app/produccion/page.tsx`, datos en `dashboard/src/content/produccion.ts`).

### 1. Despliegue de las presentaciones

Lo levanta `scripts/dev_stack.py`. El docstring del script lo resume: sin Docker, sin PostgreSQL y sin Redis, con datos en memoria y embeddings simulados. El comando sin argumentos arranca cuatro procesos y, si hay token, un quinto:

| Proceso | Módulo | Dónde escucha |
|---|---|---|
| Memory | `memory.src.main:app` | `127.0.0.1:8001` |
| Agents | `agents.src.main:app` | `127.0.0.1:8002` |
| Comms | `comms.src.main:app` | `127.0.0.1:8003` |
| Gateway | `gateway.src.main:app` | `127.0.0.1:8000` |
| Canal de Telegram | `telegram.src.main` | No escucha. Sale a la API de Telegram con long polling (`getUpdates`) |

Telegram solo arranca si `TELEGRAM_BOT_TOKEN` está en el entorno o en el `.env` de la raíz. Si ese proceso se cae, los demás siguen (`scripts/dev_stack.py`).

La consola no entra en ese script. Se levanta con `npm --prefix dashboard run dev` (`next dev` en `dashboard/package.json`). El Gateway espera el origen `http://localhost:3000` (`DASHBOARD_URL`).

En ese arranque Memory queda así (`service_env` del mismo script): `DATABASE_TYPE=in_memory`, `STORAGE_TYPE=in_memory`, `EMBEDDING_PROVIDER=lexical` salvo que el entorno ya traiga otro, `LLM_PROVIDER=mock`, `OCR_PROVIDER=mock`, `STT_PROVIDER=mock`. El cupo del Gateway es el adaptador en memoria. Agents no recibe `AGENTS_STORE`, así que usa el defecto `in_memory` de `agents/src/config.py`. Si `ANTHROPIC_API_KEY` está en el entorno o en el `.env`, el asistente llama a Claude; si no, responde en modo demostración (docstring de `scripts/dev_stack.py` y `resolve_llm_provider` en `agents/src/main.py`).

Comms arranca con `INBOUND_TRANSPORT=http`: como no hay Redis, entrega cada captura (pantalla Capturar, PWA, CLI) directo al pipeline de ingestión de Memory por `POST /api/v1/memory/inbound`, en lugar de publicarla en el bus (`comms/src/infrastructure/adapters/http_inbound_handler.py`). En el despliegue objetivo el transporte vuelve a ser `redis`, el valor por defecto.

WhatsApp, el servidor MCP, Traefik, PostgreSQL y Redis no se levantan.

La memoria que se muestra en clase la carga `scripts/demo_escom.py` contra Memory en el puerto 8001 y Agents en el 8002, no contra el Gateway. Antes de escribir, pide `GET http://localhost:8001/health`. La guía (`docs/demo/guia-demo.md`) dice que tarda 4 o 5 minutos porque, sin Redis, cada escritura espera unos segundos al bus. `publish_event` en `memory/src/main.py` intenta publicar y, si Redis no está, registra una advertencia y sigue. Al terminar el proceso, lo de la memoria se pierde: la guía pide volver a ejecutar `demo_escom.py`.

El plan llama estación de trabajo a una máquina Windows con Ryzen 9 8940HX, y servidor a un Ubuntu con i7-1065G7 y 16 GB (`plan/README.md`, sección 2). La guía de demo está escrita en PowerShell, para esta PC.

[[PENDIENTE: confirma que la PC de la exposición es la estación Ryzen del plan, o describe la máquina real si es otra.]]

[[PENDIENTE: ¿qué cambiarías de esta decisión?]]

### 2. Despliegue objetivo

El archivo que existe es `infra/docker-compose.yml` (nombre de proyecto `mindos`). El plan de la fase 6 todavía habla de crear `infra/docker-compose.prod.yml`; ese archivo no está en el repositorio. Lo que sigue es el compose actual.

Solo Traefik (`traefik:v3.1`) publica puertos al anfitrión: `80:80` y `443:443`. El puerto 80 redirige a HTTPS. El socket de Docker se monta en solo lectura. Sin `MINDOS_ACME_EMAIL` y sin un dominio que Let's Encrypt pueda alcanzar, Traefik sirve su certificado autofirmado (comentario del propio compose). El único router de Traefik es el Gateway, puerto interno 8000, regla `PathPrefix(/)`.

El resto está en la red puente `mindos-net`, sin puerto de anfitrión. Se alcanzan por el nombre del servicio. Ollama no es un contenedor: los servicios lo llaman en `http://host.docker.internal:11434`.

| Servicio del compose | Imagen o Dockerfile | Límite de memoria | Reinicio | Depende de |
|---|---|---|---|---|
| `postgres` | `pgvector/pgvector:pg16` | 2g | `unless-stopped` | — |
| `redis` | `redis:7-alpine`, `appendonly yes` | 512m | `unless-stopped` | — |
| `migrate` | `memory/Dockerfile` | el del servicio | `no` (una vez) | Postgres sano |
| `memory` | `memory/Dockerfile`, puerto 8001 | 768m | `unless-stopped` | Postgres sano, Redis sano, `migrate` terminado bien |
| `migrate-agents` | `agents/Dockerfile` | el del servicio | `no` (una vez) | Postgres sano |
| `agents` | `agents/Dockerfile`, puerto 8002 | 768m | `unless-stopped` | Memory sano, Redis sano, `migrate-agents` terminado bien |
| `comms` | `comms/Dockerfile`, puerto 8003 | 256m | `unless-stopped` | Redis sano |
| `whatsapp` | `whatsapp/Dockerfile`, puerto 8004 | 384m | `unless-stopped` | Comms sano |
| `mcp` | `mcp_server/Dockerfile`, puerto 8005 | 256m | `unless-stopped` | — |
| `gateway` | `gateway/Dockerfile`, puerto 8000 | 256m | `unless-stopped` | Memory, Agents, Comms y MCP sanos, y Redis sano |
| `traefik` | `traefik:v3.1` | 128m | `unless-stopped` | Gateway sano |

Volúmenes con nombre: `postgres_data`, `redis_data`, `storage_data` (adjuntos de Memory en `/data/storage`), `traefik_certs`, `whatsapp_auth`. No hay volumen `minio_data`: el compose fija `STORAGE_TYPE: local_fs`.

La consola no es un servicio de este archivo. `DASHBOARD_URL` sigue en `http://localhost:3000` si no se sobreescribe. [/diagrams?d=3.2](/diagrams?d=3.2) y [/diagrams?d=6.1](/diagrams?d=6.1) la dejan en la estación. La página [/produccion](/produccion), en el diagrama «Despliegue objetivo», la dibuja detrás de Traefik y también dibuja MinIO y una copia cifrada. Ese dibujo es el plan (`dashboard/src/content/produccion.ts` lo dice en el comentario de cabecera), no el compose.

En esa misma página, el stage «Arranque en el servidor» está `en_curso` y la puerta que pide es: el stack levanta sano con Docker en el servidor. «Expuesto y seguro» y «Go-live» están `pendiente`. El plan describe el servidor Ubuntu 24/7, i7-1065G7, 16 GB, sin GPU dedicada (`plan/README.md` y `plan/06-produccion-despliegue.md`). No hay en el repositorio un script que instale ese compose en el servidor ([/diagrams?d=6.5](/diagrams?d=6.5)).

[[PENDIENTE: el día de la entrega, ¿el servidor ya corre este compose o el objetivo sigue solo en el archivo? Si ya corre, anota fecha y qué stage de /produccion quedó en «hecho». No inventes una URL pública.]]

[[PENDIENTE: ¿qué cambiarías de esta decisión?]]

### 3. Diagrama de despliegue

[/diagrams?d=1.7](/diagrams?d=1.7) es el despliegue del compose. [/diagrams?d=6.1](/diagrams?d=6.1) junta estación y servidor. [/diagrams?d=6.6](/diagrams?d=6.6) es el orden entre contenedores. El dibujo de abajo pone los dos nodos uno junto al otro.

```mermaid
flowchart TB
  subgraph pc ["Nodo de presentación: PC Windows, sin Docker, bajo demanda"]
    nav["Navegador"]
    consola["Consola Next.js<br/>localhost:3000"]
    gwL["Gateway<br/>127.0.0.1:8000"]
    memL["Memory<br/>127.0.0.1:8001<br/>adaptadores en memoria"]
    agL["Agents<br/>127.0.0.1:8002"]
    coL["Comms<br/>127.0.0.1:8003"]
    tgL["Canal Telegram<br/>solo si hay token"]
    nav --> consola
    consola -->|HTTP| gwL
    tgL -->|HTTP| gwL
    gwL --> memL
    gwL --> agL
    gwL --> coL
    coL -->|captura por HTTP| memL
    agL --> memL
  end
  tgApi["API de Telegram"]
  claude["API de Claude"]
  tgL -->|getUpdates| tgApi
  agL -.->|si hay credencial| claude

  subgraph servidor ["Nodo objetivo: servidor Ubuntu, infra/docker-compose.yml"]
    ollama["Ollama en el anfitrión<br/>puerto 11434"]
    traefik["Traefik v3.1<br/>80 y 443 publicados"]
    subgraph red ["Red mindos-net, sin puertos de anfitrión"]
      gw["Gateway :8000"]
      mem["Memory :8001"]
      ag["Agents :8002"]
      comms["Comms :8003"]
      wa["WhatsApp :8004"]
      mcp["MCP :8005"]
      pg[("PostgreSQL 16<br/>volumen postgres_data")]
      redis[("Redis 7<br/>volumen redis_data")]
      disco[("Adjuntos<br/>volumen storage_data")]
    end
    traefik --> gw
    gw --> mem
    gw --> ag
    gw --> comms
    gw --> mcp
    gw --> redis
    mem --> pg
    mem --> redis
    mem --> disco
    ag --> pg
    ag --> mem
    comms --> redis
    comms --> wa
    mem --> ollama
    ag --> ollama
  end
  ag -->|HTTPS| claude
  wa --> whatsappExt["WhatsApp"]
```

[[PENDIENTE: ¿qué cambiarías de esta decisión?]]

### 4. Nodos y artefactos

| Nodo | Artefacto | Cómo llega ahí | Persistencia |
|---|---|---|---|
| PC Windows, presentación | Proceso Uvicorn de Memory, Agents, Comms y Gateway | `python scripts/dev_stack.py` | Ninguna. Al cerrar la terminal se pierde. |
| PC Windows, presentación | Proceso del canal Telegram | El mismo comando, si hay `TELEGRAM_BOT_TOKEN` | No guarda la memoria. El offset de long polling vive en el proceso. |
| PC Windows, presentación | Consola Next.js en desarrollo | `npm --prefix dashboard run dev` | No guarda el conocimiento. |
| PC Windows, presentación | Datos de la demo | `python scripts/demo_escom.py`, con el stack ya en marcha | Solo en el proceso de Memory. La guía pide no mezclarlo con `python scripts/dev_stack.py seed`. |
| Servidor Ubuntu, objetivo | Imágenes construidas con el Dockerfile de cada servicio | `infra/docker-compose.yml`, contexto de build en la raíz del monorepo | Contenedor efímero; el dato está en el volumen. |
| Servidor Ubuntu, objetivo | `mindos-postgres` | Imagen `pgvector/pgvector:pg16` | Volumen `postgres_data` |
| Servidor Ubuntu, objetivo | `mindos-redis` | Imagen `redis:7-alpine` | Volumen `redis_data`, AOF activado |
| Servidor Ubuntu, objetivo | `mindos-memory`, `mindos-agents`, `mindos-comms`, `mindos-gateway`, `mindos-mcp`, `mindos-whatsapp` | Dockerfiles del monorepo | Código en la imagen. Adjuntos en `storage_data`. Sesión de WhatsApp en `whatsapp_auth`. |
| Servidor Ubuntu, objetivo | `mindos-migrate` y `mindos-migrate-agents` | La imagen de Memory o de Agents, comando Alembic `upgrade head` | Una ejecución. `restart: "no"`. |
| Servidor Ubuntu, objetivo | `mindos-traefik` | Imagen `traefik:v3.1` | Certificados en `traefik_certs` |
| Anfitrión del servidor | Proceso Ollama | Fuera del compose | Modelos en el anfitrión. El compose no declara volumen de modelos. |
| GitHub Actions | Imágenes con etiqueta `:ci` y el build de la consola | `.github/workflows/ci.yml` | No se publican y no se instalan en el servidor ([/diagrams?d=6.3](/diagrams?d=6.3)). |

[[PENDIENTE: ¿qué cambiarías de esta decisión?]]

### 5. Procedimiento para levantar el sistema antes de presentar

Este es el arranque de la sección 1, el de la PC. Sale de `docs/demo/guia-demo.md` y de `scripts/dev_stack.py`. El directorio de trabajo es la raíz del repositorio. Hace falta Python con las dependencias ya instaladas y Node para la consola. Este borrador no instala nada.

1. Abre una terminal en la raíz. Si el equipo va a entrar con las credenciales de desarrollo que el script imprime, no cargues otro entorno: usuario `admin`, contraseña `mindos-dev` (`DEV_USERNAME` y `DEV_PASSWORD` en `scripts/dev_stack.py`; el propio script avisa que son solo de esta máquina). La guía, en PowerShell, también permite cargar antes `.env.pruebas`. [[PENDIENTE: cuál de las dos cuentas se usa en la exposición, y quién trae el archivo si no es la de desarrollo.]]
2. Levanta el stack:

   ```powershell
   python scripts/dev_stack.py
   ```

   Deja esa terminal abierta. Tiene que verse el Gateway en `http://localhost:8000`. Si no hay token de Telegram, el mensaje dirá que el canal está apagado: la demo de la consola sigue.
3. En otra terminal, en la misma raíz, levanta la consola:

   ```powershell
   npm --prefix dashboard run dev
   ```

   Ábrela en <http://localhost:3000> cuando el proceso lo indique.
4. Con Memory ya respondiendo, en una tercera terminal carga la memoria de la demo:

   ```powershell
   python scripts/demo_escom.py
   ```

   El script sale enseguida si `http://localhost:8001/health` no responde. La guía calcula 4 o 5 minutos. Al final imprime cuántos objetos quedaron. No ejecutes `python scripts/dev_stack.py seed`: son otras notas y la guía pide no mezclarlas con el personaje de la demo.
5. Entra a la consola e inicia sesión. Para la guía en pantalla abre <http://localhost:3000/inicio?guia=1>. El recorrido de qué mostrar está en `docs/demo/guia-demo.md`, sección 3.
6. Si se cierra `dev_stack.py` o se reinician los procesos, la memoria se vacía. Vuelve a ejecutar el paso 4. La consola puede quedarse levantada.
7. Para terminar: Ctrl+C en la terminal del stack y Ctrl+C en la de la consola.

Telegram, solo si la exposición lo va a usar. La guía lo deja como preparación de una sola vez: token de @BotFather en `TELEGRAM_BOT_TOKEN`, un primer mensaje para leer el identificador, ese identificador en `TELEGRAM_ALLOWED_USER_IDS`, y reiniciar `dev_stack.py`. El canal no abre un puerto en la PC.

El compose del servidor no forma parte de este procedimiento. La página [/produccion](/produccion) es la referencia de lo que faltaría para presentar contra ese nodo, y hoy el stage de arranque en el servidor sigue en curso.

[[PENDIENTE: ensaya el procedimiento y anota el tiempo real del paso 4 en esta PC, el orden de ventanas que usan y qué hacer si `demo_escom.py` falla a la mitad. Esa nota es del equipo: el repositorio no trae un tiempo medido en esta máquina.]]

[[PENDIENTE: ¿qué cambiarías de esta decisión?]]

## Referencias

- Bruegge, B. y Dutoit, A. H. *Object-Oriented Software Engineering: Using UML, Patterns, and Java*. Capítulo 6 (descomposición en subsistemas) y capítulo 7 (asignación de subsistemas a procesadores y componentes, el modelo de hardware y software). [[PENDIENTE: edición, año y páginas del PDF del curso]]
- Brown, S. *The C4 model*. Diagrama de despliegue. <https://c4model.com/>.
- Diagramas: [/diagrams?d=1.7](/diagrams?d=1.7), [/diagrams?d=6.1](/diagrams?d=6.1), [/diagrams?d=6.6](/diagrams?d=6.6). Página de plan: [/produccion](/produccion).
- Archivos del repositorio: `scripts/dev_stack.py`, `scripts/demo_escom.py`, `docs/demo/guia-demo.md`, `infra/docker-compose.yml`, `memory/Dockerfile`, `agents/Dockerfile`, `gateway/Dockerfile`, `comms/Dockerfile`, `whatsapp/Dockerfile`, `mcp_server/Dockerfile`, `memory/src/main.py`, `agents/src/config.py`, `agents/src/main.py`, `gateway/src/config.py`, `telegram/src/main.py`, `telegram/src/infrastructure/adapters/telegram_bot_api.py`, `dashboard/package.json`, `dashboard/src/content/produccion.ts`, `dashboard/src/app/produccion/page.tsx`, `dashboard/src/content/diagrams/infraestructura.ts`, `dashboard/src/content/diagrams/uml.ts`, `plan/README.md`, `plan/06-produccion-despliegue.md`, `plan/07-runway-a-produccion.md`, `.github/workflows/ci.yml`.

## Uso de IA

| Pregunta | Respuesta |
|---|---|
| ¿Qué herramienta se usó? | [[PENDIENTE: herramienta y modelo]] |
| ¿Para qué? | Generar la estructura y un primer borrador a partir del código y la documentación del repositorio. |
| ¿Qué cambió el equipo? | [[PENDIENTE: qué partes reescribiste, qué estaba mal o faltaba, qué decidiste distinto]] |
| ¿Quién lo revisó? | [[PENDIENTE: responsable]] lo reescribió; [[PENDIENTE: otra persona]] lo revisó. |
| ¿Qué partes son 100 % del equipo? | [[PENDIENTE]] |
