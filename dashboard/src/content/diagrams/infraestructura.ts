import type { DiagramCategory } from "./types";

// Lo dibujado es lo que el repo hace hoy. Copias, métricas y un script de
// despliegue se piden en el plan y no están: se dicen en la descripción y no se pintan.
export const infraestructura: DiagramCategory = {
  id: "6",
  slug: "infraestructura",
  title: "Infraestructura y DevOps",
  summary:
    "Dónde corre MindOS en casa, cómo se conectan sus servicios y qué existe para construirlo, vigilarlo y conservar los datos en el propio servidor.",
  diagrams: [
    {
      id: "6.1",
      slug: "diagrama-de-infraestructura",
      title: "Diagrama de infraestructura",
      status: "generated",
      description:
        "Por defecto el Dashboard y, si hay token, el canal de Telegram hablan con el Gateway local de la estación; con el stack el Dashboard entra solo por Traefik. Ningún servicio lee la dirección de Ollama de la estación, así que los modelos grandes no están conectados.",
      mermaid: `flowchart LR
  usuario["Usuario"]
  subgraph estacion ["Estación de trabajo"]
    dash["Dashboard<br/>(Next.js, :3000)"]
    gwL["Gateway local<br/>(127.0.0.1:8000)"]
    tg["Canal Telegram<br/>(si hay token)"]
  end
  subgraph servidor ["Servidor Ubuntu, 16 GB, sin tarjeta gráfica"]
    traefik["Traefik v3.1<br/>(:80 y :443)"]
    net["mindos-net<br/>(servicios internos)"]
    ollama["Ollama<br/>(:11434, qwen3:8b)"]
  end
  claude["API de Claude"]
  wa["WhatsApp"]
  tgApi["API de Telegram"]
  usuario --> dash
  usuario --> tg
  dash -->|HTTP| gwL
  dash -->|HTTPS| traefik
  tg -->|HTTP| gwL
  tg -->|HTTPS| tgApi
  traefik -->|HTTP| net
  net -->|HTTP| ollama
  net -->|HTTPS| claude
  net -->|HTTPS| wa`,
      basedOn: [
        "infra/docker-compose.yml",
        "scripts/dev_stack.py",
        "dashboard/src/lib/api-client.ts",
        "dashboard/.env.example",
        ".env.example",
        "plan/README.md",
        "plan/06-produccion-despliegue.md",
        "agents/src/config.py",
        "agents/src/main.py",
        "telegram/src/main.py",
        "telegram/src/config.py",
      ],
    },
    {
      id: "6.2",
      slug: "diagrama-de-topologia-de-red",
      title: "Diagrama de topología de red",
      status: "generated",
      description:
        "Con el Compose en marcha solo Traefik publica los puertos 80 y 443; el resto se alcanza por nombre dentro de mindos-net. Memory llama a Agents solo si la captura es una pregunta y Agents guarda el chat en PostgreSQL; sin clave el grafo usa Ollama, el asistente queda en demostración y, sin MINDOS_ACME_EMAIL ni dominio público, Traefik sirve su certificado autofirmado.",
      mermaid: `flowchart LR
  cliente["Cliente"]
  traefik["Traefik<br/>(:80 redirige a :443)"]
  subgraph red ["mindos-net, sin puertos publicados"]
    gateway["Gateway<br/>(:8000)"]
    memory["Memory<br/>(:8001)"]
    agents["Agents<br/>(:8002)"]
    comms["Comms<br/>(:8003)"]
    whatsapp["Adaptador WhatsApp<br/>(:8004)"]
    mcp["MCP<br/>(:8005)"]
    postgres[("PostgreSQL<br/>(:5432)")]
    redis[("Redis<br/>(:6379)")]
  end
  ollama["Ollama<br/>(host.docker.internal:11434)"]
  claude["API de Claude"]
  waCloud["WhatsApp"]
  acme["Let's Encrypt"]
  cliente -->|TLS| traefik
  traefik -->|HTTP| gateway
  traefik -.->|certificado| acme
  gateway -->|proxy| memory
  gateway -->|proxy| agents
  gateway -->|proxy| comms
  gateway -->|proxy| mcp
  gateway -->|límite| redis
  mcp -->|HTTP| gateway
  memory -->|SQL| postgres
  memory -->|evento| redis
  memory -->|embedding| ollama
  memory -.->|pregunta| agents
  agents -->|consulta| memory
  agents -->|SQL| postgres
  agents -->|aviso| comms
  agents -->|razonamiento| claude
  agents -.->|razonamiento| ollama
  comms -->|evento| redis
  comms -->|entrega| whatsapp
  whatsapp -->|entrada| comms
  whatsapp -->|salida| waCloud`,
      basedOn: [
        "infra/docker-compose.yml",
        "gateway/src/main.py",
        "gateway/src/config.py",
        "memory/src/main.py",
        "memory/src/application/services/ingestion_pipeline.py",
        "agents/src/config.py",
        "agents/src/main.py",
        "comms/src/main.py",
        "mcp_server/mindos_mcp/config.py",
        "mcp_server/mindos_mcp/main.py",
        ".env.example",
      ],
    },
    {
      id: "6.3",
      slug: "diagrama-de-arquitectura-cloud",
      title: "Diagrama de arquitectura cloud",
      status: "generated",
      description:
        "El conocimiento, la base y los embeddings permanecen en el servidor de casa. Fuera salen la API de Claude y WhatsApp, y Let's Encrypt solo entra con MINDOS_ACME_EMAIL y un dominio público; GitHub Actions no instala nada en el servidor y el modelo C4 se consulta en GitHub Pages.",
      mermaid: `flowchart LR
  usuario["Usuario"]
  subgraph casa ["En casa"]
    dash["Dashboard<br/>(estación, :3000)"]
    server["Servidor<br/>(Compose y Ollama)"]
  end
  subgraph fuera ["Fuera de casa"]
    claude["API de Claude<br/>(claude-sonnet-5-5)"]
    wa["WhatsApp"]
    actions["GitHub Actions<br/>(sin despliegue)"]
    pages["GitHub Pages<br/>(ddamianzr.github.io)"]
    acme["Let's Encrypt"]
  end
  usuario --> dash
  dash -->|HTTPS| server
  usuario -->|HTTPS| pages
  server -->|HTTPS| claude
  server -->|HTTPS| wa
  server -.->|certificado| acme`,
      basedOn: [
        "infra/docker-compose.yml",
        "agents/src/main.py",
        "agents/src/config.py",
        ".env.example",
        ".github/workflows/ci.yml",
        ".github/workflows/c4-pages.yml",
        "docs/c4/README.md",
        "whatsapp/src/app.js",
        "plan/README.md",
      ],
    },
    {
      id: "6.4",
      slug: "diagrama-de-pipeline-ci-cd",
      title: "Diagrama de pipeline CI/CD",
      status: "generated",
      description:
        "En cada push a main o master y en cada pull request se revisa Python sin las pruebas de integración, se prueba WhatsApp y se construye la consola; las imágenes con etiqueta :ci esperan solo a los dos primeros y no se publican. El modelo C4 se publica en GitHub Pages cuando cambia docs/c4 en main, master o docs/c4-context, o por disparo manual.",
      mermaid: `flowchart TB
  ini(["Inicio"]) --> d1{"¿Qué flujo?"}
  d1 -->|código| py["Revisar Python<br/>(3.12, ruff y pytest)"]
  d1 -->|código| wa["Probar WhatsApp<br/>(Node 20)"]
  d1 -->|código| dash["Construir consola<br/>(Node 24)"]
  py --> img["Construir imágenes<br/>(etiqueta :ci)"]
  wa --> img
  img --> cmp["Validar Compose"]
  cmp --> finImg(["Fin: sin publicar"])
  dash --> finDash(["Fin: consola"])
  d1 -->|modelo C4| c4["Construir sitio LikeC4"]
  c4 --> pub["Publicar en Pages"]
  pub --> finC4(["Fin: Pages"])`,
      basedOn: [".github/workflows/ci.yml", ".github/workflows/c4-pages.yml", "docs/c4/README.md"],
    },
    {
      id: "6.5",
      slug: "diagrama-de-ambientes-de-desarrollo",
      title: "Diagrama de ambientes de desarrollo",
      status: "generated",
      description:
        "Sin Docker, Memory, Agents y Gateway escuchan en 127.0.0.1 con datos en memoria, el chat guarda hasta 200 conversaciones y los embeddings son léxicos; Telegram arranca solo si hay token y, si se detiene, el resto sigue. El Compose es el archivo previsto para el servidor Ubuntu y el repositorio no trae un script que lo instale.",
      mermaid: `flowchart LR
  subgraph local ["Sin Docker"]
    dashL["Dashboard<br/>(Next.js, :3000)"]
    tgL["Canal Telegram<br/>(si hay token)"]
    gwL["Gateway<br/>(:8000, límite en memoria)"]
    memL["Memory<br/>(:8001, en memoria)"]
    agL["Agents<br/>(:8002, Claude o demostración)"]
  end
  tgApi["API de Telegram"]
  subgraph dockerEnv ["Compose"]
    stack["Traefik y servicios<br/>(Postgres, Redis; Ollama aparte)"]
  end
  subgraph prod ["Servidor previsto"]
    ubuntu["Ubuntu 24/7<br/>(mismo Compose, sin script)"]
  end
  dashL -->|HTTP| gwL
  tgL -->|HTTP| gwL
  tgL -->|HTTPS| tgApi
  gwL -->|HTTP| memL
  gwL -->|HTTP| agL
  agL -->|HTTP| memL`,
      basedOn: [
        "scripts/dev_stack.py",
        "infra/docker-compose.yml",
        "dashboard/src/lib/api-client.ts",
        "telegram/src/main.py",
        "telegram/src/config.py",
        "telegram/src/infrastructure/adapters/gateway_assistant.py",
        "plan/README.md",
        "plan/06-produccion-despliegue.md",
        "plan/07-runway-a-produccion.md",
      ],
    },
    {
      id: "6.6",
      slug: "diagrama-de-contenedores-y-orquestacion",
      title: "Diagrama de contenedores y orquestación",
      status: "generated",
      description:
        "Cada contenedor es un proceso y la flecha va del requisito al servicio que lo espera; Traefik es el único con puertos y lee el socket de Docker en solo lectura. Agents espera a Redis porque el Compose lo declara, aunque no abre esa conexión, y cada migración usa la imagen de su servicio, corre una vez y no se reinicia.",
      mermaid: `flowchart LR
  pg[("PostgreSQL 16<br/>(2g, postgres_data)")]
  redis[("Redis 7<br/>(512m, appendonly)")]
  mig["Migrar Memory<br/>(alembic, una vez)"]
  migA["Migrar Agents<br/>(alembic, una vez)"]
  memory["Memory<br/>(768m, storage_data)"]
  agents["Agents<br/>(768m)"]
  comms["Comms<br/>(256m)"]
  whatsapp["WhatsApp<br/>(384m, whatsapp_auth)"]
  mcp["MCP<br/>(256m)"]
  gateway["Gateway<br/>(256m)"]
  traefik["Traefik v3.1<br/>(128m, traefik_certs)"]
  pg -->|salud| mig
  pg -->|salud| migA
  pg -->|salud| memory
  redis -->|salud| memory
  mig -->|completo| memory
  memory -->|salud| agents
  redis -->|salud| agents
  migA -->|completo| agents
  redis -->|salud| comms
  comms -->|salud| whatsapp
  memory -->|salud| gateway
  agents -->|salud| gateway
  comms -->|salud| gateway
  mcp -->|salud| gateway
  redis -->|salud| gateway
  gateway -->|salud| traefik`,
      basedOn: [
        "infra/docker-compose.yml",
        "memory/Dockerfile",
        "agents/Dockerfile",
        "gateway/Dockerfile",
        "comms/Dockerfile",
        "whatsapp/Dockerfile",
        "mcp_server/Dockerfile",
      ],
    },
    {
      id: "6.7",
      slug: "diagrama-de-recuperacion-ante-desastres",
      title: "Diagrama de recuperación ante desastres",
      status: "generated",
      description:
        "Al recrear un contenedor, los servicios con unless-stopped vuelven a arrancar y los volúmenes de la máquina conservan la base, incluidas las tablas agent_*, Redis, los archivos, la sesión de WhatsApp y los certificados. Las aprobaciones y el registro de capacidades se pierden con el proceso, las migraciones no se reinician y no hay copias fuera de la máquina.",
      mermaid: `flowchart TB
  ini(["Inicio"]) --> e1[/"Contenedor recreado"/]
  e1 --> p1["Reiniciar servicio<br/>(unless-stopped)"]
  p1 --> d1{"¿En volumen?"}
  d1 -->|Sí| pg[("postgres_data<br/>(conocimiento y agent_*)")]
  d1 -->|Sí| rd[("redis_data<br/>(appendonly)")]
  d1 -->|Sí| st[("storage_data<br/>(archivos)")]
  d1 -->|Sí| wa[("whatsapp_auth<br/>(sesión)")]
  d1 -->|Sí| tls[("traefik_certs")]
  d1 -->|No| ap["Descartar aprobaciones"]
  d1 -->|No| cap["Descartar capacidades"]
  pg --> finD(["Fin: en disco"])
  rd --> finD
  st --> finD
  wa --> finD
  tls --> finD
  ap --> finR(["Fin: perdido"])
  cap --> finR`,
      basedOn: [
        "infra/docker-compose.yml",
        "agents/src/main.py",
        "agents/src/config.py",
        "agents/src/infrastructure/adapters/in_memory_conversation_store.py",
        "agents/src/infrastructure/adapters/in_memory_approval_store.py",
        "agents/src/infrastructure/adapters/pg_conversation_store.py",
        "memory/src/infrastructure/adapters/local_fs_storage.py",
        "memory/src/main.py",
        "plan/06-produccion-despliegue.md",
      ],
    },
    {
      id: "6.8",
      slug: "diagrama-de-observabilidad-y-monitoreo",
      title: "Diagrama de observabilidad y monitoreo",
      status: "generated",
      description:
        "Cada petición recibe un X-Correlation-Id, uno nuevo si falta o no es un UUID, y el proxy lo reenvía al servicio. El registro lo adjunta cuando un servicio escribe, en JSON si MINDOS_ENV es production; no hay métricas ni alertas, y el HEALTHCHECK de la imagen acepta cualquier HTTP 200, así que un cuerpo degraded no marca el contenedor como enfermo.",
      mermaid: `flowchart LR
  pet[/"Petición al Gateway"/]
  mid["Asignar<br/>X-Correlation-Id"]
  fwd["Reenviar al servicio"]
  logs["Adjuntar al registro<br/>(JSON si production)"]
  img["HEALTHCHECK de imagen<br/>(cada 10 s)"]
  gw["GET /health<br/>(Gateway)"]
  proc["GET /health<br/>(proceso vivo)"]
  comp["Comprobación Compose<br/>(cada 5 s)"]
  datos["pg_isready y ping"]
  pet --> mid
  mid --> fwd
  mid --> logs
  img --> gw
  img --> proc
  gw --> proc
  comp --> datos`,
      basedOn: [
        "common/mindos_common/logging.py",
        "common/mindos_common/context.py",
        "gateway/src/main.py",
        "memory/src/main.py",
        "agents/src/main.py",
        "comms/src/main.py",
        "mcp_server/mindos_mcp/server.py",
        "whatsapp/src/app.js",
        "infra/docker-compose.yml",
        "gateway/Dockerfile",
        "memory/Dockerfile",
        "whatsapp/Dockerfile",
      ],
    },
    {
      id: "6.9",
      slug: "diagrama-de-escalabilidad",
      title: "Diagrama de escalabilidad",
      status: "generated",
      description:
        "Hay un proceso por servicio y sin réplicas; los topes son Postgres 2g, Redis 512m, Memory y Agents 768m, WhatsApp 384m, Comms, Gateway y MCP 256m, y Traefik 128m. Una segunda copia choca con los archivos locales, la sesión de WhatsApp y el estado en memoria; las conversaciones del Compose están en Postgres y el límite es de 120 peticiones por minuto y por origen, en Redis.",
      mermaid: `flowchart LR
  host["Una máquina de 16 GB<br/>(un Compose, sin réplicas)"]
  proc["Un proceso por servicio<br/>(uvicorn y node)"]
  topes["Topes del Compose<br/>(2g a 128m)"]
  subgraph techo ["Límite de hoy"]
    ram["Estado en memoria<br/>(aprobaciones y capacidades)"]
    disco["Archivos en local_fs"]
    uno["PostgreSQL sin réplica"]
    wa["Una sesión de WhatsApp"]
  end
  subgraph margen ["Cabe hoy"]
    vertical["Subir un tope"]
    ollama["Ollama en la máquina<br/>(qwen3:8b)"]
    limite["Límite del Gateway<br/>(120 por minuto, por origen)"]
  end
  host --> proc
  proc --> topes
  topes --> ram
  topes --> disco
  topes --> uno
  topes --> wa
  host --> vertical
  host --> ollama
  host --> limite`,
      basedOn: [
        "infra/docker-compose.yml",
        "agents/Dockerfile",
        "gateway/Dockerfile",
        "memory/Dockerfile",
        "comms/Dockerfile",
        "whatsapp/Dockerfile",
        "mcp_server/Dockerfile",
        "mcp_server/mindos_mcp/main.py",
        "agents/src/main.py",
        "agents/src/config.py",
        "agents/src/infrastructure/adapters/in_memory_conversation_store.py",
        "agents/src/infrastructure/adapters/in_memory_approval_store.py",
        "agents/src/infrastructure/adapters/pg_conversation_store.py",
        "memory/src/infrastructure/adapters/local_fs_storage.py",
        "memory/src/main.py",
        "gateway/src/main.py",
        "gateway/src/config.py",
        "plan/README.md",
      ],
    },
  ],
};
