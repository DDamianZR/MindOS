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
      "Dónde vive cada pieza cuando MindOS esté en producción. La consola se sirve desde Vercel y habla con el Gateway del servidor de casa por HTTPS; todo lo demás queda dentro de la red de Docker.",
    mermaid: `flowchart LR
  persona(["Tú<br/>navegador, PWA o Claude Desktop"])
  subgraph vercel["Vercel"]
    consola["Consola Next.js<br/>estática, sin datos"]
  end
  subgraph casa["Servidor de casa · Ubuntu 24/7"]
    traefik["Traefik<br/>TLS en el 443"]
    subgraph red["Red interna de Docker"]
      gateway["Gateway<br/>JWT y API key"]
      memory["Memory"]
      agents["Agents<br/>asistente y rutinas"]
      comms["Comms y WhatsApp"]
      mcp["Servidor MCP"]
      pg[("Postgres + pgvector")]
      redis[("Redis<br/>bus de eventos")]
    end
    ollama["Ollama<br/>embeddings y modelo local"]
  end
  claude["API de Claude"]
  respaldo[("Copia fuera de casa<br/>cifrada")]

  persona -->|"HTTPS"| consola
  persona -->|"HTTPS, con sesión"| traefik
  traefik --> gateway
  gateway --> memory & agents & comms & mcp
  memory & agents --> pg
  memory & agents & comms --> redis
  memory --> ollama
  agents -->|"saliente"| claude
  pg -.->|"cada noche"| respaldo`,
    basedOn: [
      "infra/docker-compose.yml",
      "plan/06-produccion-despliegue.md",
      "plan/07-runway-a-produccion.md",
      "dashboard/src/lib/api-client.ts",
    ],
  },
  {
    slug: "ruta-de-una-peticion",
    title: "Ruta de una petición",
    state: "en_curso",
    description:
      "Qué pasa entre que escribes una pregunta en la consola y llega la respuesta. La consola nunca guarda datos: los pide al Gateway con tu sesión, y el Gateway decide qué servicio la atiende.",
    mermaid: `sequenceDiagram
  autonumber
  actor P as Tú
  participant V as Consola en Vercel
  participant T as Traefik
  participant G as Gateway
  participant A as Agents
  participant M as Memory
  participant C as API de Claude
  P->>V: abre la consola
  V-->>P: interfaz estática
  P->>T: POST /agents/assistant/chat con JWT
  T->>G: reenvía por la red interna
  G->>G: valida sesión, origen y límite de uso
  G->>A: reenvía el mensaje
  A->>M: busca en tu memoria
  M-->>A: notas con sus fuentes
  A->>C: turno con historial y herramientas
  C-->>A: respuesta en streaming
  A-->>P: eventos SSE hasta «done»
  A->>A: guarda conversación y costo en Postgres`,
    basedOn: [
      "gateway/src/main.py",
      "agents/src/api/assistant_router.py",
      "agents/src/infrastructure/adapters/claude_personal_agent.py",
    ],
  },
  {
    slug: "stages-y-puertas",
    title: "Stages y puertas de despliegue",
    state: "en_curso",
    description:
      "El orden del runway. Cada stage termina en una puerta que se comprueba en el servidor real; la 3 es la de seguridad y es la primera vez que algo queda expuesto a internet.",
    mermaid: `flowchart LR
  s0["0 · Arranque<br/>stack sano en el servidor"]:::curso
  s1["1 · Knowledge Core"]:::curso
  s2["2 · Thinking Graph"]:::curso
  s3{{"3 · Puerta de seguridad<br/>TLS, solo 443, restore probado"}}:::pendiente
  s4["4 · Interfaces<br/>consola, MCP, PWA, métricas"]:::curso
  s5["5 · Automatización"]:::pendiente
  s6(["6 · Go-live"]):::pendiente
  s0 --> s1 --> s2 --> s3 --> s4 --> s5 --> s6
  classDef curso fill:#ebe5ff,stroke:#8052ff,color:#17191c
  classDef pendiente fill:#ffffff,stroke:#c9cbd1,color:#5f636e`,
    basedOn: ["plan/07-runway-a-produccion.md", "plan/README.md"],
  },
  {
    slug: "flujo-de-despliegue",
    title: "Flujo de despliegue",
    state: "pendiente",
    description:
      "Cómo llega un cambio de GitHub al servidor sin tirarlo. Si las migraciones o los healthchecks fallan, se vuelve a las imágenes anteriores y el cambio no se queda a medias.",
    mermaid: `flowchart TB
  push["Merge a master"] --> ci["CI en GitHub<br/>ruff, pytest, build de imágenes"]
  ci -->|"verde"| tag["Imágenes etiquetadas<br/>con el commit"]
  tag --> deploy["deploy.sh por SSH<br/>en el servidor"]
  deploy --> pull["docker compose pull"]
  pull --> migrar["Migraciones Alembic<br/>memory y agents"]
  migrar -->|"ok"| subir["compose up -d<br/>servicio a servicio"]
  migrar -->|"falla"| rollback["Vuelve a las imágenes<br/>anteriores"]
  subir --> salud{"¿Healthchecks<br/>verdes?"}
  salud -->|"sí"| smoke["Smoke de 10 puntos"]
  salud -->|"no"| rollback
  push -.->|"la consola"| vercel["Despliegue en Vercel"]`,
    basedOn: [".github/workflows/ci.yml", "plan/06-produccion-despliegue.md", "infra/docker-compose.yml"],
  },
  {
    slug: "respaldo-y-restauracion",
    title: "Respaldo y restauración",
    state: "pendiente",
    description:
      "Lo que impide perder la memoria. Un respaldo solo cuenta cuando se ha restaurado entero en una máquina limpia; esa prueba es requisito de la puerta de seguridad.",
    mermaid: `flowchart LR
  cron["Cron nocturno<br/>en el servidor"] --> dump["pg_dump<br/>de Postgres"]
  cron --> blobs["Copia de blobs<br/>PDF, audio, imágenes"]
  dump & blobs --> cifrar["Comprimir y cifrar"]
  cifrar --> local[("Copia local<br/>7 días")]
  cifrar --> fuera[("Copia fuera de casa<br/>30 días")]
  fuera -.->|"prueba periódica"| limpia["Máquina limpia"]
  limpia --> restore["restore.sh"]
  restore --> check{"¿Arranca y los<br/>datos están íntegros?"}
  check -->|"sí"| ok["Respaldo válido"]
  check -->|"no"| alerta["Alerta y se corrige<br/>antes de exponer nada"]`,
    basedOn: ["plan/06-produccion-despliegue.md", "plan/07-runway-a-produccion.md"],
  },
  {
    slug: "superficie-expuesta",
    title: "Superficie expuesta",
    state: "pendiente",
    description:
      "Qué se puede alcanzar desde fuera. Solo el 443, a través de Traefik y siempre con sesión; el acceso de administración va por una VPN privada y la base de datos nunca sale de la red interna.",
    mermaid: `flowchart TB
  internet(["Internet"])
  vpn(["Tus dispositivos<br/>en la VPN privada"])
  subgraph host["Servidor · firewall UFW"]
    p443["443 abierto<br/>Traefik con TLS"]
    p22["22 solo por la VPN<br/>SSH con llave"]
    cerrado["Todo lo demás cerrado<br/>Postgres, Redis, servicios"]
  end
  internet -->|"HTTPS"| p443
  internet -.->|"bloqueado"| p22
  internet -.->|"bloqueado"| cerrado
  vpn --> p22
  p443 --> auth{"Gateway<br/>¿JWT o API key?"}
  auth -->|"no"| r401["401"]
  auth -->|"API key en acción humana"| r403["403<br/>aprobar, activar, crear rutina"]
  auth -->|"sí"| servicio["Servicio interno"]`,
    basedOn: ["gateway/src/main.py", "infra/docker-compose.yml", "plan/06-produccion-despliegue.md"],
  },
  {
    slug: "secretos-y-configuracion",
    title: "Secretos y configuración",
    state: "pendiente",
    description:
      "Qué valor vive dónde. La consola en Vercel solo sabe la dirección pública del Gateway; las claves y contraseñas viven en el .env del servidor y nunca en el repositorio.",
    mermaid: `flowchart LR
  subgraph repo["Repositorio en GitHub"]
    ejemplo[".env.example<br/>sin valores reales"]
  end
  subgraph v["Vercel"]
    gwurl["NEXT_PUBLIC_GATEWAY_URL<br/>dirección pública del Gateway"]
  end
  subgraph srv[".env del servidor, fuera de git"]
    jwt["JWT_SECRET"]
    apikey["MINDOS_API_KEY"]
    hash["Hash Argon2<br/>de tu contraseña"]
    pgpass["Contraseña de Postgres"]
    anth["ANTHROPIC_API_KEY"]
    origen["DASHBOARD_URL<br/>orígenes permitidos"]
  end
  ejemplo -.->|"plantilla"| srv
  gwurl -->|"el navegador llama"| gateway["Gateway"]
  jwt & apikey & hash & origen --> gateway
  pgpass --> pg[("Postgres")]
  anth --> agents["Agents"]`,
    basedOn: [".env.example", "gateway/src/config.py", "agents/src/config.py", "dashboard/src/lib/api-client.ts"],
  },
  {
    slug: "observabilidad-y-alertas",
    title: "Observabilidad y alertas",
    state: "pendiente",
    description:
      "Cómo te enteras de que algo se cayó antes de notarlo. Cada servicio deja métricas, trazas y logs con el mismo identificador de petición, y una caída o un gasto anormal dispara una alerta.",
    mermaid: `flowchart LR
  subgraph svc["Servicios"]
    s1["Gateway"]
    s2["Memory"]
    s3["Agents"]
  end
  s1 & s2 & s3 -->|"/metrics"| prom["Prometheus"]
  s1 & s2 & s3 -->|"logs JSON con request_id"| loki["Loki"]
  s1 & s2 & s3 -->|"trazas OTel"| tempo["Tempo"]
  prom & loki & tempo --> grafana["Grafana"]
  prom --> reglas{"Reglas de alerta"}
  reglas -->|"servicio caído"| aviso["Aviso a tu teléfono"]
  reglas -->|"respaldo sin correr"| aviso
  reglas -->|"gasto de Claude anormal"| aviso`,
    basedOn: ["plan/06-produccion-despliegue.md", "common/mindos_common"],
  },
];
