import type { DiagramCategory } from "./types";

export const inteligenciaArtificial: DiagramCategory = {
  id: "8",
  slug: "inteligencia-artificial",
  title: "Inteligencia artificial",
  summary:
    "Cómo el asistente y el grafo de metas consultan la memoria, razonan con un LLM y piden confirmación antes de actuar.",
  diagrams: [
    {
      id: "8.1",
      slug: "arquitectura-de-agentes",
      title: "Diagrama de arquitectura de agentes",
      status: "generated",
      description:
        "Agents expone el chat del asistente y la ejecución de una meta, y ambos leen y escriben Memory. Sin proveedor anthropic el chat queda en DemoPersonalAgent, que solo busca en memoria; Ollama y el doble de prueba solo alimentan al planificador y al revisor del grafo.",
      mermaid: `flowchart LR
  usuario["Usuario"] -->|HTTPS| gw["Gateway"]
  gw --> chat["POST /api/v1/agents/assistant/chat"]
  gw --> meta["POST /api/v1/agents/execute"]
  chat --> d1{"¿Proveedor anthropic?"}
  d1 -->|Sí| claude["ClaudePersonalAgent<br/>(claude-sonnet-5-5)"]
  d1 -->|No| demo["DemoPersonalAgent"]
  claude --> caja["AssistantToolbox"]
  demo --> caja
  caja -->|HTTP| mem[("Memory")]
  meta --> ctx["POST /api/v1/memory/context"]
  ctx --> grafo["PlannerExecutorReviewerGraph"]
  grafo --> llm["get_llm_port"]
  grafo --> reg["CapabilityRegistry"]
  grafo --> traza["HttpReasoningRecorder"]
  reg -->|HTTP| mem
  traza -->|HTTP| think[("Thinking Graph<br/>(Memory)")]`,
      basedOn: [
        "agents/src/main.py",
        "agents/src/config.py",
        "agents/src/infrastructure/adapters/claude_personal_agent.py",
        "agents/src/infrastructure/adapters/demo_personal_agent.py",
        "agents/src/application/assistant/toolbox.py",
        "agents/src/infrastructure/adapters/http_memory_gateway.py",
        "agents/src/domain/planner/agent_graph.py",
        "agents/src/domain/executor/capability_executor.py",
        "agents/src/infrastructure/adapters/http_reasoning_recorder.py",
        "gateway/src/main.py",
        "plan/08-asistente-personal-claude.md",
      ],
    },
    {
      id: "8.2",
      slug: "orquestacion-multiagente",
      title: "Diagrama de orquestación multiagente",
      status: "generated",
      description:
        "Planner, Executor y Reviewer son tres roles de un mismo grafo LangGraph, y cada nodo anota un paso en el Thinking Graph. Si el paso queda en pending_approval el episodio cierra sin revisión; un rechazo replanifica mientras el conteo no llegue a max_retries (3) y, al llegar o si la ejecución falló, el episodio cierra en failed.",
      mermaid: `flowchart TB
  ini(["Inicio"]) --> p1["Planificar meta<br/>(LlmPlanner)"]
  a0(("A")) --> p1
  p1 --> p2["Ejecutar paso<br/>(CapabilityExecutor)"]
  b0(("B")) --> p2
  p2 --> d1{"¿Pendiente de aprobación?"}
  d1 -->|Sí| finP(["Fin: pending_approval"])
  d1 -->|No| p3["Revisar paso<br/>(LlmReviewer)"]
  p3 --> d2{"¿Hay error?"}
  d2 -->|Sí| e1(("E"))
  d2 -->|No| d3{"¿Hay feedback?"}
  d3 -->|Sí| a1(("A"))
  d3 -->|No| d5{"¿Quedan pasos?"}
  d5 -->|Sí| b1(("B"))
  d5 -->|No| finC(["Fin: completed"])
  e0(("E")) --> finF(["Fin: failed"])`,
      basedOn: [
        "agents/src/domain/planner/agent_graph.py",
        "agents/src/domain/planner/llm_planner.py",
        "agents/src/domain/planner/llm_reviewer.py",
        "agents/src/domain/executor/capability_executor.py",
        "agents/src/main.py",
      ],
    },
    {
      id: "8.3",
      slug: "pipeline-rag",
      title: "Diagrama de pipeline RAG",
      status: "generated",
      description:
        "Una consulta se resuelve por similitud vectorial, expansión del grafo y un puntaje lineal (similitud 0.5, importancia 0.2, recencia 0.15, confianza 0.15). La expansión multiplica por 0.7, la recencia vale la mitad a los 30 días, se omiten versiones archivadas, la línea temporal trae como máximo 5 hitos y el grafo de metas pide 3 fragmentos con profundidad 1.",
      mermaid: `flowchart TB
  ini(["Inicio"]) --> io[/"Consulta"/]
  io --> p1["Vectorizar consulta"]
  p1 --> p2["Buscar semillas<br/>(top-k)"]
  p2 --> p3["Expandir el grafo<br/>(decay 0.7)"]
  p3 --> p4["Tomar versión activa"]
  p4 --> p5["Puntuar y cortar<br/>(0.5, 0.2, 0.15, 0.15)"]
  p5 --> o1[/"Fragmentos citables"/]
  p5 --> o2[/"Línea temporal"/]
  p5 --> o3[/"Relaciones"/]
  o1 --> fin(["Fin"])
  o2 --> fin
  o3 --> fin`,
      basedOn: [
        "memory/src/application/services/context_builder.py",
        "memory/src/config.py",
        "memory/src/main.py",
      ],
    },
    {
      id: "8.4",
      slug: "invocacion-de-herramientas",
      title: "Diagrama de invocación de herramientas",
      status: "generated",
      description:
        "En un turno, las llamadas de memoria se ejecutan en paralelo y vuelven en un solo mensaje de tool_result. web_search y web_fetch corren en la API de Claude, con 5 usos como máximo cada una; el tope local es 10 rondas, un JSON ilegible se reintenta 2 veces y un fallo deshace el historial desde el checkpoint.",
      mermaid: `sequenceDiagram
  participant D as Dashboard
  participant G as Gateway
  participant R as assistant_router
  participant A as ClaudePersonalAgent
  participant C as API de Claude
  participant T as AssistantToolbox

  D->>G: POST /api/v1/agents/assistant/chat
  G->>R: POST /api/v1/agents/assistant/chat
  R-->>D: SSE conversation
  R->>A: stream_reply
  A->>C: POST /v1/messages
  C-->>A: thinking_delta
  A-->>D: thinking
  C-->>A: text_delta
  A-->>D: text
  alt pause_turn
    A->>C: reenviar turno
  else tool_use
    A-->>D: tool_start
    A->>T: ejecutar en paralelo
    T-->>A: ToolOutcome
    A-->>D: tool_end
    A->>C: tool_result
  else sin herramientas
    A-->>D: done
  else JSON ilegible
    A-->>D: restart
  else fallo
    A-->>D: error
    A->>A: rollback
  end`,
      basedOn: [
        "agents/src/infrastructure/adapters/claude_personal_agent.py",
        "agents/src/application/assistant/toolbox.py",
        "agents/src/application/ports/personal_agent.py",
        "agents/src/api/assistant_router.py",
        "agents/src/config.py",
        "gateway/src/main.py",
        "dashboard/src/lib/assistant-client.ts",
      ],
    },
    {
      id: "8.5",
      slug: "integracion-mcp",
      title: "Diagrama de integración MCP",
      status: "generated",
      description:
        "El servidor MCP ofrece mindos_search, mindos_ingest, mindos_context, mindos_ask_cognitive y mindos_explain. El transporte HTTP pasa por el Gateway y además por MCP_API_KEY; stdio no usa ese middleware, MindOSClient vuelve a entrar por el Gateway y GET /health no pide clave.",
      mermaid: `flowchart LR
  local["Cliente local"] -->|stdio| srv["Servidor MCP"]
  remoto["Cliente remoto"] -->|HTTPS| gw["Gateway"]
  gw --> auth["POST /api/v1/mcp/mcp<br/>(MCP_API_KEY)"]
  auth --> srv
  salud["GET /health"] --> srv
  srv --> tools["Herramientas MCP<br/>(search, ingest, context, ask, explain)"]
  tools --> cli["MindOSClient"]
  cli -->|X-Api-Key| gw
  gw -->|proxy| mem[("Memory")]`,
      basedOn: [
        "mcp_server/mindos_mcp/server.py",
        "mcp_server/mindos_mcp/tools.py",
        "mcp_server/mindos_mcp/main.py",
        "mcp_server/mindos_mcp/auth_middleware.py",
        "mcp_server/mindos_mcp/mindos_client.py",
        "mcp_server/mindos_mcp/config.py",
        "gateway/src/main.py",
        "gateway/src/config.py",
      ],
    },
    {
      id: "8.6",
      slug: "integracion-acp",
      title: "Diagrama de integración ACP",
      status: "not_applicable",
      description: "No existe un protocolo para que agentes separados se envíen tareas entre sí.",
      reason:
        "El repositorio no implementa Agent Communication Protocol. El diagrama aplicaría si Planner, Executor y Reviewer corrieran en procesos distintos y se pasaran tareas por mensajes. Hoy son tres roles de un mismo grafo LangGraph dentro de Agents.",
      basedOn: [],
    },
    {
      id: "8.7",
      slug: "estados-de-agentes",
      title: "Diagrama de estados de agentes",
      status: "generated",
      description:
        "Un turno del asistente vuelve al historial previo si falla, y un episodio del grafo puede quedar en pending_approval hasta que el usuario resuelve la solicitud. El tope es 10 rondas, un JSON ilegible se reintenta 2 veces y un refusal también deshace el turno.",
      mermaid: `stateDiagram-v2
  state "Turno del asistente" as turno {
    [*] --> enCurso
    enCurso --> ejecutando: tool_use
    ejecutando --> enCurso: tool_end
    enCurso --> enCurso: pause_turn
    enCurso --> enCurso: restart
    enCurso --> terminado: done
    enCurso --> fallido: error o tope
    fallido --> deshecho: rollback
  }
  state "Episodio del grafo" as episodio {
    [*] --> running
    running --> completed
    running --> failed
    running --> pending_approval
    pending_approval --> completed: aprobada
    pending_approval --> failed: despacho fallido
    pending_approval --> rejected: rechazada
  }`,
      basedOn: [
        "agents/src/infrastructure/adapters/claude_personal_agent.py",
        "agents/src/application/ports/personal_agent.py",
        "agents/src/api/assistant_router.py",
        "agents/src/main.py",
        "agents/src/api/approvals_router.py",
        "agents/src/domain/planner/agent_graph.py",
        "schemas/mindos_schemas/api/v1/thinking_dto.py",
      ],
    },
    {
      id: "8.8",
      slug: "human-in-the-loop",
      title: "Diagrama Human-in-the-loop",
      status: "generated",
      description:
        "Una capacidad con requires_approval no se despacha hasta resolver la solicitud, y una rutina propuesta por el asistente permanece en pending_activation hasta activarla. El Gateway exige el JWT de sesión para ambas acciones; una rutina creada por el usuario nace active.",
      basedOn: [
        "agents/src/domain/executor/capability_executor.py",
        "agents/src/domain/planner/agent_graph.py",
        "agents/src/api/approvals_router.py",
        "agents/src/api/routines_router.py",
        "agents/src/application/assistant/routines.py",
        "agents/src/application/assistant/toolbox.py",
        "agents/src/main.py",
        "agents/src/config.py",
        "schemas/mindos_schemas/api/v1/routine_dto.py",
        "schemas/mindos_schemas/api/v1/approval_dto.py",
        "gateway/src/main.py",
        "dashboard/src/lib/api-client.ts",
        "dashboard/src/lib/routines-client.ts",
      ],
      plantuml: "docs/diagramas/src/inteligencia-artificial/8.8-human-in-the-loop.puml",
      svgs: [
        {
          src: "/diagrams/catalogo/8.8-human-in-the-loop.svg",
          caption: "Carriles: Usuario, Dashboard, Agents, Comms y Memory.",
        },
      ],
    },
    {
      id: "8.9",
      slug: "arquitectura-de-memoria",
      title: "Diagrama de arquitectura de memoria",
      status: "generated",
      description:
        "El conocimiento se guarda como nodos con versiones, origen y relaciones vigentes, y el grafo de razonamiento cita esos nodos. GET /api/v1/memory/timetravel reconstruye la versión y las relaciones de una fecha; RelationType se persiste como texto e incluye SUPPORTS, CONTRADICTS y DUPLICATE_OF, entre otras.",
      mermaid: `flowchart LR
  ing["POST /api/v1/memory/ingest"]
  asof["GET /api/v1/memory/timetravel"]
  tipos["RelationType"]
  subgraph pg ["PostgreSQL"]
    direction TB
    nodos[("knowledge_nodes")]
    ver[("Versiones<br/>(embedding 768)")]
    src[("sources")]
    rel[("relations")]
    ep[("reasoning_episodes")]
    pasos[("reasoning_steps")]
  end
  ing --> nodos
  nodos --> ver
  ver --> src
  nodos --> rel
  tipos --> rel
  asof --> ver
  asof --> rel
  ep --> pasos
  pasos -->|citas| nodos`,
      basedOn: [
        "memory/src/infrastructure/database/models.py",
        "memory/src/main.py",
        "schemas/mindos_schemas/domain/relation_type.py",
        "memory/src/infrastructure/database/thinking_graph_repository.py",
        "memory/alembic/versions/0004_thinking_graph.py",
      ],
    },
    {
      id: "8.10",
      slug: "enrutamiento-de-modelos",
      title: "Diagrama de enrutamiento de modelos",
      status: "generated",
      description:
        "Con LLM_PROVIDER en auto y credencial de Claude, el chat y el grafo usan claude-sonnet-5-5; sin credencial, el grafo usa Ollama en producción o un doble de prueba, y el chat queda en DemoPersonalAgent. Con ANTHROPIC_FALLBACKS se pide el relevo del servidor y, al reenviar el turno, se omiten thinking y tool_use anteriores al bloque fallback; un refusal deshace el turno.",
      mermaid: `flowchart TB
  ini(["Inicio"]) --> d1{"¿LLM_PROVIDER es auto?"}
  d1 -->|No| d0{"Proveedor fijado"}
  d1 -->|Sí| d2{"¿Hay credencial de Claude?"}
  d2 -->|Sí| ant["anthropic"]
  d2 -->|No| d3{"¿Entorno production?"}
  d3 -->|Sí| oll["ollama"]
  d3 -->|No| mok["mock"]
  d0 -->|anthropic| ant
  d0 -->|ollama| oll
  d0 -->|mock| mok
  ant --> chat["ClaudePersonalAgent<br/>(claude-sonnet-5-5)"]
  ant --> llmA["AnthropicLlm<br/>(claude-sonnet-5-5)"]
  oll --> demo["DemoPersonalAgent"]
  mok --> demo
  oll --> llmO["OllamaLlm<br/>(OLLAMA_MODEL)"]
  mok --> llmM["MockLlm"]
  chat --> dF{"¿ANTHROPIC_FALLBACKS?"}
  llmA --> dF
  dF -->|Sí| fb["Pedir relevo al servidor<br/>(server-side-fallback-2026-07-01)"]
  dF -->|No| fin(["Fin"])
  fb --> fin
  demo --> fin
  llmO --> fin
  llmM --> fin`,
      basedOn: [
        "agents/src/main.py",
        "agents/src/config.py",
        "agents/src/infrastructure/adapters/anthropic_llm.py",
        "agents/src/infrastructure/adapters/claude_personal_agent.py",
        "agents/src/infrastructure/adapters/ollama_llm.py",
        "agents/src/infrastructure/adapters/mock_llm.py",
        "plan/08-asistente-personal-claude.md",
      ],
    },
    {
      id: "8.11",
      slug: "inferencia",
      title: "Diagrama de inferencia",
      status: "generated",
      description:
        "Un turno envía el prompt base y las herramientas con caché efímera, el contexto de la conversación fijo desde que se abre y el historial solo-anexar. El razonamiento es adaptativo, con resumen visible, el effort del asistente parte de low y el Gateway reenvía el stream sin acumularlo.",
      mermaid: `sequenceDiagram
  participant D as Dashboard
  participant G as Gateway
  participant R as assistant_router
  participant A as ClaudePersonalAgent
  participant C as API de Claude

  D->>G: POST /api/v1/agents/assistant/chat
  G->>R: POST /api/v1/agents/assistant/chat
  R-->>D: SSE conversation
  R->>A: stream_reply
  A->>C: POST /v1/messages
  C-->>A: thinking_delta
  A-->>D: thinking
  C-->>A: text_delta
  A-->>D: text
  opt tool_use
    A->>C: tool_result
  end
  A-->>D: done`,
      basedOn: [
        "agents/src/infrastructure/adapters/claude_personal_agent.py",
        "agents/src/application/assistant/system_prompt.py",
        "agents/src/api/assistant_router.py",
        "agents/src/application/ports/personal_agent.py",
        "agents/src/config.py",
        "gateway/src/main.py",
        "dashboard/src/lib/assistant-client.ts",
      ],
    },
    {
      id: "8.12",
      slug: "procesamiento-de-embeddings",
      title: "Diagrama de procesamiento de embeddings",
      status: "generated",
      description:
        "El texto se convierte en un vector de 768 dimensiones (nomic-embed-text, léxico de desarrollo o prueba) y se busca por similitud coseno, con índice HNSW en PostgreSQL. La deduplicación, a 0.92, no corre con node_id ni con force_new y por defecto enlaza DUPLICATE_OF; CONTRADICTS exige un par fact o hypothesis a 0.65 o más confirmado por el LLM, y un fallo del LLM no crea la arista.",
      mermaid: `flowchart TB
  ini(["Inicio"]) --> d1{"¿Proveedor de embeddings?"}
  d1 -->|ollama| p1["POST /api/embeddings<br/>(nomic-embed-text, 768)"]
  d1 -->|lexical| p2["Vectorizar por palabras<br/>(768)"]
  d1 -->|mock| p3["Vector de prueba<br/>(768)"]
  p1 --> d2{"¿PostgreSQL?"}
  p2 --> d2
  p3 --> d2
  d2 -->|Sí| p4["Buscar vecino<br/>(similitud coseno)"]
  d2 -->|No| p4
  p4 --> d3{"¿Aplica deduplicación?"}
  d3 -->|No| pN["Crear nodo"]
  d3 -->|Sí| d4{"¿Vecino activo ≥ 0.92?"}
  d4 -->|No| pN
  d4 -->|Sí| d5{"on_duplicate"}
  d5 -->|link| pL["Crear nodo enlazado<br/>(DUPLICATE_OF)"]
  d5 -->|new_version| pV["Nueva versión<br/>(mismo node_id)"]
  pN --> d6{"¿Par fact o hypothesis<br/>con similitud ≥ 0.65?"}
  pL --> d6
  pV --> d6
  d6 -->|No| fin(["Fin"])
  d6 -->|Sí| pJ["Consultar al LLM<br/>(qwen3:8b o prueba)"]
  pJ --> d7{"¿Contradice?"}
  d7 -->|No| fin
  d7 -->|Sí| pC["Relación CONTRADICTS"]
  pC --> fin`,
      basedOn: [
        "memory/src/infrastructure/adapters/ollama_embedding.py",
        "memory/src/infrastructure/adapters/lexical_embedding.py",
        "memory/src/infrastructure/adapters/mock_embedding.py",
        "memory/src/infrastructure/vector/pgvector.py",
        "memory/src/infrastructure/adapters/in_memory_vector_store.py",
        "memory/src/infrastructure/database/models.py",
        "memory/src/main.py",
        "memory/src/config.py",
        "memory/src/application/services/contradiction_detector.py",
        "memory/alembic/versions/0001_initial_schema.py",
        "schemas/mindos_schemas/api/v1/memory_dto.py",
      ],
    },
    {
      id: "8.13",
      slug: "evaluacion-de-modelos",
      title: "Diagrama de evaluación de modelos",
      status: "not_applicable",
      description: "No hay una medición repetible de la calidad de las respuestas ni de las citas.",
      reason:
        "No hay un arnés ni un reporte de evaluación en el código. El diagrama aplicaría cuando esa medición exista. MindOS no entrena modelos propios: elige entre la API de Claude, Ollama y un doble de prueba.",
      basedOn: [],
    },
    {
      id: "8.14",
      slug: "pipeline-mlops",
      title: "Diagrama de pipeline MLOps",
      status: "not_applicable",
      description: "No hay un proceso de entrenamiento, registro ni publicación de modelos propios.",
      reason:
        "MindOS no entrena modelos. El asistente llama a la API de Claude y los vectores salen de nomic-embed-text, ya entrenado, en Ollama. Un pipeline de entrenamiento y publicación aplicaría si hubiera entrenamiento, un registro de artefactos o promoción entre entornos.",
      basedOn: [],
    },
  ],
};
