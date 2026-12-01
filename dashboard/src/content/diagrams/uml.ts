import type { DiagramCategory } from "./types";

export const uml: DiagramCategory = {
  id: "1",
  slug: "uml",
  title: "UML",
  summary:
    "Vistas UML del sistema: casos de uso, estructura de los servicios y mensajes de un turno.",
  diagrams: [
    {
      id: "1.1",
      slug: "casos-de-uso",
      title: "Diagrama de casos de uso",
      status: "existing",
      description:
        "Casos de uso de captura y de consulta. La extracción de texto aplica cuando la captura trae imagen, PDF o audio, y la detección de contradicciones cuando el objeto es fact o hypothesis.",
      svgs: [
        {
          src: "/diagrams/uml/comportamiento/casos-de-uso-captura.svg",
          caption: "Canales de captura y lo que dispara cada uno.",
        },
        {
          src: "/diagrams/uml/comportamiento/casos-de-uso-consulta.svg",
          caption: "Búsqueda, contexto, preguntas, explicación, metas y aprobaciones.",
        },
      ],
      basedOn: [
        "docs/uml/src/comportamiento/casos-de-uso-captura.puml",
        "docs/uml/src/comportamiento/casos-de-uso-consulta.puml",
      ],
    },
    {
      id: "1.2",
      slug: "clases",
      title: "Diagrama de clases",
      status: "existing",
      description:
        "Clases del modelo de dominio, de la memoria hexagonal y de los agentes, más las extraídas del código de cada servicio. El objeto cognitivo queda separado de sus versiones, de la fuente y de las relaciones.",
      svgs: [
        {
          src: "/diagrams/uml/estructura/clases-dominio.svg",
          caption: "Objeto cognitivo, versiones, fuente, relaciones y episodios de razonamiento.",
        },
        {
          src: "/diagrams/uml/estructura/clases-memory-hexagonal.svg",
          caption: "Puertos del servicio de memoria y los adaptadores que los cumplen.",
        },
        {
          src: "/diagrams/uml/estructura/clases-agents.svg",
          caption: "Planner, Executor y Reviewer, con el estado que comparten en LangGraph.",
        },
        {
          src: "/diagrams/modelo-dominio/00-modelo-dominio.svg",
          caption: "Vista de conjunto del modelo de dominio.",
        },
        {
          src: "/diagrams/modelo-dominio/01-conocimiento.svg",
          caption: "Conocimiento: objetos, versiones, fuentes y relaciones.",
        },
        {
          src: "/diagrams/modelo-dominio/02-razonamiento-agentes.svg",
          caption: "Razonamiento del agente y episodios.",
        },
        {
          src: "/diagrams/modelo-dominio/03-comunicacion-eventos.svg",
          caption: "Mensajes y eventos entre canales.",
        },
        {
          src: "/diagrams/modelo-dominio/04-servicios-ia-puertos.svg",
          caption: "Puertos hacia modelo, embeddings, OCR y transcripción.",
        },
        {
          src: "/diagrams/uml/generated/python/classes_memory.svg",
          caption: "Clases de Python del servicio de memoria, leídas del código.",
        },
        {
          src: "/diagrams/uml/generated/python/classes_agents.svg",
          caption: "Clases de Python del servicio de agentes, leídas del código.",
        },
        {
          src: "/diagrams/uml/generated/python/classes_gateway.svg",
          caption: "Clases de Python del Gateway, leídas del código.",
        },
        {
          src: "/diagrams/uml/generated/python/classes_comms.svg",
          caption: "Clases de Python de comunicaciones, leídas del código.",
        },
        {
          src: "/diagrams/uml/generated/python/classes_mcp_server.svg",
          caption: "Clases de Python del servidor MCP, leídas del código.",
        },
        {
          src: "/diagrams/uml/generated/python/classes_common.svg",
          caption: "Clases de Python compartidas, leídas del código.",
        },
        {
          src: "/diagrams/uml/generated/python/classes_schemas.svg",
          caption: "Clases de los contratos compartidos, leídas del código.",
        },
        {
          src: "/diagrams/uml/generated/typescript/dashboard.svg",
          caption: "Tipos de TypeScript del Dashboard, leídos del código.",
        },
      ],
      basedOn: [
        "docs/uml/src/estructura/clases-dominio.puml",
        "docs/uml/src/estructura/clases-memory-hexagonal.puml",
        "docs/uml/src/estructura/clases-agents.puml",
        "docs/modelo-dominio/src/clases/00-modelo-dominio.puml",
        "docs/modelo-dominio/src/clases/01-conocimiento.puml",
        "docs/modelo-dominio/src/clases/02-razonamiento-agentes.puml",
        "docs/modelo-dominio/src/clases/03-comunicacion-eventos.puml",
        "docs/modelo-dominio/src/clases/04-servicios-ia-puertos.puml",
        "docs/uml/generated/python/classes_memory.puml",
        "docs/uml/generated/python/classes_agents.puml",
        "docs/uml/generated/python/classes_gateway.puml",
        "docs/uml/generated/python/classes_comms.puml",
        "docs/uml/generated/python/classes_mcp_server.puml",
        "docs/uml/generated/python/classes_common.puml",
        "docs/uml/generated/python/classes_schemas.puml",
        "docs/uml/generated/typescript/dashboard.puml",
      ],
    },
    {
      id: "1.3",
      slug: "secuencia",
      title: "Diagrama de secuencia",
      status: "existing",
      description:
        "Orden de los mensajes al entrar por el Gateway, al capturar por WhatsApp, al ejecutar una meta y al resolver una aprobación. Si Redis no responde, el límite de peticiones deja pasar la llamada.",
      svgs: [
        {
          src: "/diagrams/uml/interaccion/secuencia-gateway-auth.svg",
          caption: "Login, sesión y reenvío autenticado a un servicio.",
        },
        {
          src: "/diagrams/uml/interaccion/secuencia-captura-whatsapp.svg",
          caption: "Un mensaje de WhatsApp hasta la ingesta y el auto-enlace.",
        },
        {
          src: "/diagrams/uml/interaccion/secuencia-ejecucion-agente.svg",
          caption: "Una meta: contexto, ciclo del agente, traza y resultado guardado.",
        },
        {
          src: "/diagrams/uml/interaccion/secuencia-aprobacion.svg",
          caption: "Una aprobación pendiente que se resuelve desde el Dashboard.",
        },
      ],
      basedOn: [
        "docs/uml/src/interaccion/secuencia-gateway-auth.puml",
        "docs/uml/src/interaccion/secuencia-captura-whatsapp.puml",
        "docs/uml/src/interaccion/secuencia-ejecucion-agente.puml",
        "docs/uml/src/interaccion/secuencia-aprobacion.puml",
      ],
    },
    {
      id: "1.4",
      slug: "actividades",
      title: "Diagrama de actividades",
      status: "existing",
      description:
        "Actividades de la ingesta, del ciclo Planner, Executor y Reviewer, y de los recorridos del modelo de dominio. El grafo se pausa cuando una capacidad exige aprobación y reintenta hasta tres veces.",
      svgs: [
        {
          src: "/diagrams/uml/comportamiento/actividad-ingesta.svg",
          caption: "Ingesta de un objeto: deduplicación, fuente, eventos y contradicciones.",
        },
        {
          src: "/diagrams/uml/comportamiento/actividad-agente-langgraph.svg",
          caption: "Plan, ejecución y revisión, con reintento, replan y pausa por aprobación.",
        },
        {
          src: "/diagrams/modelo-dominio/A1-captura-multimodal.svg",
          caption: "Captura de texto, imagen, audio o documento.",
        },
        {
          src: "/diagrams/modelo-dominio/A2-ingesta-dedup-versionado.svg",
          caption: "Ingesta con deduplicación y una versión nueva.",
        },
        {
          src: "/diagrams/modelo-dominio/A3-deteccion-contradicciones.svg",
          caption: "Detección de contradicciones entre notas parecidas.",
        },
        {
          src: "/diagrams/modelo-dominio/A4-auto-enlazado.svg",
          caption: "Propuesta de relaciones por parecido.",
        },
        {
          src: "/diagrams/modelo-dominio/A5-graphrag-contexto.svg",
          caption: "Armado del contexto que cita nodos.",
        },
        {
          src: "/diagrams/modelo-dominio/A6-ciclo-planner-executor-reviewer.svg",
          caption: "Ciclo Planner, Executor y Reviewer.",
        },
        {
          src: "/diagrams/modelo-dominio/A7-aprobacion-humana.svg",
          caption: "Pausa hasta que la persona aprueba o rechaza.",
        },
        {
          src: "/diagrams/modelo-dominio/A8-explicabilidad.svg",
          caption: "Recorrido hacia atrás de lo que sostiene un nodo.",
        },
      ],
      basedOn: [
        "docs/uml/src/comportamiento/actividad-ingesta.puml",
        "docs/uml/src/comportamiento/actividad-agente-langgraph.puml",
        "docs/modelo-dominio/src/actividades/A1-captura-multimodal.puml",
        "docs/modelo-dominio/src/actividades/A2-ingesta-dedup-versionado.puml",
        "docs/modelo-dominio/src/actividades/A3-deteccion-contradicciones.puml",
        "docs/modelo-dominio/src/actividades/A4-auto-enlazado.puml",
        "docs/modelo-dominio/src/actividades/A5-graphrag-contexto.puml",
        "docs/modelo-dominio/src/actividades/A6-ciclo-planner-executor-reviewer.puml",
        "docs/modelo-dominio/src/actividades/A7-aprobacion-humana.puml",
        "docs/modelo-dominio/src/actividades/A8-explicabilidad.puml",
      ],
    },
    {
      id: "1.5",
      slug: "estados",
      title: "Diagrama de estados",
      status: "existing",
      description:
        "Estados de una versión de objeto, de un episodio de razonamiento y de una aprobación. Archivar escribe tombstoned_at en la versión vigente y el registro sigue en la base; resolver una aprobación ya cerrada responde 409.",
      svgs: [
        {
          src: "/diagrams/uml/comportamiento/estados-objeto-cognitivo.svg",
          caption: "Versiones, archivo y restauración de un objeto. Nada se borra.",
        },
        {
          src: "/diagrams/uml/comportamiento/estados-episodio-y-aprobacion.svg",
          caption: "Episodio de razonamiento y aprobación pendiente.",
        },
      ],
      basedOn: [
        "docs/uml/src/comportamiento/estados-objeto-cognitivo.puml",
        "docs/uml/src/comportamiento/estados-episodio-y-aprobacion.puml",
      ],
    },
    {
      id: "1.6",
      slug: "componentes",
      title: "Diagrama de componentes",
      status: "existing",
      description:
        "Servicios visibles del sistema y el despiece interno de Memory. El servidor MCP entra al Gateway con clave de API.",
      svgs: [
        {
          src: "/diagrams/uml/estructura/componentes.svg",
          caption: "Dashboard, Gateway, memoria, agentes, comunicaciones y la infraestructura que usan.",
        },
        {
          src: "/diagrams/uml/estructura/c4-componentes-memory.svg",
          caption: "Rutas, servicios y adaptadores dentro del servicio de memoria.",
        },
      ],
      basedOn: [
        "docs/uml/src/estructura/componentes.puml",
        "docs/uml/src/estructura/c4-componentes-memory.puml",
      ],
    },
    {
      id: "1.7",
      slug: "despliegue",
      title: "Diagrama de despliegue",
      status: "existing",
      description:
        "Contenedores del compose, volúmenes, el navegador y la estación de trabajo. Traefik publica los puertos 80 y 443 hacia el anfitrión.",
      svgs: [
        {
          src: "/diagrams/uml/estructura/despliegue.svg",
          caption: "Contenedores del compose, volúmenes, navegador y estación de trabajo.",
        },
      ],
      basedOn: ["docs/uml/src/estructura/despliegue.puml"],
    },
    {
      id: "1.8",
      slug: "objetos",
      title: "Diagrama de objetos",
      status: "generated",
      description:
        "Instancia de ejemplo en PostgreSQL: una decisión con dos versiones que conviven, la fuente cli, la evidencia y la relación EVIDENCES. El embedding tiene 768 dimensiones; con tombstoned_at y valid_to vacíos el registro y la relación siguen vigentes.",
      mermaid: `classDiagram
    direction LR
    class nodo["nodo : DbCognitiveObject"] {
        id : 00a1
        object_type : decision
    }
    class v1["v1 : DbObjectVersion"] {
        id : 00b1
        version : 1
        status : active
        confidence : 0.7
        parent_version_id : nulo
        embedding : 768
        tombstoned_at : nulo
    }
    class v2["v2 : DbObjectVersion"] {
        version : 2
        status : active
        confidence : 0.9
        parent_version_id : 00b1
        embedding : 768
        tombstoned_at : nulo
    }
    class fuente["fuente : DbSource"] {
        id : 00c1
        kind : cli
        uri : cli:nota-postgres
    }
    class evidencia["evidencia : DbCognitiveObject"] {
        id : 00a2
        object_type : evidence
    }
    class enlace["enlace : DbCognitiveRelation"] {
        relation_type : EVIDENCES
        valid_from : 2026-07-21
        valid_to : nulo
    }
    nodo --> v1 : "versión 1"
    nodo --> v2 : "versión 2"
    v2 --> v1 : parent_version_id
    v1 --> fuente : source_id
    v2 --> fuente : source_id
    enlace --> evidencia : source_id
    enlace --> nodo : target_id`,
      basedOn: [
        "memory/src/infrastructure/database/models.py",
        "memory/src/config.py",
        "schemas/mindos_schemas/domain/object_type.py",
        "schemas/mindos_schemas/domain/relation_type.py",
        "schemas/mindos_schemas/domain/source.py",
      ],
    },
    {
      id: "1.9",
      slug: "paquetes",
      title: "Diagrama de paquetes",
      status: "existing",
      description:
        "Paquetes Python de memoria, agentes, Gateway, comunicaciones, MCP, código común y contratos. Los tipos del Dashboard están en el diagrama de clases.",
      svgs: [
        {
          src: "/diagrams/uml/generated/python/packages_memory.svg",
          caption: "Paquetes del servicio de memoria.",
        },
        {
          src: "/diagrams/uml/generated/python/packages_agents.svg",
          caption: "Paquetes del servicio de agentes.",
        },
        {
          src: "/diagrams/uml/generated/python/packages_gateway.svg",
          caption: "Paquetes del Gateway.",
        },
        {
          src: "/diagrams/uml/generated/python/packages_comms.svg",
          caption: "Paquetes de comunicaciones.",
        },
        {
          src: "/diagrams/uml/generated/python/packages_mcp_server.svg",
          caption: "Paquetes del servidor MCP.",
        },
        {
          src: "/diagrams/uml/generated/python/packages_common.svg",
          caption: "Paquetes compartidos de logging, ids y eventos.",
        },
        {
          src: "/diagrams/uml/generated/python/packages_schemas.svg",
          caption: "Paquetes de los contratos compartidos.",
        },
      ],
      basedOn: [
        "docs/uml/generated/python/packages_memory.puml",
        "docs/uml/generated/python/packages_agents.puml",
        "docs/uml/generated/python/packages_gateway.puml",
        "docs/uml/generated/python/packages_comms.puml",
        "docs/uml/generated/python/packages_mcp_server.puml",
        "docs/uml/generated/python/packages_common.puml",
        "docs/uml/generated/python/packages_schemas.puml",
      ],
    },
    {
      id: "1.10",
      slug: "estructura-compuesta",
      title: "Diagrama de estructura compuesta",
      status: "generated",
      description:
        "La flecha continua indica uso y la punteada indica realización del puerto. El chat usa ClaudePersonalAgent o DemoPersonalAgent y el grafo usa AnthropicLlm, OllamaLlm o MockLlm; la ejecución de una meta inyecta HttpReasoningRecorder y el grafo usa NoOpReasoningRecorder cuando no recibe otro.",
      mermaid: `flowchart LR
    subgraph entradas ["Entradas"]
        direction TB
        router["assistant_router"]
        grafo["PlannerExecutorReviewerGraph"]
    end
    subgraph orquestacion ["Orquestación"]
        direction TB
        planner["LlmPlanner"]
        reviewer["LlmReviewer"]
        executor["CapabilityExecutor"]
        toolbox["AssistantToolbox"]
    end
    subgraph puertos ["Puertos"]
        direction TB
        pap["PersonalAgentPort"]
        csp["ConversationStorePort"]
        mgp["MemoryGatewayPort"]
        llp["LlmPort"]
        rrp["ReasoningRecorderPort"]
        ap["ApprovalPort"]
        crp["CapabilityRegistryPort"]
    end
    subgraph adaptadores ["Adaptadores"]
        direction TB
        claude["ClaudePersonalAgent"]
        demo["DemoPersonalAgent"]
        conv["InMemoryConversationStore"]
        httpmem["HttpMemoryGateway"]
        anth["AnthropicLlm"]
        oll["OllamaLlm"]
        mock["MockLlm"]
        rec["HttpReasoningRecorder"]
        noop["NoOpReasoningRecorder"]
        appr["InMemoryApprovalStore"]
        reg["InMemoryCapabilityRegistry"]
    end
    router --> pap
    router --> csp
    grafo --> planner
    grafo --> reviewer
    grafo --> executor
    grafo --> rrp
    planner --> llp
    reviewer --> llp
    executor --> crp
    executor --> ap
    claude --> toolbox
    demo --> toolbox
    toolbox --> mgp
    claude -.-> pap
    demo -.-> pap
    conv -.-> csp
    httpmem -.-> mgp
    anth -.-> llp
    oll -.-> llp
    mock -.-> llp
    rec -.-> rrp
    noop -.-> rrp
    appr -.-> ap
    reg -.-> crp`,
      basedOn: [
        "agents/src/main.py",
        "agents/src/config.py",
        "agents/src/api/assistant_router.py",
        "agents/src/domain/planner/agent_graph.py",
        "agents/src/domain/planner/llm_planner.py",
        "agents/src/domain/planner/llm_reviewer.py",
        "agents/src/domain/executor/capability_executor.py",
        "agents/src/application/assistant/toolbox.py",
        "agents/src/application/ports/personal_agent.py",
        "agents/src/application/ports/conversation_store.py",
        "agents/src/application/ports/memory_gateway.py",
        "agents/src/application/ports/llm.py",
        "agents/src/application/ports/reasoning_recorder.py",
        "agents/src/application/ports/approval.py",
        "agents/src/application/registry/capability_registry_port.py",
        "agents/src/infrastructure/adapters/claude_personal_agent.py",
        "agents/src/infrastructure/adapters/demo_personal_agent.py",
        "agents/src/infrastructure/adapters/http_memory_gateway.py",
        "agents/src/infrastructure/adapters/in_memory_conversation_store.py",
        "agents/src/infrastructure/adapters/anthropic_llm.py",
        "agents/src/infrastructure/adapters/ollama_llm.py",
        "agents/src/infrastructure/adapters/mock_llm.py",
        "agents/src/infrastructure/adapters/http_reasoning_recorder.py",
        "agents/src/infrastructure/adapters/noop_reasoning_recorder.py",
        "agents/src/infrastructure/adapters/in_memory_approval_store.py",
        "agents/src/infrastructure/adapters/in_memory_capability_registry.py",
      ],
    },
    {
      id: "1.11",
      slug: "perfiles",
      title: "Diagrama de perfiles",
      status: "generated",
      description:
        "Estereotipos puerto, adaptador, servicio y contrato sobre clases de Agents. El código los expresa con clases abstractas y modelos Pydantic, sin un perfil UML publicado aparte.",
      mermaid: `classDiagram
    direction TB
    class PersonalAgentPort {
        <<puerto>>
        +stream_reply()
    }
    class MemoryGatewayPort {
        <<puerto>>
        +search_context()
        +ingest()
        +explain()
    }
    class LlmPort {
        <<puerto>>
        +generate()
        +chat()
    }
    class ReasoningRecorderPort {
        <<puerto>>
        +start_episode()
        +record_step()
        +close_episode()
    }
    class ClaudePersonalAgent {
        <<adaptador>>
    }
    class DemoPersonalAgent {
        <<adaptador>>
    }
    class HttpMemoryGateway {
        <<adaptador>>
    }
    class AnthropicLlm {
        <<adaptador>>
    }
    class OllamaLlm {
        <<adaptador>>
    }
    class MockLlm {
        <<adaptador>>
    }
    class HttpReasoningRecorder {
        <<adaptador>>
    }
    class NoOpReasoningRecorder {
        <<adaptador>>
    }
    class LlmPlanner {
        <<servicio>>
        +plan()
    }
    class AssistantToolbox {
        <<servicio>>
        +execute()
    }
    class PlannerExecutorReviewerGraph {
        <<servicio>>
    }
    class AssistantChatRequest {
        <<contrato>>
        +message
        +conversation_id
    }
    class ContextBundle {
        <<contrato>>
        +query
        +fragments
    }
    PersonalAgentPort <|.. ClaudePersonalAgent
    PersonalAgentPort <|.. DemoPersonalAgent
    MemoryGatewayPort <|.. HttpMemoryGateway
    LlmPort <|.. AnthropicLlm
    LlmPort <|.. OllamaLlm
    LlmPort <|.. MockLlm
    ReasoningRecorderPort <|.. HttpReasoningRecorder
    ReasoningRecorderPort <|.. NoOpReasoningRecorder
    ClaudePersonalAgent --> AssistantToolbox
    DemoPersonalAgent --> AssistantToolbox
    AssistantToolbox --> MemoryGatewayPort
    PlannerExecutorReviewerGraph --> ReasoningRecorderPort
    LlmPlanner --> LlmPort
    HttpMemoryGateway ..> ContextBundle : "POST /api/v1/memory/context"
    note for AssistantChatRequest "Cuerpo de POST /api/v1/agents/assistant/chat"`,
      basedOn: [
        "agents/src/application/ports/personal_agent.py",
        "agents/src/application/ports/memory_gateway.py",
        "agents/src/application/ports/llm.py",
        "agents/src/application/ports/reasoning_recorder.py",
        "agents/src/infrastructure/adapters/claude_personal_agent.py",
        "agents/src/infrastructure/adapters/demo_personal_agent.py",
        "agents/src/infrastructure/adapters/http_memory_gateway.py",
        "agents/src/infrastructure/adapters/anthropic_llm.py",
        "agents/src/infrastructure/adapters/ollama_llm.py",
        "agents/src/infrastructure/adapters/mock_llm.py",
        "agents/src/infrastructure/adapters/http_reasoning_recorder.py",
        "agents/src/infrastructure/adapters/noop_reasoning_recorder.py",
        "agents/src/application/assistant/toolbox.py",
        "agents/src/domain/planner/llm_planner.py",
        "agents/src/domain/planner/agent_graph.py",
        "schemas/mindos_schemas/api/v1/assistant_dto.py",
        "schemas/mindos_schemas/api/v1/memory_dto.py",
      ],
    },
    {
      id: "1.12",
      slug: "comunicacion",
      title: "Diagrama de comunicación",
      status: "generated",
      description:
        "Turno del asistente en el que Claude pide search_memory y Agents consulta Memory en directo, con claude-sonnet-5-5 como modelo por defecto. Si la conversación ya tiene un turno en curso, Agents responde 409.",
      mermaid: `flowchart LR
    dash["Dashboard<br/>(Next.js)"]
    gw["Gateway<br/>(FastAPI)"]
    ag["Agents<br/>(FastAPI)"]
    claude["API de Claude"]
    mem["Memory<br/>(FastAPI)"]
    dash -->|"1. POST /api/v1/agents/assistant/chat"| gw
    gw -->|"2. proxy SSE"| ag
    ag -->|"3. SSE conversation"| gw
    gw -->|"4. SSE conversation"| dash
    ag -->|"5. beta.messages.stream"| claude
    claude -->|"6. tool_use search_memory"| ag
    ag -->|"7. POST /api/v1/memory/context"| mem
    mem -->|"8. ContextBundle"| ag
    ag -->|"9. tool_result"| claude
    claude -->|"10. deltas de texto"| ag
    ag -->|"11. SSE text, done"| gw
    gw -->|"12. SSE text, done"| dash`,
      basedOn: [
        "dashboard/src/lib/assistant-client.ts",
        "gateway/src/main.py",
        "agents/src/api/assistant_router.py",
        "agents/src/main.py",
        "agents/src/config.py",
        "agents/src/infrastructure/adapters/claude_personal_agent.py",
        "agents/src/infrastructure/adapters/http_memory_gateway.py",
        "agents/src/application/assistant/toolbox.py",
        "agents/src/application/ports/personal_agent.py",
        "memory/src/main.py",
      ],
    },
    {
      id: "1.13",
      slug: "tiempos",
      title: "Diagrama de tiempos",
      status: "generated",
      description:
        "Línea de tiempo del turno en el que Claude pide buscar en la memoria y Memory arma el contexto. Los intervalos son estimaciones en milisegundos.",
      mermaid: `gantt
    dateFormat x
    axisFormat %S
    section Dashboard
    Enviar mensaje :t1, 0, 40
    section Gateway
    Validar sesión :t2, 40, 110
    section Agents
    Anunciar conversación :t3, 110, 150
    section Claude
    Pedir búsqueda :t4, 150, 1100
    section Memory
    Armar contexto :t5, 1100, 1700
    section Claude
    Redactar respuesta :t6, 1700, 3400
    section Agents
    Cerrar turno :t7, 3400, 3460`,
      basedOn: [
        "dashboard/src/lib/assistant-client.ts",
        "gateway/src/main.py",
        "agents/src/api/assistant_router.py",
        "agents/src/infrastructure/adapters/claude_personal_agent.py",
        "agents/src/application/assistant/toolbox.py",
        "agents/src/infrastructure/adapters/http_memory_gateway.py",
        "memory/src/main.py",
      ],
    },
    {
      id: "1.14",
      slug: "interacciones",
      title: "Diagrama global de interacciones",
      status: "generated",
      description:
        "Recorrido desde la captura por CLI, REST o WhatsApp hasta la explicación de un nodo. Memory lee com.mindos.communication.message.received en mindos.comms y llama a la ingesta dentro del mismo proceso; el enlace exige parecido de al menos 0.65 y confirmación del LLM, y la consulta y la explicación son lecturas posteriores.",
      mermaid: `flowchart TB
    ini(["Inicio"]) --> e1[/"Captura CLI, REST o WhatsApp"/]
    e1 --> p1["Publicar message.received<br/>en mindos.comms"]
    p1 --> d1{"¿Hay adjunto?"}
    d1 -->|Sí| p2["Extraer texto<br/>(OCR o STT)"]
    d1 -->|No| d2{"¿Hay texto?"}
    p2 --> d2
    d2 -->|No| f1(["Fin: descartado"])
    d2 -->|Sí| p3["Ingerir nota<br/>POST /api/v1/memory/ingest"]
    p3 --> d3{"¿Enlace confirmado?"}
    d3 -->|Sí| p4["Crear relación<br/>POST /api/v1/memory/relation"]
    d3 -->|No| d4{"¿Es pregunta?"}
    p4 --> d4
    d4 -->|Sí| p5["Ejecutar meta<br/>POST /api/v1/agents/execute"]
    d4 -->|No| a1(("A"))
    p5 --> a2(("A"))
    a0(("A")) --> p6["Consultar contexto<br/>POST /api/v1/memory/context"]
    p6 --> p7["Explicar nodo<br/>GET /api/v1/thinking/explain/{node_id}"]
    p7 --> fin(["Fin"])`,
      basedOn: [
        "comms/src/config.py",
        "comms/src/main.py",
        "comms/src/cli.py",
        "comms/src/infrastructure/adapters/event_bus_inbound_handler.py",
        "schemas/mindos_schemas/events/v1/communication_events.py",
        "memory/src/main.py",
        "memory/src/config.py",
        "memory/src/application/services/ingestion_pipeline.py",
        "memory/src/application/services/context_builder.py",
        "memory/src/application/services/explainability.py",
        "memory/src/api/thinking_router.py",
        "agents/src/main.py",
      ],
    },
  ],
};
