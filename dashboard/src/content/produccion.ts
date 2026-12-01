// Camino a producción: el estado objetivo del despliegue y cuánto falta. A diferencia del
// catálogo de `content/diagrams`, que dibuja lo que el repo hace hoy, aquí se dibuja el plan
// (`plan/07-runway-a-produccion.md` y `plan/06-produccion-despliegue.md`) con su avance.
// Es una página pública: nada de IPs, dominios, puertos internos de la LAN ni secretos.

export type ProductionState = "hecho" | "en_curso" | "pendiente";

export interface ProductionStage {
  id: string;
  title: string;
  state: ProductionState;
  /** Qué demuestra la puerta del stage, en una frase. */
  gate: string;
}

export interface ProductionDiagram {
  slug: string;
  title: string;
  state: ProductionState;
  /** Qué muestra y por qué importa, en 1-2 frases. */
  description: string;
  mermaid: string;
  basedOn: string[];
}

export const PRODUCTION_STAGES: ProductionStage[] = [
  { id: "0", title: "Arranque en el servidor", state: "en_curso", gate: "El stack levanta sano con Docker en el servidor." },
  { id: "1", title: "Knowledge Core", state: "en_curso", gate: "Ingesta, búsqueda y versiones contra Postgres real." },
  { id: "2", title: "Thinking Graph", state: "en_curso", gate: "El razonamiento se reconstruye y se explica." },
  { id: "3", title: "Expuesto y seguro", state: "pendiente", gate: "Solo el 443 abierto, TLS y restore probado." },
  { id: "4", title: "Interfaces", state: "en_curso", gate: "Consola, MCP y PWA, con métricas y alertas." },
  { id: "5", title: "Automatización", state: "pendiente", gate: "Consolidación, resurfacing e investigación en horario." },
  { id: "6", title: "Go-live", state: "pendiente", gate: "Smoke verde, runbook, respaldos y tag de release." },
];

