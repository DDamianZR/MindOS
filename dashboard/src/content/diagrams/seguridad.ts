import type { DiagramCategory } from "./types";

export const seguridad: DiagramCategory = {
  id: "7",
  slug: "seguridad",
  title: "Seguridad",
  summary:
    "Credenciales, permisos y recorrido de los datos que el usuario guarda.",
  diagrams: [
    {
      id: "7.1",
      slug: "modelado-de-amenazas",
      title: "Diagrama de modelado de amenazas",
      status: "generated",
      description:
        "Las amenazas con un hecho en el código se agrupan por componente. La clave de servicio autentica el proxy, pero recibe 403 al resolver una aprobación o al crear o activar una rutina.",
      basedOn: [
        "gateway/src/main.py",
        "gateway/src/config.py",
        "gateway/src/application/services/security.py",
        "dashboard/src/lib/auth.tsx",
        "dashboard/public/sw.js",
        "infra/docker-compose.yml",
        "mcp_server/mindos_mcp/auth_middleware.py",
        "agents/src/application/assistant/toolbox.py",
        "agents/src/domain/executor/capability_executor.py",
        "plan/08-asistente-personal-claude.md",
        "agents/src/main.py",
        "agents/src/infrastructure/adapters/claude_personal_agent.py",
        "memory/src/config.py",
      ],
      mermaid: `flowchart LR
  subgraph nav ["Navegador"]
    direction TB
    n1["Suplantar la sesión<br/>(JWT, 24 h)"]
    n2["Divulgar datos locales<br/>(token y capturas)"]
    n3["Servir la cáscara<br/>(sin red)"]
  end
  subgraph borde ["Traefik"]
    direction TB
    t1["Terminar TLS<br/>(público o autofirmado)"]
    t2["Publicar 80 y 443<br/>(80 redirige)"]
    t3["Concentrar los puertos<br/>del host"]
  end
  subgraph gw ["Gateway"]
    direction TB
    g1["Aceptar JWT o clave<br/>(rutas distintas)"]
    g2["Trazar sin diario<br/>(X-Correlation-Id)"]
    g3["Abrir si el límite cae<br/>(120 por minuto)"]
    g4["Elevar con el JWT<br/>(rutas humanas)"]
  end
  subgraph red ["Red interna"]
    direction TB
    r1["Consultar sin credencial<br/>(Memory y Agents)"]
    r2["Guardar sin borrar<br/>(asistente)"]
    r3["Pausar la capacidad<br/>(requires_approval)"]
  end
  subgraph mcp ["MCP"]
    direction TB
    m1["Suplantar el transporte<br/>(stdio o MCP_API_KEY)"]
    m2["Buscar y capturar<br/>(cinco herramientas)"]
  end
  subgraph ext ["Proveedores"]
    direction TB
    e1["Enviar el turno a Claude<br/>(fragmentos y razonamiento)"]
    e2["Enviar texto a Ollama<br/>(embeddings y contradicciones)"]
  end`,
    },
    {
      id: "7.2",
      slug: "limites-de-confianza",
      title: "Diagrama de límites de confianza",
      status: "generated",
      description:
        "Traefik es el único servicio con puertos en el host y solo enruta hacia el Gateway. Dentro de mindos-net, Agents llama a Memory sin credencial y MCP llama al Gateway con la clave de servicio; Claude y Ollama quedan fuera de los contenedores.",
      basedOn: [
        "infra/docker-compose.yml",
        "gateway/src/main.py",
        "gateway/src/config.py",
        "agents/src/infrastructure/adapters/http_memory_gateway.py",
        "agents/src/config.py",
        "mcp_server/mindos_mcp/server.py",
        "mcp_server/mindos_mcp/config.py",
        "memory/src/main.py",
      ],
      mermaid: `flowchart LR
  browser["Navegador"]
  wa["WhatsApp"]
  subgraph publicado ["Publicado"]
    traefik["Traefik<br/>(80, 443, TLS)"]
  end
  subgraph red ["mindos-net"]
    gw["Gateway"]
    mem["Memory"]
    ag["Agents"]
    comms["Comms"]
    wab["Adaptador WhatsApp"]
    mcpn["MCP"]
    pg[("PostgreSQL")]
    rd[("Redis")]
  end
  claude["API de Claude"]
  ollama["Ollama<br/>(en el host)"]
  browser -->|HTTPS| traefik
  traefik -->|HTTP| gw
  gw --> mem
  gw --> ag
  gw --> comms
  gw --> mcpn
  gw -->|límite| rd
  ag -->|HTTP| mem
  ag -->|HTTPS| claude
  ag -->|HTTP| ollama
  mem -->|HTTP| ollama
  mem -->|SQL| pg
  ag -->|SQL| pg
  mem --> rd
  comms --> rd
  wab --> comms
  wab --> wa
  mcpn -->|X-Api-Key| gw`,
    },
    {
      id: "7.3",
      slug: "arbol-de-ataque",
      title: "Árbol de ataque",
      status: "generated",
      description:
        "Cuatro caminos llegan a leer la memoria y basta uno. En HTTP el cliente presenta MCP_API_KEY y, si pasa por el Gateway, también una credencial aceptada allí; Traefik no publica Memory, así que el acceso directo solo existe dentro de mindos-net.",
      basedOn: [
        "gateway/src/main.py",
        "gateway/src/config.py",
        "dashboard/src/lib/auth.tsx",
        "infra/docker-compose.yml",
        "agents/src/infrastructure/adapters/http_memory_gateway.py",
        "mcp_server/mindos_mcp/server.py",
        "mcp_server/mindos_mcp/auth_middleware.py",
        "mcp_server/README.md",
        "mcp_server/mindos_mcp/main.py",
        "mcp_server/mindos_mcp/mindos_client.py",
      ],
      mermaid: `flowchart TB
  meta["Leer la memoria"]
  meta --> jwt["Obtener el JWT<br/>del navegador"]
  meta --> clave["Obtener la clave<br/>de servicio"]
  meta --> red["Entrar a mindos-net<br/>(Memory sin puerto)"]
  meta --> mcpn["Usar el cliente MCP"]
  jwt --> bearer["Presentar Bearer"]
  clave --> apikey["Presentar X-Api-Key"]
  bearer --> proxy["Reenviar la lectura<br/>a Memory"]
  apikey --> proxy
  a0(("A")) --> proxy
  red --> directo["Consultar Memory<br/>sin credencial"]
  mcpn --> stdio["Controlar el proceso<br/>stdio"]
  mcpn --> http["Presentar MCP_API_KEY"]
  stdio --> busca["Llamar mindos_search<br/>o mindos_context"]
  http --> busca
  busca -->|X-Api-Key| a1(("A"))`,
    },
    {
      id: "7.4",
      slug: "autenticacion",
      title: "Diagrama de autenticación",
      status: "generated",
      description:
        "El Gateway emite un JWT HS256 de 24 horas tras verificar la contraseña con Argon2id, o acepta la clave de servicio antes que el Bearer. Un hash vacío nunca coincide, y el límite de 120 peticiones por minuto corre antes de la ruta: si el limitador falla, la petición sigue.",
      basedOn: [
        "gateway/src/main.py",
        "gateway/src/application/services/security.py",
        "gateway/src/config.py",
        "gateway/src/application/ports/rate_limiter.py",
        "dashboard/src/lib/auth.tsx",
        "dashboard/src/lib/api-client.ts",
        "dashboard/src/app/login/page.tsx",
      ],
      mermaid: `sequenceDiagram
  actor Usuario
  participant Dashboard
  participant Gateway
  participant Servicio
  actor Cliente
  Usuario->>Dashboard: usuario y contraseña
  Dashboard->>Gateway: POST /api/v1/auth/login
  Gateway->>Gateway: Contar por origen
  Gateway->>Gateway: Verificar Argon2id
  alt Usuario y hash válidos
    Gateway-->>Dashboard: access_token
    Dashboard->>Dashboard: Guardar mindos_session
  else Credenciales inválidas
    Gateway-->>Dashboard: 401
  end
  Dashboard->>Gateway: Authorization Bearer
  alt JWT con sub
    Gateway->>Servicio: Reenviar petición
    Servicio-->>Dashboard: Respuesta
  else Token inválido
    Gateway-->>Dashboard: 401
  end
  Cliente->>Gateway: X-Api-Key
  alt Clave de servicio
    Gateway->>Servicio: Reenviar como service
    Servicio-->>Cliente: Respuesta
  else Clave inválida
    Gateway-->>Cliente: 401
  end`,
    },
    {
      id: "7.5",
      slug: "autorizacion",
      title: "Diagrama de autorización",
      status: "generated",
      description:
        "GET /health y POST /api/v1/auth/login no piden credencial; si el limitador falla, la petición sigue. La clave de servicio recibe 403 al resolver una aprobación o al crear o activar una rutina, y las herramientas del asistente no pasan por requires_approval.",
      basedOn: [
        "gateway/src/main.py",
        "gateway/src/config.py",
        "agents/src/domain/executor/capability_executor.py",
        "agents/src/api/approvals_router.py",
        "agents/src/application/ports/approval.py",
        "agents/src/application/assistant/toolbox.py",
        "schemas/mindos_schemas/capabilities.py",
        "dashboard/src/app/(dashboard)/approvals/page.tsx",
      ],
      mermaid: `flowchart TB
  ini(["Inicio"]) --> d1{"¿Dentro del límite?<br/>(120 por minuto)"}
  d1 -->|No| f1(["Fin: 429"])
  d1 -->|Sí| d2{"¿Ruta pública?"}
  d2 -->|Sí| f2(["Fin: sin credencial"])
  d2 -->|No| d3{"¿Credencial válida?"}
  d3 -->|No| f3(["Fin: 401"])
  d3 -->|Sí| d4{"¿Ruta humana?"}
  d4 -->|No| p1["Reenviar al servicio"]
  d4 -->|Sí| d5{"¿Identidad service?"}
  d5 -->|Sí| f4(["Fin: 403"])
  d5 -->|No| p1
  p1 --> d6{"¿Ejecuta capacidad?"}
  d6 -->|No| fin(["Fin"])
  d6 -->|Sí| d7{"¿Requiere aprobación?"}
  d7 -->|No| p2["Ejecutar capacidad"]
  d7 -->|Sí| p3["Registrar pending_approval"]
  p3 --> d8{"¿Aprueba el usuario?"}
  d8 -->|Sí| p2
  d8 -->|No| f6(["Fin: rechazada"])
  p2 --> fin`,
    },
    {
      id: "7.6",
      slug: "identidades-y-accesos",
      title: "Diagrama de identidades y accesos (IAM)",
      status: "generated",
      description:
        "Hay una sola cuenta y el JWT lleva sub, iat y exp durante 24 horas. Desde fuera, el Bearer entra al Gateway y MCP_API_KEY sigue hasta MCP; en stdio no hay clave propia y el asistente llama a Memory sin sesión.",
      basedOn: [
        "gateway/src/main.py",
        "gateway/src/config.py",
        "gateway/src/application/services/security.py",
        "dashboard/src/lib/auth.tsx",
        "mcp_server/mindos_mcp/config.py",
        "mcp_server/mindos_mcp/auth_middleware.py",
        "mcp_server/mindos_mcp/server.py",
        "mcp_server/README.md",
        "agents/src/infrastructure/adapters/http_memory_gateway.py",
        "agents/src/config.py",
        "agents/src/main.py",
        "mcp_server/mindos_mcp/main.py",
        "mcp_server/mindos_mcp/mindos_client.py",
      ],
      mermaid: `flowchart LR
  usuario["Usuario<br/>(Argon2id, JWT 24 h)"]
  servicio["Clave de servicio<br/>(identidad service)"]
  cliente["Cliente MCP<br/>(MCP_API_KEY o stdio)"]
  agente["Asistente<br/>(sin sesión)"]
  gw["Gateway"]
  mcpn["MCP"]
  mem["Memory"]
  claude["API de Claude"]
  usuario -->|Bearer| gw
  servicio -->|X-Api-Key| gw
  cliente -->|Bearer| gw
  cliente -->|MCP_API_KEY| mcpn
  cliente -->|stdio| mcpn
  mcpn --> servicio
  agente -->|HTTP| mem
  agente -->|HTTPS| claude`,
    },
    {
      id: "7.7",
      slug: "roles-y-permisos",
      title: "Diagrama de roles y permisos (RBAC)",
      status: "generated",
      description:
        "El JWT y la clave de servicio comparten el proxy, excepto resolver una aprobación y crear o activar una rutina. El cliente MCP y el asistente tienen listas cerradas y ninguno borra; la rutina que crea el asistente queda pendiente de activación.",
      basedOn: [
        "gateway/src/main.py",
        "gateway/src/config.py",
        "mcp_server/mindos_mcp/server.py",
        "agents/src/application/assistant/toolbox.py",
        "agents/src/api/approvals_router.py",
        "dashboard/src/lib/auth.tsx",
        "dashboard/src/app/(dashboard)/approvals/page.tsx",
      ],
      mermaid: `flowchart LR
  anon["Sin credencial"]
  usuario["Usuario con JWT"]
  servicio["Clave de servicio"]
  cliente["Cliente MCP"]
  agente["Asistente"]
  health["GET /health"]
  login["POST /api/v1/auth/login"]
  proxy["Rutas del proxy"]
  humanas["Rutas humanas<br/>(aprobar y rutinas)"]
  salir["Cerrar sesión<br/>(este navegador)"]
  denegado["Rechazar rutas humanas<br/>(403)"]
  lee["mindos_search, mindos_context<br/>mindos_ingest"]
  explica["mindos_ask_cognitive<br/>mindos_explain"]
  memoria["search_memory, save_memory<br/>list_decisions, find_contradictions"]
  traza["recall_past_thinking<br/>explain_knowledge, get_history"]
  rutinas["create_routine, list_routines<br/>(sin borrar ni archivar)"]
  anon --> health
  anon --> login
  usuario --> proxy
  usuario --> humanas
  usuario --> salir
  servicio --> proxy
  servicio --> denegado
  cliente --> lee
  cliente --> explica
  agente --> memoria
  agente --> traza
  agente --> rutinas`,
    },
    {
      id: "7.8",
      slug: "flujo-de-datos-sensibles",
      title: "Diagrama de flujo de datos sensibles",
      status: "generated",
      description:
        "La contraseña solo viaja en el login; el token queda en localStorage, el id de conversación en sessionStorage y, sin red, la captura en IndexedDB o en la caché. Con proveedor anthropic, Claude recibe la pregunta, los fragmentos, las respuestas y el razonamiento; Ollama, en el host, calcula embeddings y contradicciones.",
      basedOn: [
        "gateway/src/application/services/security.py",
        "gateway/src/config.py",
        "dashboard/src/lib/auth.tsx",
        "dashboard/src/lib/offline-queue.ts",
        "dashboard/public/sw.js",
        "dashboard/src/app/(dashboard)/capture/page.tsx",
        "comms/src/main.py",
        "memory/src/application/services/ingestion_pipeline.py",
        "memory/src/main.py",
        "agents/src/infrastructure/adapters/http_memory_gateway.py",
        "agents/src/infrastructure/adapters/claude_personal_agent.py",
        "agents/src/application/assistant/toolbox.py",
        "plan/08-asistente-personal-claude.md",
        "infra/docker-compose.yml",
        "agents/src/infrastructure/adapters/demo_personal_agent.py",
        "memory/src/config.py",
        "memory/src/application/services/contradiction_detector.py",
        "agents/src/main.py",
      ],
      mermaid: `flowchart LR
  usuario["Usuario"]
  env["Entorno<br/>(hash y secretos)"]
  aparato[("Cola local")]
  gw["Gateway"]
  nav["Navegador<br/>(sesión local)"]
  comms["Comms"]
  rd[("Redis")]
  pipe[["Ingesta"]]
  mem["Memory"]
  pg[("PostgreSQL")]
  ollama["Ollama"]
  ag["Agents"]
  d1{"¿Proveedor anthropic?"}
  claude["API de Claude"]
  demo["Buscar en Memory"]
  usuario -->|contraseña| gw
  env --> gw
  gw -->|JWT| nav
  nav -->|Bearer| gw
  usuario -->|contenido| gw
  usuario -->|captura| aparato
  aparato -->|nota| gw
  gw -->|nota| comms
  gw -->|pregunta| ag
  gw -->|lectura| mem
  comms -->|evento| rd
  rd -->|evento| pipe
  pipe --> mem
  mem -->|SQL| pg
  mem -->|texto| ollama
  ag -->|HTTP| mem
  env --> ag
  ag --> d1
  d1 -->|Sí| claude
  d1 -->|No| demo
  demo --> mem`,
    },
  ],
};
