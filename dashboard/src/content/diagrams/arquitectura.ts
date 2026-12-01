import type { DiagramCategory } from "./types";

export const arquitectura: DiagramCategory = {
  id: "3",
  slug: "arquitectura",
  title: "Arquitectura de software",
  summary:
    "Corte de MindOS en servicios, almacenes y sistemas externos, y las llamadas que hay entre ellos.",
  diagrams: [
    {
      id: "3.1",
      slug: "modelo-c4-contexto",
      title: "Modelo C4 - Contexto",
      status: "generated",
      description:
        "Muestra MindOS como un solo sistema, el usuario y los sistemas externos que el código llama hoy: WhatsApp, la API de Claude, Ollama y los clientes MCP. El modelo interactivo de contexto y contenedores está publicado en https://ddamianzr.github.io/MindOS/.",
      basedOn: [
        "docs/c4/mindos.c4",
        "docs/c4/views.c4",
        "plan/README.md",
        "plan/08-asistente-personal-claude.md",
        "agents/src/main.py",
        "whatsapp/src/index.js",
        "memory/src/main.py",
      ],
      mermaid: `C4Context
Person(usuario, "Usuario", "Captura, consulta y explora su memoria.")
System(mindos, "MindOS", "Versiona el conocimiento y conserva lo archivado.")
System_Ext(whatsapp, "WhatsApp", "Notas, fotos, audios y documentos.")
System_Ext(claude, "API de Claude", "Asistente y razonamiento del grafo.")
System_Ext(ollama, "Ollama", "Embeddings y modelo local.")
System_Ext(asistentes, "Asistentes externos", "Clientes MCP. Memoria de largo plazo.")
Rel(usuario, mindos, "Captura y consulta", "Dashboard y REST")
Rel(usuario, whatsapp, "Envía notas y archivos")
Rel(whatsapp, mindos, "Entrega mensajes")
Rel(asistentes, mindos, "Busca y captura", "MCP")
Rel(mindos, claude, "Pide respuestas", "HTTPS")
Rel(mindos, ollama, "Pide embeddings y modelo", "HTTP")`,
    },
    {
      id: "3.2",
      slug: "modelo-c4-contenedores",
      title: "Modelo C4 - Contenedores",
      status: "generated",
      description:
        "Abre MindOS en servicios, almacenes y llamadas reales del código. Solo Traefik publica 80 y 443, el Dashboard queda fuera del compose, los adjuntos van al disco (MinIO sigue en el código) y el Gateway cuenta hasta 120 peticiones por minuto en Redis.",
      basedOn: [
        "docs/c4/mindos.c4",
        "infra/docker-compose.yml",
        "gateway/src/config.py",
        "gateway/src/main.py",
        "whatsapp/src/comms_client.js",
        "agents/src/config.py",
        "agents/src/main.py",
        "memory/src/config.py",
        "comms/src/config.py",
      ],
      mermaid: `C4Container
Person(usuario, "Usuario", "Usa el Dashboard y WhatsApp.")
System_Ext(whatsapp, "WhatsApp", "Mensajería.")
System_Ext(claude, "API de Claude", "Modelo claude-sonnet-5-5.")
System_Ext(ollama, "Ollama", "Host. Puerto 11434.")
System_Ext(asistentes, "Asistentes externos", "Clientes MCP.")
Container_Boundary(sistema, "MindOS") {
  Container(traefik, "Traefik", "v3.1", "Puerta publicada. Puertos 80 y 443.")
  Container(gateway, "Gateway", "FastAPI, 8000", "Autenticación, límite y proxy.")
  Container(dashboard, "Dashboard", "Next.js, 3000", "Fuera del compose.")
  Container(memory, "Memory", "FastAPI, 8001", "Conocimiento versionado y búsqueda.")
  Container(agents, "Agents", "FastAPI, 8002", "Asistente y grafo de agentes.")
  Container(comms, "Comms", "FastAPI, 8003", "Entrada y salida de mensajes.")
  Container(puente, "Adaptador WhatsApp", "Node.js y Baileys, 8004", "Normaliza lo recibido.")
  Container(mcp, "Servidor MCP", "Python, 8005", "Herramientas para asistentes.")
  ContainerQueue(redis, "Redis", "7, puerto 6379", "Streams y límite del Gateway.")
  ContainerDb(postgres, "PostgreSQL", "16 y pgvector, 5432", "Nodos, versiones, vectores y estado del asistente.")
  ContainerDb(blobs, "Adjuntos", "Disco local", "Archivos originales.")
}
Rel(usuario, dashboard, "Usa")
Rel(usuario, traefik, "Entra", "HTTPS")
Rel(dashboard, gateway, "Llama a la API", "JSON y SSE")
Rel(traefik, gateway, "Enruta", "TLS")
Rel(asistentes, mcp, "Invoca herramientas", "MCP")
Rel(mcp, gateway, "Pasa por la API", "clave de API")
Rel(whatsapp, puente, "Entrega mensajes", "Baileys")
Rel(puente, comms, "Entrega la captura", "POST /api/v1/comms/inbound")
Rel(gateway, memory, "Reenvía memory, thinking y cognitive")
Rel(gateway, agents, "Reenvía agents y approvals")
Rel(gateway, comms, "Reenvía comms")
Rel(gateway, mcp, "Reenvía mcp")
Rel(gateway, redis, "Cuenta peticiones")
Rel(comms, redis, "Publica eventos", "Redis Streams")
Rel(memory, redis, "Publica y consume", "Redis Streams")
Rel(memory, postgres, "Lee y escribe", "SQL")
Rel(memory, blobs, "Guarda archivos")
Rel(memory, ollama, "Embeddings y clasificación", "HTTP")
Rel(memory, agents, "Pregunta", "POST /api/v1/agents/execute")
Rel(agents, memory, "Contexto y trazas", "HTTP")
Rel(agents, postgres, "Persiste el asistente", "SQL")
Rel(agents, claude, "Razonamiento", "HTTPS")
Rel(agents, ollama, "Modelo local", "HTTP")
Rel(agents, comms, "Avisa al canal", "POST /api/v1/comms/outbound")
Rel(comms, puente, "Envía la respuesta", "POST /send")`,
    },
    {
      id: "3.3",
      slug: "modelo-c4-componentes",
      title: "Modelo C4 - Componentes",
      status: "existing",
      description:
        "Muestra el interior de Memory: rutas, pipeline de captura, búsqueda y almacenes. Es el único diagrama de componentes C4 del repositorio.",
      basedOn: ["docs/uml/src/estructura/c4-componentes-memory.puml"],
      svgs: [
        {
          src: "/diagrams/uml/estructura/c4-componentes-memory.svg",
          caption: "Componentes del servicio de memoria.",
        },
      ],
    },
    {
      id: "3.4",
      slug: "modelo-c4-codigo",
      title: "Modelo C4 - Código",
      status: "existing",
      description:
        "Reúne las clases de cada servicio, de los paquetes compartidos y del Dashboard, extraídas del código fuente.",
      basedOn: [
        "docs/uml/generated/python/classes_agents.puml",
        "docs/uml/generated/python/classes_common.puml",
        "docs/uml/generated/python/classes_comms.puml",
        "docs/uml/generated/python/classes_gateway.puml",
        "docs/uml/generated/python/classes_mcp_server.puml",
        "docs/uml/generated/python/classes_memory.puml",
        "docs/uml/generated/python/classes_schemas.puml",
        "docs/uml/generated/typescript/dashboard.puml",
      ],
      svgs: [
        {
          src: "/diagrams/uml/generated/python/classes_memory.svg",
          caption: "Clases de Memory.",
        },
        {
          src: "/diagrams/uml/generated/python/classes_agents.svg",
          caption: "Clases de Agents.",
        },
        {
          src: "/diagrams/uml/generated/python/classes_gateway.svg",
          caption: "Clases de Gateway.",
        },
        {
          src: "/diagrams/uml/generated/python/classes_comms.svg",
          caption: "Clases de Comms.",
        },
        {
          src: "/diagrams/uml/generated/python/classes_mcp_server.svg",
          caption: "Clases del servidor MCP.",
        },
        {
          src: "/diagrams/uml/generated/python/classes_schemas.svg",
          caption: "Clases de los contratos compartidos.",
        },
        {
          src: "/diagrams/uml/generated/python/classes_common.svg",
          caption: "Clases de las utilidades compartidas.",
        },
        {
          src: "/diagrams/uml/generated/typescript/dashboard.svg",
          caption: "Clases del Dashboard.",
        },
      ],
    },
    {
      id: "3.5",
      slug: "arquitectura-alto-nivel",
      title: "Diagrama de arquitectura de alto nivel",
      status: "generated",
      description:
        "Muestra el recorrido de una petición: el usuario entra por el Dashboard o por Traefik, el Gateway reparte a los servicios y el conocimiento queda en PostgreSQL. Los servicios internos se llaman entre sí; los asistentes externos llegan a través del Gateway.",
      basedOn: [
        "plan/README.md",
        "plan/08-asistente-personal-claude.md",
        "infra/docker-compose.yml",
        "gateway/src/main.py",
        "gateway/src/config.py",
        "whatsapp/src/comms_client.js",
        "agents/src/main.py",
        "memory/src/application/services/ingestion_pipeline.py",
      ],
      mermaid: `flowchart LR
  usuario["Usuario"]
  whatsapp["WhatsApp"]
  asistentes["Asistentes externos<br/>(MCP)"]
  dash["Dashboard<br/>(Next.js)"]
  traefik["Traefik<br/>(80 y 443)"]
  gateway["Gateway<br/>(FastAPI)"]
  mcp["Servidor MCP"]
  comms["Comms"]
  puente["Adaptador WhatsApp"]
  memory["Memory"]
  agents["Agents"]
  redis[("Redis")]
  postgres[("PostgreSQL")]
  blobs[("Adjuntos")]
  claude["API de Claude"]
  ollama["Ollama"]
  usuario -->|navegador| dash
  usuario -->|HTTPS| traefik
  usuario -->|mensaje| whatsapp
  asistentes -->|MCP| mcp
  dash -->|API| gateway
  traefik -->|TLS| gateway
  mcp -->|HTTPS| gateway
  whatsapp -->|Baileys| puente
  puente -->|HTTP| comms
  gateway -->|HTTP| memory
  gateway -->|HTTP| agents
  gateway -->|HTTP| comms
  gateway -->|HTTP| mcp
  gateway -->|límite| redis
  comms -->|evento| redis
  redis -->|evento| memory
  memory -->|SQL| postgres
  memory -->|archivo| blobs
  memory -->|HTTP| ollama
  memory -->|HTTP| agents
  agents -->|HTTP| memory
  agents -->|SQL| postgres
  agents -->|HTTPS| claude
  agents -->|HTTP| ollama
  agents -->|HTTP| comms
  comms -->|HTTP| puente`,
    },
    {
      id: "3.6",
      slug: "arquitectura-bajo-nivel",
      title: "Diagrama de arquitectura de bajo nivel",
      status: "generated",
      description:
        "Muestra la persistencia en POST /api/v1/memory/ingest: embedding, deduplicación desde similitud 0.92, versión en PostgreSQL y aviso en mindos.memory. La contradicción solo corre para fact e hypothesis, después de publicar; el pipeline entra por un cliente HTTP interno y en desarrollo los puertos usan adaptadores en memoria.",
      basedOn: [
        "memory/src/main.py",
        "memory/src/config.py",
        "memory/src/application/services/contradiction_detector.py",
        "memory/src/application/services/ingestion_pipeline.py",
        "memory/src/infrastructure/database/repositories.py",
        "memory/src/infrastructure/vector/pgvector.py",
        "memory/src/infrastructure/adapters/ollama_embedding.py",
        "memory/src/infrastructure/adapters/ollama_llm.py",
      ],
      mermaid: `flowchart LR
  pipeline["IngestionPipelineService<br/>(cliente interno)"]
  gateway["Gateway"]
  agents["Agents"]
  ingest["POST /api/v1/memory/ingest"]
  embed["OllamaEmbedding<br/>(nomic-embed-text)"]
  ollama["Ollama"]
  dedup["PgVectorStoreRepository"]
  save["PgDatabaseRepository<br/>(nodo y event_log)"]
  pg[("PostgreSQL<br/>16 y pgvector")]
  bus[("Redis<br/>mindos.memory")]
  tipo{"¿fact o hypothesis?"}
  detector["ContradictionDetectorService"]
  llm["OllamaLlm<br/>(qwen3:8b)"]
  fin(["Fin"])
  pipeline -->|HTTP| ingest
  gateway -->|HTTP| ingest
  agents -->|HTTP| ingest
  ingest -->|embedding| embed
  embed -->|HTTP| a1(("A"))
  a0(("A")) --> ollama
  ingest -->|vector| dedup
  ingest -->|SQL| save
  dedup -->|SQL| pg
  save -->|SQL| pg
  ingest -->|evento| bus
  ingest --> tipo
  tipo -->|Sí| detector
  tipo -->|No| fin
  detector -->|HTTP| llm
  llm -->|HTTP| a2(("A"))`,
    },
    {
      id: "3.7",
      slug: "microservicios",
      title: "Diagrama de microservicios",
      status: "generated",
      description:
        "Muestra los procesos del compose de producción en la red mindos-net y el puerto de escucha de cada uno. Solo Traefik publica 80 y 443; Ollama queda en el host y el Dashboard vive fuera de este compose.",
      basedOn: [
        "infra/docker-compose.yml",
        "gateway/Dockerfile",
        "memory/Dockerfile",
        "agents/Dockerfile",
        "agents/src/main.py",
        "comms/Dockerfile",
        "mcp_server/Dockerfile",
        "whatsapp/Dockerfile",
      ],
      mermaid: `flowchart LR
  subgraph red ["mindos-net"]
    traefik["Traefik<br/>(80 y 443)"]
    gateway["Gateway<br/>(8000)"]
    memory["Memory<br/>(8001)"]
    agents["Agents<br/>(8002)"]
    comms["Comms<br/>(8003)"]
    whatsapp["Adaptador WhatsApp<br/>(8004)"]
    mcp["Servidor MCP<br/>(8005)"]
    migrate["migrate<br/>(Alembic, una vez)"]
    migrateAg["migrate-agents<br/>(Alembic, una vez)"]
    postgres[("PostgreSQL<br/>(5432)")]
    redis[("Redis<br/>(6379)")]
  end
  traefik -->|TLS| gateway
  gateway -->|HTTP| memory
  gateway -->|HTTP| agents
  gateway -->|HTTP| comms
  gateway -->|HTTP| mcp
  gateway -->|límite| redis
  migrate -->|SQL| postgres
  migrateAg -->|SQL| postgres
  memory -->|SQL| postgres
  memory -->|evento| redis
  memory -->|HTTP| agents
  agents -->|HTTP| memory
  agents -->|SQL| postgres
  agents -->|HTTP| comms
  comms -->|evento| redis
  comms -->|HTTP| whatsapp
  whatsapp -->|HTTP| comms`,
    },
    {
      id: "3.8",
      slug: "arquitectura-por-capas",
      title: "Diagrama de arquitectura por capas",
      status: "generated",
      description:
        "Muestra las capas de Agents: main.py compone los puertos y monta los routers. Los adaptadores implementan esos puertos; el grafo recibe ReasoningRecorderPort y usa NoOpReasoningRecorder cuando no se inyecta otro.",
      basedOn: [
        "agents/src/main.py",
        "agents/src/api/assistant_router.py",
        "agents/src/api/approvals_router.py",
        "agents/src/api/routines_router.py",
        "agents/src/domain/planner/agent_graph.py",
        "agents/src/domain/executor/capability_executor.py",
        "agents/src/application/ports/llm.py",
        "agents/src/application/assistant/toolbox.py",
        "agents/src/application/registry/capability_registry_port.py",
        "agents/src/infrastructure/adapters/anthropic_llm.py",
      ],
      mermaid: `flowchart LR
  mainPy["main.py<br/>(composición)"]
  subgraph capaApi ["api"]
    direction TB
    chatR["assistant_router"]
    apprR["approvals_router"]
    routR["routines_router"]
  end
  subgraph capaApp ["application"]
    direction TB
    ports["ports"]
    tools["toolbox"]
    registry["capability_registry_port"]
  end
  subgraph capaDom ["domain"]
    direction TB
    grafo["agent_graph"]
    planner["planner"]
    executor["executor"]
    reviewer["reviewer"]
  end
  subgraph capaInf ["infrastructure"]
    adapters["adapters"]
  end
  mainPy --> chatR
  mainPy --> apprR
  mainPy --> routR
  mainPy --> ports
  mainPy --> grafo
  chatR --> ports
  chatR --> tools
  apprR --> ports
  routR --> ports
  tools --> ports
  grafo --> planner
  grafo --> executor
  grafo --> reviewer
  grafo --> ports
  executor --> registry
  adapters --> ports`,
    },
    {
      id: "3.9",
      slug: "arquitectura-hexagonal",
      title: "Diagrama de arquitectura hexagonal",
      status: "generated",
      description:
        "Muestra los puertos de razonamiento, asistente, memoria, traza, aprobación y registro, con el adaptador de cada uno. Conversaciones, rutinas y uso siguen AGENTS_STORE (Postgres en producción, memoria en desarrollo); si el proveedor no es anthropic, el asistente es DemoPersonalAgent y el grafo usa Ollama en producción o MockLlm en desarrollo.",
      basedOn: [
        "agents/src/application/ports/llm.py",
        "agents/src/application/ports/personal_agent.py",
        "agents/src/application/ports/conversation_store.py",
        "agents/src/application/ports/memory_gateway.py",
        "agents/src/application/ports/reasoning_recorder.py",
        "agents/src/application/ports/approval.py",
        "agents/src/application/registry/capability_registry_port.py",
        "agents/src/infrastructure/adapters/claude_personal_agent.py",
        "agents/src/infrastructure/adapters/http_memory_gateway.py",
        "agents/src/main.py",
        "agents/src/config.py",
      ],
      mermaid: `flowchart LR
  subgraph entrada ["API y dominio"]
    direction TB
    mainPy["main.py"]
    chat["assistant_router"]
    approvals["approvals_router"]
    grafo["PlannerExecutorReviewerGraph"]
  end
  subgraph puertos ["Puertos"]
    direction TB
    llm["LlmPort"]
    personal["PersonalAgentPort"]
    conversacion["ConversationStorePort"]
    memoria["MemoryGatewayPort"]
    traza["ReasoningRecorderPort"]
    aprobacion["ApprovalPort"]
    registro["CapabilityRegistryPort<br/>(application/registry)"]
  end
  subgraph adaptadores ["Adaptadores"]
    direction TB
    anthropic["AnthropicLlm"]
    ollamaLlm["OllamaLlm"]
    mockLlm["MockLlm"]
    claudeAgent["ClaudePersonalAgent<br/>(o DemoPersonalAgent)"]
    convStore["PgConversationStore<br/>(o en memoria)"]
    httpMem["HttpMemoryGateway"]
    httpRec["HttpReasoningRecorder<br/>(NoOp por defecto)"]
    approvalStore["InMemoryApprovalStore"]
    capReg["InMemoryCapabilityRegistry"]
  end
  subgraph fuera ["Externos"]
    direction TB
    claude["API de Claude"]
    ollama["Ollama"]
    memory["Memory"]
  end
  mainPy --> llm
  mainPy --> grafo
  chat --> personal
  chat --> conversacion
  approvals --> aprobacion
  approvals --> traza
  grafo --> traza
  grafo --> registro
  anthropic --> llm
  ollamaLlm --> llm
  mockLlm --> llm
  claudeAgent --> personal
  claudeAgent --> memoria
  convStore --> conversacion
  httpMem --> memoria
  httpRec --> traza
  approvalStore --> aprobacion
  capReg --> registro
  anthropic --> claude
  claudeAgent --> claude
  ollamaLlm --> ollama
  httpMem --> memory
  httpRec --> memory`,
    },
    {
      id: "3.10",
      slug: "arquitectura-orientada-a-eventos",
      title: "Diagrama de arquitectura orientada a eventos",
      status: "generated",
      description:
        "Muestra los tres streams de Redis, quién publica y quién está suscrito. El único consumidor es IngestionPipeline, grupo memory-ingestion-pipeline, sobre mindos.comms; los otros dos streams no tienen suscriptor y el registro durable es knowledge_event_log.",
      basedOn: [
        "common/mindos_common/event_bus.py",
        "schemas/mindos_schemas/events/v1/memory_events.py",
        "schemas/mindos_schemas/events/v1/communication_events.py",
        "comms/src/config.py",
        "comms/src/main.py",
        "comms/src/infrastructure/adapters/event_bus_inbound_handler.py",
        "memory/src/main.py",
      ],
      mermaid: `flowchart LR
  commsIn["Comms<br/>(message.received)"]
  commsOut["Comms<br/>(message.sent)"]
  memoryPub["Memory<br/>(eventos de conocimiento)"]
  streamIn[("mindos.comms")]
  streamOut[("mindos.comms.outbound")]
  streamMem[("mindos.memory")]
  pipeline["IngestionPipeline<br/>(memory-ingestion-pipeline)"]
  nadie["Sin suscriptor"]
  commsIn -->|evento| streamIn
  streamIn -->|evento| pipeline
  commsOut -->|evento| streamOut
  streamOut -->|evento| nadie
  memoryPub -->|evento| streamMem
  streamMem -->|evento| nadie`,
    },
    {
      id: "3.11",
      slug: "integracion-de-sistemas",
      title: "Diagrama de integración de sistemas",
      status: "generated",
      description:
        "Muestra las herramientas que invocan Agents, Memory, Comms y el adaptador de WhatsApp. Ollama, en el puerto 11434 del host, sirve los embeddings nomic-embed-text y el LLM qwen3:8b; Agents llama a claude-sonnet-5-5 si hay clave, el texto de fotos y audios se extrae dentro de Memory y MinIO queda en el código, fuera del compose.",
      basedOn: [
        "agents/src/infrastructure/adapters/claude_personal_agent.py",
        "agents/src/infrastructure/adapters/anthropic_llm.py",
        "agents/src/infrastructure/adapters/ollama_llm.py",
        "agents/src/main.py",
        "agents/src/config.py",
        "memory/src/config.py",
        "memory/src/infrastructure/adapters/ollama_embedding.py",
        "memory/src/infrastructure/adapters/tesseract_ocr.py",
        "memory/src/infrastructure/adapters/faster_whisper_stt.py",
        "memory/src/infrastructure/adapters/minio_storage.py",
        "memory/src/infrastructure/adapters/local_fs_storage.py",
        "whatsapp/src/index.js",
        "comms/src/infrastructure/adapters/whatsapp_outbound_adapter.py",
        "infra/docker-compose.yml",
      ],
      mermaid: `flowchart LR
  subgraph mindos ["MindOS"]
    direction TB
    agents["Agents"]
    memory["Memory"]
    tesseract["Tesseract<br/>(OCR)"]
    whisper["faster-whisper<br/>(STT)"]
    disco[("Disco local")]
    comms["Comms"]
    puente["Adaptador WhatsApp"]
  end
  claude["API de Claude<br/>(claude-sonnet-5-5)"]
  ollama["Ollama<br/>(puerto 11434)"]
  minio["MinIO<br/>(opcional)"]
  whatsapp["WhatsApp"]
  agents -->|HTTPS| claude
  agents -->|HTTP| ollama
  memory -->|HTTP| ollama
  memory -->|OCR| tesseract
  memory -->|STT| whisper
  memory -->|archivo| disco
  memory -->|HTTP| minio
  puente -->|Baileys| whatsapp
  comms -->|HTTP| puente`,
    },
    {
      id: "3.12",
      slug: "dependencias",
      title: "Diagrama de dependencias",
      status: "generated",
      description:
        "Muestra qué paquete del monorepo importa a cuál. Memory, Agents y Comms importan contratos y utilidades; el Gateway solo importa mindos_common, porque reenvía el JSON sin leer los contratos, y el Dashboard, el adaptador de WhatsApp y el servidor MCP hablan por HTTP.",
      basedOn: [
        "schemas/pyproject.toml",
        "common/pyproject.toml",
        "memory/requirements.txt",
        "agents/requirements.txt",
        "gateway/requirements.txt",
        "comms/requirements.txt",
        "mcp_server/pyproject.toml",
        "dashboard/package.json",
        "gateway/src/main.py",
        "whatsapp/src/comms_client.js",
        "mcp_server/mindos_mcp/main.py",
      ],
      mermaid: `flowchart LR
  memory["memory"]
  agents["agents"]
  comms["comms"]
  gateway["gateway"]
  mcp["mcp_server"]
  dashboard["dashboard"]
  whatsapp["whatsapp"]
  schemas["mindos_schemas"]
  common["mindos_common"]
  memory -->|import| schemas
  memory -->|import| common
  agents -->|import| schemas
  agents -->|import| common
  comms -->|import| schemas
  comms -->|import| common
  gateway -->|import| common
  mcp -->|HTTP| gateway
  dashboard -->|HTTP| gateway
  whatsapp -->|HTTP| comms`,
    },
    {
      id: "3.13",
      slug: "comunicacion-entre-apis",
      title: "Diagrama de comunicación entre APIs",
      status: "generated",
      description:
        "Muestra una búsqueda y un turno del asistente, del Dashboard al servicio, siempre por el Gateway. El chat viaja como text/event-stream, reenviado evento a evento, y las herramientas llaman a Memory por MEMORY_URL.",
      basedOn: [
        "dashboard/src/lib/api-client.ts",
        "dashboard/src/lib/assistant-client.ts",
        "gateway/src/main.py",
        "gateway/src/config.py",
        "agents/src/api/assistant_router.py",
        "agents/src/infrastructure/adapters/http_memory_gateway.py",
      ],
      mermaid: `sequenceDiagram
  participant Dashboard
  participant Gateway
  participant Memory
  participant Agents
  Dashboard->>Gateway: POST /api/v1/auth/login
  Gateway-->>Dashboard: JWT
  Dashboard->>Gateway: POST /api/v1/memory/search
  Gateway->>Memory: POST /api/v1/memory/search
  Memory-->>Gateway: JSON
  Gateway-->>Dashboard: JSON
  Dashboard->>Gateway: POST /api/v1/agents/assistant/chat
  Gateway->>Agents: POST /api/v1/agents/assistant/chat
  opt herramientas
    Agents->>Memory: POST /api/v1/memory/context
    Memory-->>Agents: JSON
  end
  Agents-->>Gateway: SSE
  Gateway-->>Dashboard: SSE`,
    },
  ],
};
