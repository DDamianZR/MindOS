import type { DiagramCategory } from "./types";

export const uxUi: DiagramCategory = {
  id: "5",
  slug: "ux-ui",
  title: "UX/UI",
  summary:
    "Entrada a la consola, agrupación del menú y recorrido desde una captura hasta una respuesta con fuentes.",
  diagrams: [
    {
      id: "5.1",
      slug: "user-flow",
      title: "User Flow",
      status: "generated",
      description:
        "Recorrido desde abrir la consola hasta seguir una fuente de la respuesta. Si la consola publicada apunta a un Gateway en localhost, el formulario no llama al login; las fuentes de memoria abren /explain y las fuentes web, su URL.",
      basedOn: [
        "dashboard/src/app/page.tsx",
        "dashboard/src/app/login/page.tsx",
        "dashboard/src/app/(dashboard)/layout.tsx",
        "dashboard/src/app/(dashboard)/assistant/page.tsx",
        "dashboard/src/lib/auth.tsx",
        "dashboard/src/lib/api-client.ts",
        "dashboard/src/lib/assistant-client.ts",
        "dashboard/src/components/assistant/AnswerProse.tsx",
        "dashboard/src/components/assistant/Marginalia.tsx",
        "gateway/src/main.py",
      ],
      mermaid: `flowchart TB
  ini(["Inicio"]) --> d1{"¿Hay sesión?"}
  d1 -->|Sí| pInicio["Abrir /inicio"]
  d1 -->|No| e1[/"Usuario y contraseña"/]
  a0(("A")) --> e1
  e1 --> pLogin["POST /api/v1/auth/login"]
  pLogin --> d2{"¿Sesión creada?"}
  d2 -->|No| pErr["Mostrar error"]
  pErr --> a1(("A"))
  d2 -->|Sí| pFrom["Abrir from o /inicio"]
  pFrom --> pAsis["Abrir /assistant"]
  pInicio --> pAsis
  pAsis --> e2[/"Mensaje"/]
  b0(("B")) --> e2
  e2 --> pSend["POST /api/v1/agents/assistant/chat<br/>(SSE)"]
  pSend --> pEstado["Mostrar estado<br/>(leyendo, pensando o herramienta)"]
  pEstado --> d3{"¿Turno completo?"}
  d3 -->|No| pRetry["Reintentar envío"]
  pRetry --> b1(("B"))
  d3 -->|Sí| pResp["Mostrar respuesta<br/>y fuentes"]
  pResp --> pCita["Abrir cita<br/>(/explain)"]
  pCita --> fin(["Fin"])`,
    },
    {
      id: "5.2",
      slug: "sitemap",
      title: "Sitemap",
      status: "generated",
      description:
        "Árbol de rutas públicas y de las secciones del menú. Compartir hace POST /api/share-target; si el service worker aún no está activo, la ruta redirige a /capture y el contenido no se conserva.",
      basedOn: [
        "dashboard/src/components/TopNav.tsx",
        "dashboard/src/app/page.tsx",
        "dashboard/src/app/login/page.tsx",
        "dashboard/src/app/(dashboard)/layout.tsx",
        "dashboard/src/app/(dashboard)/inicio/page.tsx",
        "dashboard/src/app/(dashboard)/routines/page.tsx",
        "dashboard/src/app/(dashboard)/diagrams/page.tsx",
        "dashboard/src/app/manifest.ts",
        "dashboard/public/sw.js",
        "dashboard/src/app/api/share-target/route.ts",
        "dashboard/src/app/(dashboard)/assistant/page.tsx",
        "dashboard/src/app/(dashboard)/search/page.tsx",
        "dashboard/src/app/(dashboard)/graph/page.tsx",
        "dashboard/src/app/(dashboard)/timeline/page.tsx",
        "dashboard/src/app/(dashboard)/capture/page.tsx",
        "dashboard/src/app/(dashboard)/explain/page.tsx",
        "dashboard/src/app/(dashboard)/cognitive/page.tsx",
        "dashboard/src/app/(dashboard)/contradictions/page.tsx",
        "dashboard/src/app/(dashboard)/approvals/page.tsx",
      ],
      mermaid: `flowchart TB
  mindos["MindOS"] --> publico["Público"]
  mindos --> privado["Con sesión"]
  publico --> raiz["/<br/>/inicio o /login"]
  publico --> login["/login"]
  privado --> inicio["/inicio<br/>Inicio"]
  privado --> asistente["/assistant<br/>Asistente"]
  privado --> memoria["Memoria"]
  memoria --> buscar["/search<br/>Buscar"]
  memoria --> grafo["/graph<br/>Grafo"]
  memoria --> tiempo["/timeline<br/>Línea de tiempo"]
  memoria --> capturar["/capture<br/>Capturar"]
  privado --> pensamiento["Pensamiento"]
  pensamiento --> razonar["/explain<br/>Razonamiento"]
  pensamiento --> preguntas["/cognitive<br/>Siete preguntas"]
  pensamiento --> contras["/contradictions<br/>Contradicciones"]
  privado --> agentes["Agentes"]
  agentes --> rutinas["/routines<br/>Rutinas"]
  agentes --> aprobaciones["/approvals<br/>Aprobaciones"]
  privado --> diagramas["/diagrams<br/>Diagramas"]
  pwa["PWA<br/>(start_url)"] --> capturar
  compartir["POST /api/share-target"] --> capturar`,
    },
    {
      id: "5.3",
      slug: "wireflow",
      title: "Wireflow",
      status: "generated",
      description:
        "Pantallas del menú y los saltos propios de cada una: citas, ficha, la séptima pregunta, compartir y la cola sin red. La cola en IndexedDB solo guarda el envío que no llega a completarse; un error del Gateway se muestra y no se reintenta solo.",
      basedOn: [
        "dashboard/src/components/TopNav.tsx",
        "dashboard/src/app/login/page.tsx",
        "dashboard/src/app/(dashboard)/layout.tsx",
        "dashboard/src/app/(dashboard)/inicio/page.tsx",
        "dashboard/src/app/(dashboard)/assistant/page.tsx",
        "dashboard/src/app/(dashboard)/search/page.tsx",
        "dashboard/src/app/(dashboard)/graph/page.tsx",
        "dashboard/src/app/(dashboard)/timeline/page.tsx",
        "dashboard/src/app/(dashboard)/capture/page.tsx",
        "dashboard/src/app/(dashboard)/explain/page.tsx",
        "dashboard/src/app/(dashboard)/cognitive/page.tsx",
        "dashboard/src/app/(dashboard)/contradictions/page.tsx",
        "dashboard/src/app/(dashboard)/approvals/page.tsx",
        "dashboard/src/app/(dashboard)/routines/page.tsx",
        "dashboard/src/app/(dashboard)/diagrams/page.tsx",
        "dashboard/src/components/NodeDetailPanel.tsx",
        "dashboard/src/components/assistant/Marginalia.tsx",
        "dashboard/public/sw.js",
        "dashboard/src/lib/offline-queue.ts",
      ],
      mermaid: `flowchart TB
  login["Login<br/>Usuario y contraseña"] -->|sesión| menu["Menú"]
  menu --> inicio["Inicio<br/>Cifras y accesos"]
  menu --> asistente["Asistente<br/>Frases y fuentes"]
  menu --> buscar["Buscar<br/>Consulta y ficha"]
  menu --> grafo["Grafo<br/>Vecinos de un nodo"]
  menu --> tiempo["Línea de tiempo<br/>Versiones"]
  menu --> capturar["Capturar<br/>Nota o archivo"]
  menu --> razonar["Razonamiento<br/>Nodo o episodio"]
  menu --> preguntas["Siete preguntas<br/>Seis consultas"]
  menu --> contras["Contradicciones<br/>Barrido o tema"]
  menu --> rutinas["Rutinas<br/>Lista y activación"]
  menu --> aprobaciones["Aprobaciones<br/>Aprobar o rechazar"]
  menu --> diagramas["Diagramas<br/>Catálogo"]
  asistente -->|cita| razonar
  buscar -->|ficha| razonar
  grafo -->|ficha| razonar
  preguntas -->|conclusión| razonar
  compartir["Otra aplicación"] -->|texto o archivo| capturar
  capturar -->|sin red| cola[("IndexedDB")]
  cola -->|conexión| capturar`,
    },
    {
      id: "5.4",
      slug: "customer-journey-map",
      title: "Customer Journey Map",
      status: "generated",
      description:
        "Recorrido de instalar la consola, compartir una nota y recuperarla después con el asistente. La puntuación más baja es instalar e iniciar sesión; sin red la captura queda en IndexedDB hasta que Capturar vuelve a tener conexión.",
      basedOn: [
        "dashboard/src/app/manifest.ts",
        "dashboard/public/sw.js",
        "dashboard/src/app/api/share-target/route.ts",
        "dashboard/src/app/(dashboard)/capture/page.tsx",
        "dashboard/src/lib/offline-queue.ts",
        "dashboard/src/app/(dashboard)/assistant/page.tsx",
        "dashboard/src/components/assistant/Marginalia.tsx",
        "dashboard/src/components/ServiceWorkerRegistration.tsx",
      ],
      mermaid: `journey
    title Capturar y recuperar
    section Hoy
      Instalar e iniciar sesión: 3: Usuario
      Compartir nota o archivo: 5: Usuario
      Ver la captura: 5: Usuario
      Enviar al volver la red: 4: Usuario
    section Semanas después
      Preguntar al asistente: 5: Usuario
      Abrir la cita: 5: Usuario`,
    },
    {
      id: "5.5",
      slug: "service-blueprint",
      title: "Service Blueprint",
      status: "generated",
      description:
        "Turno del asistente desde el compositor hasta la cita en /explain. El contexto de Memory mezcla similitud vectorial, expansión por el grafo y reranking; la prosa la escribe la API de Claude solo si el proveedor efectivo es anthropic y, si no, es un texto fijo.",
      basedOn: [
        "dashboard/src/app/(dashboard)/assistant/page.tsx",
        "dashboard/src/lib/assistant-client.ts",
        "dashboard/src/components/assistant/Marginalia.tsx",
        "gateway/src/main.py",
        "agents/src/main.py",
        "agents/src/api/assistant_router.py",
        "agents/src/application/assistant/toolbox.py",
        "agents/src/infrastructure/adapters/http_memory_gateway.py",
        "agents/src/infrastructure/adapters/claude_personal_agent.py",
        "agents/src/infrastructure/adapters/demo_personal_agent.py",
        "memory/src/main.py",
        "memory/src/infrastructure/vector/pgvector.py",
        "plan/08-asistente-personal-claude.md",
        "infra/docker-compose.yml",
      ],
      plantuml: "docs/diagramas/src/ux-ui/5.5-service-blueprint.puml",
      svgs: [
        {
          src: "/diagrams/catalogo/5.5-service-blueprint.svg",
          caption:
            "Carriles: Usuario, Dashboard, Gateway, Agents, Memory, Ollama, PostgreSQL y API de Claude.",
        },
      ],
    },
    {
      id: "5.6",
      slug: "storyboard",
      title: "Storyboard",
      status: "generated",
      description:
        "Escenas de compartir un contenido y volver a encontrarlo citado. El service worker conserva título, texto y enlace en un solo campo, y como mucho el primer archivo.",
      basedOn: [
        "dashboard/src/app/manifest.ts",
        "dashboard/public/sw.js",
        "dashboard/src/app/(dashboard)/capture/page.tsx",
        "dashboard/src/lib/offline-queue.ts",
        "dashboard/src/app/(dashboard)/assistant/page.tsx",
        "dashboard/src/components/assistant/AnswerProse.tsx",
        "dashboard/src/components/assistant/Marginalia.tsx",
      ],
      mermaid: `timeline
    title Capturar y recuperar
    section En el momento
        Compartir : Texto, enlace o archivo
        Capturar : Nota lista para guardar
        Esperar : Cola en IndexedDB
    section Semanas después
        Preguntar : Búsqueda en lo guardado
        Citar : Fuente de la respuesta
        Seguir : Abrir /explain`,
    },
    {
      id: "5.7",
      slug: "navegacion",
      title: "Diagrama de navegación",
      status: "generated",
      description:
        "Pasos entre la raíz, el login y las vistas del menú. El mismo menú acompaña a todas las vistas autenticadas, y el logo enlaza con /inicio.",
      basedOn: [
        "dashboard/src/components/TopNav.tsx",
        "dashboard/src/app/page.tsx",
        "dashboard/src/app/login/page.tsx",
        "dashboard/src/app/(dashboard)/layout.tsx",
        "dashboard/src/app/(dashboard)/inicio/page.tsx",
        "dashboard/src/app/(dashboard)/routines/page.tsx",
        "dashboard/src/app/(dashboard)/diagrams/page.tsx",
        "dashboard/src/lib/auth.tsx",
        "dashboard/src/app/manifest.ts",
        "dashboard/public/sw.js",
        "dashboard/src/components/assistant/AnswerProse.tsx",
        "dashboard/src/components/assistant/Marginalia.tsx",
        "dashboard/src/components/NodeDetailPanel.tsx",
        "dashboard/src/app/(dashboard)/cognitive/page.tsx",
      ],
      mermaid: `flowchart TB
  raiz["/"] --> d1{"¿Hay sesión?"}
  d1 -->|Sí| inicio["/inicio"]
  d1 -->|No| login["/login"]
  a0(("A")) --> login
  login -->|sin from| inicio
  login -->|from| destino["Vista de origen"]
  logo["Logo"] --> inicio
  inicio --> asistente["/assistant"]
  inicio --> buscar["/search"]
  inicio --> grafo["/graph"]
  inicio --> tiempo["/timeline"]
  inicio --> capturar["/capture"]
  b0(("B")) --> capturar
  inicio --> razonar["/explain"]
  inicio --> preguntas["/cognitive"]
  inicio --> contras["/contradictions"]
  inicio --> rutinas["/routines"]
  inicio --> aprobaciones["/approvals"]
  inicio --> diagramas["/diagrams"]
  asistente -->|cita| razonar
  buscar -->|ficha| razonar
  grafo -->|ficha| razonar
  preguntas -->|conclusión| razonar
  guard["Ruta privada"] -->|from| a1(("A"))
  salir["Cerrar sesión"] -->|from| a2(("A"))
  pwa["PWA<br/>(start_url)"] --> b1(("B"))
  compartir["Compartir"] --> b2(("B"))`,
    },
    {
      id: "5.8",
      slug: "arquitectura-de-informacion",
      title: "Diagrama de arquitectura de información",
      status: "generated",
      description:
        "Jerarquía de las vistas con la misma agrupación que el menú. La aplicación instalada arranca en /capture, y compartir solo entrega el contenido si el service worker ya interceptó la petición.",
      basedOn: [
        "dashboard/src/components/TopNav.tsx",
        "dashboard/src/app/(dashboard)/assistant/page.tsx",
        "dashboard/src/components/assistant/Marginalia.tsx",
        "dashboard/src/app/manifest.ts",
        "dashboard/src/app/(dashboard)/capture/page.tsx",
        "dashboard/src/app/(dashboard)/cognitive/page.tsx",
        "dashboard/public/sw.js",
      ],
      mermaid: `mindmap
  root((MindOS))
    Inicio
    Asistente
      Conversación
      Fuentes
    Memoria
      Buscar
      Grafo
      Línea de tiempo
      Capturar
        App instalada
        Compartir
    Pensamiento
      Razonamiento
      Siete preguntas
      Contradicciones
    Agentes
      Rutinas
      Aprobaciones
    Diagramas`,
    },
  ],
};