export const PRODUCTION_DIAGRAMS: ProductionDiagram[] = [
  {
    slug: "despliegue-objetivo",
    title: "Despliegue objetivo",
    state: "en_curso",
    description:
      "Muestra el despliegue objetivo: Traefik es el único acceso publicado y el resto de los servicios permanece en la red interna. La consola no guarda datos y llama al Gateway con la sesión; los modelos grandes de investigación quedan en la estación de trabajo.",
    mermaid: `flowchart LR
  usuario["Usuario"]
  subgraph servidor["Servidor"]
    traefik["Traefik<br/>(TLS)"]
    ollama["Ollama<br/>(modelo local)"]
    subgraph red["Red interna"]
      direction TB
      consola["Consola<br/>(Next.js)"]
      gateway["Gateway<br/>(auth)"]
      memory["Memory"]
      agents["Agents"]
      comms["Comms"]
      whatsapp["WhatsApp"]
      mcp["MCP"]
      pg[("PostgreSQL<br/>(pgvector)")]
      redis[("Redis")]
      minio[("MinIO")]
    end
  end
  claude["API de Claude"]
  respaldo[("Copia cifrada")]
  usuario -->|HTTPS| traefik
  traefik --> consola
  traefik --> gateway
  gateway --> memory
  gateway --> agents
  gateway --> comms
  gateway --> mcp
  comms --> whatsapp
  memory --> pg
  agents --> pg
  memory --> redis
  agents --> redis
  comms --> redis
  gateway --> redis
  memory --> minio
  memory -->|embeddings| ollama
  agents -->|modelo local| ollama
  agents -->|HTTPS| claude
  pg -.->|diario| respaldo
  minio -.->|diario| respaldo`,
    basedOn: [
      "infra/docker-compose.yml",
      "plan/06-produccion-despliegue.md",
      "plan/07-runway-a-produccion.md",
      "dashboard/src/lib/api-client.ts",
      "gateway/src/config.py",
      "agents/src/config.py",
      "memory/src/config.py",
    ],
  },
  {
    slug: "ruta-de-una-peticion",
    title: "Ruta de una petición",
    state: "en_curso",
    description:
      "Recorre una pregunta desde la consola hasta el evento done. Memory entra solo cuando Claude pide search_memory, y la conversación se guarda en PostgreSQL aunque el turno falle.",
    mermaid: `sequenceDiagram
  actor Usuario
  participant Traefik
  participant Consola
  participant Gateway
  participant Agents
  participant Claude
  participant Memory
  participant PostgreSQL
  Usuario->>Traefik: Abrir consola
  Traefik->>Consola: HTTPS
  Consola-->>Usuario: Interfaz estática
  Usuario->>Traefik: POST /api/v1/agents/assistant/chat
  Traefik->>Gateway: HTTPS
  Gateway->>Gateway: Validar JWT y cupo
  Gateway->>Agents: Reenviar mensaje
  Agents->>Claude: Pedir turno
  Claude-->>Agents: Pedir search_memory
  Agents->>Memory: POST /api/v1/memory/context
  Memory-->>Agents: Fragmentos citados
  Agents->>Claude: Devolver resultado
  Claude-->>Agents: Texto en streaming
  Agents-->>Gateway: SSE
  Gateway-->>Traefik: SSE
  Traefik-->>Usuario: Evento done
  Agents->>PostgreSQL: Guardar conversación`,
    basedOn: [
      "gateway/src/main.py",
      "gateway/src/config.py",
      "agents/src/api/assistant_router.py",
      "agents/src/infrastructure/adapters/claude_personal_agent.py",
      "agents/src/application/assistant/toolbox.py",
      "agents/src/infrastructure/adapters/http_memory_gateway.py",
      "agents/src/main.py",
      "dashboard/src/lib/assistant-client.ts",
    ],
  },
  {
    slug: "stages-y-puertas",
    title: "Puertas de despliegue",
    state: "en_curso",
    description:
      "Ordena las puertas que hay que cruzar antes de la puesta en producción. La puerta de seguridad es la primera exposición a Internet y exige TLS, un único puerto público y una restauración ya probada.",
    mermaid: `flowchart LR
  s0(["Arranque<br/>stack sano"])
  s1["Knowledge Core<br/>ingesta y búsqueda"]
  s2["Thinking Graph<br/>explicar razonamiento"]
  s3["Puerta de seguridad<br/>TLS y restauración"]
  s4["Interfaces<br/>consola, MCP, PWA"]
  s5["Automatización<br/>tareas en horario"]
  s6(["Go-live<br/>prueba de diez puntos"])
  s0 --> s1
  s1 --> s2
  s2 --> s3
  s3 --> s4
  s4 --> s5
  s5 --> s6`,
    basedOn: ["plan/07-runway-a-produccion.md", "plan/README.md", "plan/06-produccion-despliegue.md"],
  },
  {
    slug: "flujo-de-despliegue",
    title: "Flujo de despliegue",
    state: "pendiente",
    description:
      "Lleva un cambio integrado en main hasta el servidor con deploy.sh, solo si las comprobaciones pasan. Si la migración no termina, el resto no arranca; la prueba de diez puntos pertenece a la puesta en producción y no a cada despliegue.",
    mermaid: `flowchart TB
  ini(["Inicio"]) --> p1["Fusionar en main"]
  p1 --> p2["Comprobar cambios<br/>(ruff, pytest, imágenes)"]
  p2 --> d1{"¿Comprobación correcta?"}
  d1 -->|No| f1(["Fin: sin despliegue"])
  d1 -->|Sí| p3["Ejecutar deploy.sh<br/>(código e imágenes)"]
  p3 --> p4["Migrar esquema<br/>(Alembic)"]
  p4 --> d2{"¿Migración completa?"}
  d2 -->|No| f2(["Fin: sin arranque"])
  d2 -->|Sí| p5["Levantar servicios"]
  p5 --> d3{"¿Servicios sanos?"}
  d3 -->|No| f3(["Fin: reportar falla"])
  d3 -->|Sí| fin(["Fin: en servicio"])`,
    basedOn: [".github/workflows/ci.yml", "plan/06-produccion-despliegue.md", "plan/07-runway-a-produccion.md", "infra/docker-compose.yml"],
  },
  {
    slug: "respaldo-y-restauracion",
    title: "Respaldo y restauración",
    state: "pendiente",
    description:
      "Describe el respaldo diario de PostgreSQL, los adjuntos y el registro de Redis. El volcado se retiene 14 días más una copia mensual, y solo se acepta cuando restore.sh reconstruye datos y adjuntos en un entorno limpio.",
    mermaid: `flowchart TB
  ini(["Inicio"]) --> p1["Programar respaldo"]
  p1 --> p2["Volcar PostgreSQL<br/>(pg_dump)"]
  p2 --> p3["Comprimir volcado"]
  p3 --> p4["Retener 14 días<br/>y 1 mensual"]
  p1 --> p5["Copiar adjuntos"]
  p5 --> p6["Cifrar copia"]
  p6 --> p7["Guardar en disco externo"]
  p1 --> p8["Copiar registro de Redis"]
  p4 --> p9["Restaurar en limpio<br/>(restore.sh)"]
  p7 --> p9
  p8 --> p9
  p9 --> d1{"¿Datos íntegros?"}
  d1 -->|Sí| fin(["Fin: respaldo válido"])
  d1 -->|No| fin2(["Fin: corregir"])`,
    basedOn: ["plan/06-produccion-despliegue.md", "plan/07-runway-a-produccion.md"],
  },
  {
    slug: "superficie-expuesta",
    title: "Superficie expuesta",
    state: "pendiente",
    description:
      "Muestra lo que Internet puede alcanzar: solo Traefik con TLS; la administración queda en la red privada. Sin credencial el Gateway responde 401, una clave de API no puede aprobar, activar ni crear una rutina, y el cupo es de 120 peticiones por minuto.",
    mermaid: `flowchart TB
  internet["Internet"]
  usuario["Usuario"]
  subgraph host["Servidor"]
    traefik["Traefik<br/>(TLS, 443)"]
    admin["Administración"]
    cerrado["Resto cerrado"]
  end
  d1{"¿Credencial?"}
  d2{"¿Acción humana?"}
  r401["Responder 401"]
  r403["Responder 403"]
  servicio["Servicio interno"]
  internet -->|HTTPS| traefik
  internet -.->|bloqueado| admin
  internet -.->|bloqueado| cerrado
  usuario -->|red privada| admin
  traefik --> d1
  d1 -->|ninguna| r401
  d1 -->|JWT| servicio
  d1 -->|clave de API| d2
  d2 -->|Sí| r403
  d2 -->|No| servicio`,
    basedOn: [
      "gateway/src/main.py",
      "gateway/src/config.py",
      "infra/docker-compose.yml",
      "plan/06-produccion-despliegue.md",
    ],
  },
  {
    slug: "secretos-y-configuracion",
    title: "Secretos y configuración",
    state: "pendiente",
    description:
      "Reparte cada valor entre el repositorio, la consola y el archivo .env del servidor, que no entra en git. La consola solo conoce la dirección pública del Gateway, y la clave del servidor MCP es distinta de la clave de servicio.",
    mermaid: `flowchart LR
  subgraph repo["Repositorio"]
    ejemplo["Plantilla .env.example"]
  end
  subgraph consola["Consola"]
    gwurl["NEXT_PUBLIC_GATEWAY_URL"]
  end
  subgraph srv["Archivo .env del servidor"]
    direction TB
    jwt["JWT_SECRET"]
    apikey["MINDOS_API_KEY"]
    mcpkey["MCP_API_KEY"]
    hash["MINDOS_ADMIN_PASSWORD_HASH<br/>(Argon2)"]
    pgpass["POSTGRES_PASSWORD"]
    anth["ANTHROPIC_API_KEY"]
    minioKey["Claves de MinIO"]
    origen["DASHBOARD_URL<br/>(orígenes)"]
  end
  gateway["Gateway"]
  mcp["MCP"]
  pg[("PostgreSQL")]
  agents["Agents"]
  minio[("MinIO")]
  ejemplo -.-> srv
  gwurl -->|HTTPS| gateway
  jwt --> gateway
  apikey --> gateway
  hash --> gateway
  origen --> gateway
  mcpkey --> mcp
  pgpass --> pg
  anth --> agents
  minioKey --> minio`,
    basedOn: [
      ".env.example",
      "gateway/src/config.py",
      "agents/src/config.py",
      "memory/src/config.py",
      "mcp_server/mindos_mcp/config.py",
      "dashboard/src/lib/api-client.ts",
      "dashboard/.env.example",
    ],
  },
  {
    slug: "observabilidad-y-alertas",
    title: "Observabilidad y alertas",
    state: "pendiente",
    description:
      "Reúne métricas, registros y trazas de los servicios en un mismo panel. Los registros comparten el identificador de correlación de la petición, y una alerta avisa al usuario si un servicio cae, falta espacio, crece la cola o falla el LLM.",
    mermaid: `flowchart LR
  subgraph svc["Servicios"]
    direction TB
    gateway["Gateway"]
    memory["Memory"]
    agents["Agents"]
    comms["Comms"]
  end
  prom["Prometheus"]
  loki["Loki"]
  tempo["Tempo"]
  grafana["Grafana"]
  reglas{"¿Regla activa?"}
  aviso["Avisar al usuario"]
  gateway & memory & agents & comms -->|métricas| prom
  gateway & memory & agents & comms -->|registros| loki
  gateway & memory & agents & comms -->|trazas| tempo
  prom --> grafana
  loki --> grafana
  tempo --> grafana
  prom --> reglas
  reglas -->|caído| aviso
  reglas -->|espacio| aviso
  reglas -->|cola| aviso
  reglas -->|LLM| aviso`,
    basedOn: ["plan/06-produccion-despliegue.md", "common/mindos_common", "common/mindos_common/logging.py"],
  },
];
