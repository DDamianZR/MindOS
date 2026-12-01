import type { DiagramCategory } from "./types";

export const procesos: DiagramCategory = {
  id: "4",
  slug: "procesos",
  title: "Procesos y lógica",
  summary:
    "Recorridos completos de un dato o una petición: desde que entra por un canal hasta que queda guardado o respondido.",
  diagrams: [
    {
      id: "4.1",
      slug: "procesos-de-negocio",
      title: "Diagrama de procesos de negocio (BPMN)",
      status: "generated",
      description:
        "Captura de una nota enviada por WhatsApp hasta su registro como conocimiento versionado. El adaptador ignora los mensajes sin texto ni adjunto, como reacciones y confirmaciones de lectura.",
      basedOn: [
        "whatsapp/src/index.js",
        "whatsapp/src/comms_client.js",
        "whatsapp/src/message_utils.js",
        "comms/src/main.py",
        "comms/src/infrastructure/adapters/event_bus_inbound_handler.py",
        "memory/src/application/services/ingestion_pipeline.py",
        "memory/src/main.py",
      ],
      plantuml: "docs/diagramas/src/procesos/4.1-procesos-de-negocio.puml",
      svgs: [{ src: "/diagrams/catalogo/4.1-procesos-de-negocio.svg", caption: "Carriles: Usuario, Adaptador WhatsApp, Comms, Redis y Memory." }],
    },
    {
      id: "4.2",
      slug: "flujo-de-datos",
      title: "Diagrama de flujo de datos (DFD)",
      status: "generated",
      description:
        "DFD de nivel 1 en notación Yourdon: entidades externas, procesos numerados y almacenes. El Gateway no aparece porque solo enruta peticiones y no transforma datos.",
      basedOn: [
        "plan/README.md",
        "comms/src/main.py",
        "memory/src/main.py",
        "memory/src/application/services/ingestion_pipeline.py",
        "agents/src/main.py",
        "agents/src/infrastructure/adapters/claude_personal_agent.py",
        "whatsapp/src/index.js",
      ],
      mermaid: `flowchart LR
  usuario["Usuario"]
  whatsapp["WhatsApp"]
  p1(("1.0<br/>Capturar"))
  p2(("2.0<br/>Ingerir"))
  p3(("3.0<br/>Consultar"))
  p4(("4.0<br/>Notificar"))
  d1[("D1 Conocimiento")]
  d2[("D2 Eventos")]
  d3[("D3 Adjuntos")]
  ollama["Ollama"]
  claude["API de Claude"]
  usuario -->|mensaje| whatsapp
  whatsapp -->|mensaje| p1
  p1 -->|message.received| d2
  d2 -->|evento| p2
  p2 -->|texto| ollama
  ollama -->|embedding| p2
  p2 -->|nodo y versión| d1
  p2 -->|archivo| d3
  p2 -->|pregunta| p3
  usuario -->|pregunta| p3
  d1 -->|fragmentos| p3
  p3 -->|prompt| claude
  claude -->|respuesta| p3
  p3 -->|respuesta| usuario
  p3 -->|aviso| p4
  p4 -->|texto| whatsapp`,
    },
    {
      id: "4.3",
      slug: "diagrama-de-flujo",
      title: "Diagrama de flujo (Flowchart)",
      status: "generated",
      description:
        "Turno del asistente. Las herramientas de una misma ronda se ejecutan en paralelo; cualquier falla revierte el turno completo, y una entrada JSON ilegible se reintenta hasta dos veces.",
      basedOn: [
        "agents/src/infrastructure/adapters/claude_personal_agent.py",
        "agents/src/application/assistant/toolbox.py",
        "agents/src/application/ports/personal_agent.py",
      ],
      mermaid: `flowchart TB
  ini(["Inicio"]) --> e1[/"Mensaje del usuario"/]
  e1 --> p1["Solicitar respuesta<br/>en streaming"]
  a0(("A")) --> p1
  p1 --> d1{"¿Error de la API?"}
  d1 -->|Sí| x1(("E"))
  d1 -->|No| d2{"¿JSON legible?"}
  d2 -->|No| d3{"¿Reintentos ≤ 2?"}
  d3 -->|Sí| a1(("A"))
  d3 -->|No| x2(("E"))
  d2 -->|Sí| d4{"stop_reason"}
  d4 -->|refusal| x3(("E"))
  d4 -->|pause_turn| a2(("A"))
  d4 -->|sin herramientas| p8["Guardar respuesta"]
  d4 -->|tool_use| d5{"¿Cortada por<br/>max_tokens?"}
  d5 -->|Sí| x4(("E"))
  d5 -->|No| d6{"¿Rondas < máximo?"}
  d6 -->|No| x5(("E"))
  d6 -->|Sí| p5["Ejecutar herramientas<br/>en paralelo"]
  p5 --> p6["Anexar resultados<br/>al historial"]
  p6 --> a3(("A"))
  p8 --> s8[/"Evento done"/] --> fin(["Fin"])
  x0(("E")) --> p9["Revertir turno"]
  p9 --> s9[/"Evento error"/] --> finError(["Fin: turno fallido"])`,
    },
    {
      id: "4.4",
      slug: "diagrama-de-carriles",
      title: "Diagrama de carriles (Swimlane)",
      status: "generated",
      description:
        "Aprobación humana de una capacidad sensible. El grafo del agente queda en pausa hasta que el usuario resuelve la solicitud, y el resultado se registra en la traza del episodio.",
      basedOn: [
        "agents/src/domain/executor/capability_executor.py",
        "agents/src/domain/planner/agent_graph.py",
        "agents/src/api/approvals_router.py",
        "agents/src/application/ports/approval.py",
        "dashboard/src/lib/api-client.ts",
        "comms/src/main.py",
      ],
      plantuml: "docs/diagramas/src/procesos/4.4-diagrama-de-carriles.puml",
      svgs: [{ src: "/diagrams/catalogo/4.4-diagrama-de-carriles.svg", caption: "Carriles: Usuario, Dashboard, Agents, Comms y Memory." }],
    },
    {
      id: "4.5",
      slug: "arbol-de-decisiones",
      title: "Árbol de decisiones",
      status: "generated",
      description:
        "Decisiones de la ingesta sobre un evento de captura. El pipeline registra todo como note, por lo que la verificación de contradicciones (solo para fact e hypothesis) no se activa en este flujo.",
      basedOn: [
        "memory/src/application/services/ingestion_pipeline.py",
        "memory/src/main.py",
        "memory/src/application/services/contradiction_detector.py",
        "schemas/mindos_schemas/api/v1/memory_dto.py",
      ],
      mermaid: `flowchart TB
  ini(["Inicio"]) --> e1[/"message.received"/]
  e1 --> d1{"¿Evento legible?"}
  d1 -->|No| f1(["Fin: descartado"])
  d1 -->|Sí| d2{"¿Hay adjunto?"}
  d2 -->|Sí| p1["Extraer texto<br/>(OCR o STT)"]
  d2 -->|No| p2["Tomar texto del mensaje"]
  p1 --> d3{"¿Hay texto?"}
  p2 --> d3
  d3 -->|No| f2(["Fin: descartado"])
  d3 -->|Sí| p3["Ingerir como note"]
  p3 --> d4{"¿Duplicado activo?"}
  d4 -->|Sí| p4["Crear nodo y<br/>relación DUPLICATE_OF"]
  d4 -->|No| p5["Crear nodo"]
  p4 --> d5{"Tipo de objeto"}
  p5 --> d5
  d5 -->|fact, hypothesis| p6["Verificar contradicción<br/>con el LLM"]
  d5 -->|otro| p7["Proponer enlaces"]
  p6 --> p7
  p7 --> d6{"¿Es pregunta?"}
  d6 -->|Sí| p8["POST /api/v1/agents/execute"]
  d6 -->|No| fin(["Fin"])
  p8 --> fin`,
    },
    {
      id: "4.6",
      slug: "diagrama-sipoc",
      title: "Diagrama SIPOC",
      status: "generated",
      description:
        "SIPOC de la ingesta de un mensaje. El evento knowledge.created se publica aunque por ahora ningún servicio lo consume.",
      basedOn: [
        "memory/src/application/services/ingestion_pipeline.py",
        "memory/src/main.py",
        "schemas/mindos_schemas/events/v1/communication_events.py",
        "schemas/mindos_schemas/events/v1/memory_events.py",
        "comms/src/main.py",
      ],
      mermaid: `flowchart LR
  subgraph S ["S: Proveedores"]
    direction TB
    s1["Usuario"]
    s2["WhatsApp, CLI, REST"]
  end
  subgraph I ["I: Entradas"]
    direction TB
    i1["Texto"]
    i2["Adjunto (base64)"]
    i3["Metadatos del canal"]
  end
  subgraph P ["P: Proceso"]
    direction TB
    p1["1. Resolver adjunto"] --> p2["2. Ingerir y deduplicar"]
    p2 --> p3["3. Proponer enlaces"] --> p4["4. Clasificar pregunta"]
  end
  subgraph O ["O: Salidas"]
    direction TB
    o1["Nodo versionado"]
    o2["knowledge.created"]
    o3["Relaciones"]
  end
  subgraph C ["C: Clientes"]
    direction TB
    c1["Usuario"]
    c2["Agents"]
  end
  S --> I --> P --> O --> C`,
    },
  ],
};
