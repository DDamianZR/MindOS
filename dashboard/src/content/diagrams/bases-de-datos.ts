import type { DiagramCategory } from "./types";

const basedOnSchema = [
  "memory/src/infrastructure/database/models.py",
  "memory/src/config.py",
  "memory/alembic/versions/0001_initial_schema.py",
  "memory/alembic/versions/0002_cognitive_fields.py",
  "memory/alembic/versions/0003_provenance.py",
  "memory/alembic/versions/0004_thinking_graph.py",
];

const basedOnAgents = [
  "agents/src/infrastructure/database/models.py",
  "agents/alembic/versions/0001_agent_tables.py",
  "agents/alembic/versions/0002_usage_routine.py",
];

export const basesDeDatos: DiagramCategory = {
  id: "2",
  slug: "bases-de-datos",
  title: "Bases de datos",
  summary:
    "Esquema de Postgres compartido por Memory y Agents: conocimiento versionado, procedencia, razonamiento y estado del asistente.",
  diagrams: [
    {
      id: "2.1",
      slug: "entidad-relacion",
      title: "Diagrama entidad-relación (ERD)",
      status: "existing",
      description:
        "Muestra las siete tablas de Memory definidas en Alembic 0001 a 0004, con sus claves e índices. La cita de un paso a un nodo queda en jsonb, sin clave foránea.",
      svgs: [
        {
          src: "/diagrams/uml/estructura/er-base-de-datos.svg",
          caption: "Tablas, claves e índices de Alembic 0001 a 0004.",
        },
      ],
      basedOn: ["docs/uml/src/estructura/er-base-de-datos.puml", ...basedOnSchema],
    },
    {
      id: "2.2",
      slug: "esquema-relacional",
      title: "Diagrama de esquema relacional",
      status: "generated",
      description:
        "Recoge las tablas de Memory y de Agents con el tipo de cada columna, las claves y el índice de cada acceso. La cita de un paso a un nodo, igual que la conversación, la rutina y la ejecución de un turno, se guarda sin clave foránea.",
      mermaid: `erDiagram
    direction TB
    knowledge_nodes ||--o{ knowledge_node_versions : versiones
    knowledge_node_versions |o--o{ knowledge_node_versions : "versión anterior"
    sources |o--o{ knowledge_node_versions : procedencia
    knowledge_nodes ||--o{ relations : origen
    knowledge_nodes ||--o{ relations : destino
    reasoning_episodes ||--o{ reasoning_steps : pasos
    reasoning_steps }o--o{ knowledge_nodes : citas
    agent_routines ||--o{ agent_routine_runs : ejecuciones
    agent_conversations |o--o{ agent_usage_turns : referencia
    agent_routines |o--o{ agent_usage_turns : referencia
    agent_routine_runs |o--o{ agent_usage_turns : referencia

    knowledge_nodes {
        uuid id PK
        varchar object_type
        timestamptz created_at
    }
    knowledge_node_versions {
        uuid id PK
        uuid node_id FK "ON DELETE CASCADE, ix_versions_active si tombstoned_at es nulo"
        int version "uidx_node_version"
        varchar title
        varchar content
        vector embedding "768, nulo, ix_versions_embedding"
        jsonb metadata
        timestamptz created_at "ix_versions_created_at"
        varchar author
        uuid parent_version_id FK "nulo, sin ON DELETE"
        float confidence
        float importance
        varchar status
        jsonb evidence
        float salience
        timestamptz tombstoned_at "nulo"
        uuid source_id FK "nulo, sin ON DELETE"
    }
    sources {
        uuid id PK
        varchar kind "ix_sources_kind_uri"
        varchar uri "nulo"
        varchar raw_ref "nulo"
        timestamptz captured_at
        jsonb metadata
    }
    relations {
        uuid source_id PK, FK "ON DELETE CASCADE, ix_relations_source_active si valid_to es nulo"
        uuid target_id PK, FK "ON DELETE CASCADE"
        varchar relation_type PK
        timestamptz valid_from PK
        timestamptz valid_to "nulo"
        jsonb metadata
    }
    knowledge_event_log {
        uuid event_id PK
        varchar event_type
        jsonb payload
        timestamptz logged_at
    }
    reasoning_episodes {
        uuid id PK
        varchar goal
        uuid correlation_id "ix_reasoning_episodes_correlation"
        varchar agent
        varchar status
        timestamptz started_at
        timestamptz ended_at "nulo"
        varchar final_output "nulo"
    }
    reasoning_steps {
        uuid id PK
        uuid episode_id FK "ON DELETE CASCADE, ix_reasoning_steps_episode"
        int step_index
        varchar kind
        varchar input "nulo"
        varchar output "nulo"
        varchar capability_name "nulo"
        bool approved "nulo"
        varchar feedback "nulo"
        timestamptz created_at
        jsonb knowledge_refs "sin clave foránea, ix_reasoning_steps_knowledge_refs"
    }
    agent_conversations {
        varchar id PK "varchar(36)"
        text started_at_label
        jsonb messages
        jsonb transcript
        timestamptz created_at
        timestamptz updated_at
    }
    agent_routines {
        varchar id PK "varchar(36)"
        varchar title
        text prompt
        varchar schedule
        text schedule_description
        varchar timezone
        varchar status "ix_agent_routines_status_next_run"
        varchar created_by
        timestamptz created_at
        timestamptz next_run_at "nulo"
        timestamptz last_run_at "nulo"
        int runs_count
    }
    agent_routine_runs {
        varchar id PK "varchar(36)"
        varchar routine_id FK "sin ON DELETE, ix_agent_routine_runs_routine_started, uq_agent_routine_runs_one_running"
        timestamptz started_at
        timestamptz finished_at "nulo"
        varchar status "predicado del índice único"
        text output
    }
    agent_usage_turns {
        varchar id PK "varchar(36)"
        varchar conversation_id "varchar(36), sin clave foránea"
        timestamptz at "ix_agent_usage_turns_at"
        bool ok
        float duration_seconds
        jsonb tools
        int input_tokens
        int output_tokens
        int cache_read_input_tokens
        int cache_creation_input_tokens
        varchar routine_id "nulo, sin clave foránea, ix_agent_usage_turns_routine_id"
        varchar run_id "nulo, sin clave foránea"
    }`,
      basedOn: [...basedOnSchema, ...basedOnAgents],
    },
    {
      id: "2.3",
      slug: "modelo-conceptual",
      title: "Modelo conceptual de datos",
      status: "generated",
      description:
        "Presenta los conceptos persistidos, sin tipos ni nombres de tabla. El registro de eventos queda aislado, y el turno de uso solo conserva identificadores de conversación, rutina y ejecución.",
      mermaid: `classDiagram
    direction TB
    class ObjetoCognitivo["Objeto cognitivo"]
    class Version["Versión"]
    class Fuente["Fuente"]
    class Relacion["Relación"]
    class Episodio["Episodio de razonamiento"]
    class Paso["Paso de razonamiento"]
    class Registro["Registro de eventos"]
    class Conversacion["Conversación"]
    class Rutina["Rutina"]
    class Ejecucion["Ejecución"]
    class Turno["Turno de uso"]

    ObjetoCognitivo "1" --> "*" Version : versiones
    Version "*" --> "0..1" Version : "versión anterior"
    Version "*" --> "0..1" Fuente : procedencia
    ObjetoCognitivo "1" --> "*" Relacion : origen
    ObjetoCognitivo "1" --> "*" Relacion : destino
    Episodio "1" --> "*" Paso : pasos
    Paso "*" --> "*" ObjetoCognitivo : citas
    Rutina "1" --> "*" Ejecucion : ejecuciones
    Conversacion "0..1" --> "*" Turno : referencia
    Rutina "0..1" --> "*" Turno : referencia
    Ejecucion "0..1" --> "*" Turno : referencia`,
      basedOn: [
        ...basedOnSchema,
        ...basedOnAgents,
        "schemas/mindos_schemas/domain/object_type.py",
        "schemas/mindos_schemas/domain/relation_type.py",
      ],
    },
    {
      id: "2.4",
      slug: "modelo-logico",
      title: "Modelo lógico de datos",
      status: "generated",
      description:
        "Describe atributos y cardinalidades con tipos lógicos, sin tipos ni índices de Postgres. El embedding tiene 768 componentes, los de nomic-embed-text, y puede quedar nulo.",
      mermaid: `erDiagram
    direction TB
    OBJETO ||--o{ VERSION : versiones
    VERSION |o--o{ VERSION : "versión anterior"
    FUENTE |o--o{ VERSION : procedencia
    OBJETO ||--o{ RELACION : origen
    OBJETO ||--o{ RELACION : destino
    EPISODIO ||--o{ PASO : pasos
    PASO }o--o{ OBJETO : citas
    RUTINA ||--o{ EJECUCION : ejecuciones
    CONVERSACION |o--o{ TURNO : referencia
    RUTINA |o--o{ TURNO : referencia
    EJECUCION |o--o{ TURNO : referencia

    OBJETO {
        identificador id PK
        texto object_type
        fecha created_at
    }
    FUENTE {
        identificador id PK
        texto kind
        texto uri
        texto raw_ref
        fecha captured_at
        mapa metadata
    }
    VERSION {
        identificador id PK
        identificador node_id FK
        entero version "único con node_id"
        texto title
        texto content
        vector embedding "768 componentes"
        mapa metadata
        fecha created_at
        texto author
        identificador parent_version_id FK
        numero confidence
        numero importance
        texto status
        lista evidence
        numero salience
        fecha tombstoned_at
        identificador source_id FK
    }
    RELACION {
        identificador source_id PK, FK
        identificador target_id PK, FK
        texto relation_type PK
        fecha valid_from PK
        fecha valid_to
        mapa metadata
    }
    REGISTRO {
        identificador event_id PK
        texto event_type
        mapa payload
        fecha logged_at
    }
    EPISODIO {
        identificador id PK
        texto goal
        identificador correlation_id
        texto agent
        texto status
        fecha started_at
        fecha ended_at
        texto final_output
    }
    PASO {
        identificador id PK
        identificador episode_id FK
        entero step_index
        texto kind
        texto input
        texto output
        texto capability_name
        booleano approved
        texto feedback
        fecha created_at
        lista knowledge_refs "sin clave foránea"
    }
    CONVERSACION {
        identificador id PK
        texto started_at_label
        lista messages
        lista transcript
        fecha created_at
        fecha updated_at
    }
    RUTINA {
        identificador id PK
        texto title
        texto prompt
        texto schedule
        texto schedule_description
        texto timezone
        texto status
        texto created_by
        fecha created_at
        fecha next_run_at
        fecha last_run_at
        entero runs_count
    }
    EJECUCION {
        identificador id PK
        identificador routine_id FK
        fecha started_at
        fecha finished_at
        texto status
        texto output
    }
    TURNO {
        identificador id PK
        identificador conversation_id "sin clave foránea"
        fecha at
        booleano ok
        numero duration_seconds
        lista tools
        entero input_tokens
        entero output_tokens
        entero cache_read_input_tokens
        entero cache_creation_input_tokens
        identificador routine_id "sin clave foránea"
        identificador run_id "sin clave foránea"
    }`,
      basedOn: [
        ...basedOnSchema,
        ...basedOnAgents,
        "schemas/mindos_schemas/domain/object_type.py",
        "schemas/mindos_schemas/domain/relation_type.py",
      ],
    },
    {
      id: "2.5",
      slug: "modelo-fisico",
      title: "Modelo físico de datos",
      status: "generated",
      description:
        "Muestra la materialización en Postgres 16 con pgvector. El embedding es vector(768) con un índice hnsw de distancia coseno, y cada rutina admite una sola ejecución en estado running.",
      mermaid: `erDiagram
    direction TB
    knowledge_nodes ||--o{ knowledge_node_versions : versiones
    knowledge_node_versions |o--o{ knowledge_node_versions : "versión anterior"
    sources |o--o{ knowledge_node_versions : procedencia
    knowledge_nodes ||--o{ relations : origen
    knowledge_nodes ||--o{ relations : destino
    reasoning_episodes ||--o{ reasoning_steps : pasos
    reasoning_steps }o--o{ knowledge_nodes : citas
    agent_routines ||--o{ agent_routine_runs : ejecuciones
    agent_conversations |o--o{ agent_usage_turns : referencia
    agent_routines |o--o{ agent_usage_turns : referencia
    agent_routine_runs |o--o{ agent_usage_turns : referencia

    knowledge_nodes {
        uuid id PK
        varchar object_type "varchar(50), catálogo de la aplicación"
        timestamptz created_at "default now()"
    }
    knowledge_node_versions {
        uuid id PK
        uuid node_id FK "ON DELETE CASCADE, ix_versions_active si tombstoned_at es nulo"
        int version "UNIQUE uidx_node_version"
        varchar title "varchar(255)"
        varchar content "varchar sin límite"
        vector embedding "vector(768), nulo, ix_versions_embedding hnsw vector_cosine_ops"
        jsonb metadata "default {}"
        timestamptz created_at "default now(), ix_versions_created_at"
        varchar author "varchar(100)"
        uuid parent_version_id FK "nulo, sin ON DELETE"
        float confidence "float8, default 0.5"
        float importance "float8, default 0.5"
        varchar status "varchar(20), default active"
        jsonb evidence "default []"
        float salience "float8, default 0.5"
        timestamptz tombstoned_at "nulo"
        uuid source_id FK "nulo, sin ON DELETE"
    }
    sources {
        uuid id PK
        varchar kind "varchar(30), ix_sources_kind_uri"
        varchar uri "varchar sin límite, nulo"
        varchar raw_ref "varchar sin límite, nulo"
        timestamptz captured_at "default now()"
        jsonb metadata "default {}"
    }
    relations {
        uuid source_id PK, FK "ON DELETE CASCADE, ix_relations_source_active si valid_to es nulo"
        uuid target_id PK, FK "ON DELETE CASCADE"
        varchar relation_type PK "varchar(50), catálogo de la aplicación"
        timestamptz valid_from PK "default now()"
        timestamptz valid_to "nulo"
        jsonb metadata "default {}"
    }
    knowledge_event_log {
        uuid event_id PK
        varchar event_type "varchar(100)"
        jsonb payload "default {}"
        timestamptz logged_at "default now()"
    }
    reasoning_episodes {
        uuid id PK
        varchar goal "varchar sin límite"
        uuid correlation_id "ix_reasoning_episodes_correlation"
        varchar agent "varchar(100)"
        varchar status "varchar(20), default running"
        timestamptz started_at "default now()"
        timestamptz ended_at "nulo"
        varchar final_output "varchar sin límite, nulo"
    }
    reasoning_steps {
        uuid id PK
        uuid episode_id FK "ON DELETE CASCADE, ix_reasoning_steps_episode"
        int step_index
        varchar kind "varchar(20)"
        varchar input "varchar sin límite, nulo"
        varchar output "varchar sin límite, nulo"
        varchar capability_name "varchar(100), nulo"
        bool approved "nulo"
        varchar feedback "varchar sin límite, nulo"
        timestamptz created_at "default now()"
        jsonb knowledge_refs "default [], ix_reasoning_steps_knowledge_refs gin jsonb_path_ops"
    }
    agent_conversations {
        varchar id PK "varchar(36)"
        text started_at_label
        jsonb messages "default []"
        jsonb transcript "default []"
        timestamptz created_at "default now()"
        timestamptz updated_at "default now(), sin trigger"
    }
    agent_routines {
        varchar id PK "varchar(36)"
        varchar title "varchar(120)"
        text prompt
        varchar schedule "varchar(100)"
        text schedule_description
        varchar timezone "varchar(64)"
        varchar status "varchar(30), ix_agent_routines_status_next_run"
        varchar created_by "varchar(20)"
        timestamptz created_at "sin default de servidor"
        timestamptz next_run_at "nulo"
        timestamptz last_run_at "nulo"
        int runs_count "default 0"
    }
    agent_routine_runs {
        varchar id PK "varchar(36)"
        varchar routine_id FK "sin ON DELETE, ix_agent_routine_runs_routine_started, uq_agent_routine_runs_one_running"
        timestamptz started_at "sin default de servidor"
        timestamptz finished_at "nulo"
        varchar status "varchar(20), predicado running del índice único"
        text output "default cadena vacía"
    }
    agent_usage_turns {
        varchar id PK "varchar(36)"
        varchar conversation_id "varchar(36), sin clave foránea"
        timestamptz at "sin default, ix_agent_usage_turns_at"
        bool ok
        float duration_seconds "float8"
        jsonb tools "default []"
        int input_tokens "default 0"
        int output_tokens "default 0"
        int cache_read_input_tokens "default 0"
        int cache_creation_input_tokens "default 0"
        varchar routine_id "nulo, sin clave foránea, ix_agent_usage_turns_routine_id"
        varchar run_id "varchar(36), nulo, sin clave foránea"
    }`,
      basedOn: [...basedOnSchema, ...basedOnAgents],
    },
    {
      id: "2.6",
      slug: "diccionario-de-datos",
      title: "Diagrama de diccionario de datos",
      status: "generated",
      description:
        "Define el significado de cada columna de Memory y de Agents. object_type, relation_type y el canal de la fuente son varchar, y el catálogo lo valida la aplicación.",
      mermaid: `erDiagram
    direction TB
    knowledge_nodes ||--o{ knowledge_node_versions : versiones
    knowledge_node_versions |o--o{ knowledge_node_versions : "versión anterior"
    sources |o--o{ knowledge_node_versions : procedencia
    knowledge_nodes ||--o{ relations : origen
    knowledge_nodes ||--o{ relations : destino
    reasoning_episodes ||--o{ reasoning_steps : pasos
    reasoning_steps }o--o{ knowledge_nodes : citas
    agent_routines ||--o{ agent_routine_runs : ejecuciones
    agent_conversations |o--o{ agent_usage_turns : referencia
    agent_routines |o--o{ agent_usage_turns : referencia
    agent_routine_runs |o--o{ agent_usage_turns : referencia

    knowledge_nodes {
        uuid id PK "UUID versión 7 del objeto"
        varchar object_type "Catálogo ObjectType"
        timestamptz created_at "Alta del objeto"
    }
    sources {
        uuid id PK "UUID versión 7 de la fuente"
        varchar kind "whatsapp, pdf, image, audio, web, cli, api, agent"
        varchar uri "Localización del original"
        varchar raw_ref "Referencia cruda del canal"
        timestamptz captured_at "Momento de la captura"
        jsonb metadata "Datos extra del canal"
    }
    knowledge_node_versions {
        uuid id PK "UUID versión 7 de la versión"
        uuid node_id FK "Objeto de esta versión"
        int version "Número de versión, único por objeto"
        varchar title "Título visible"
        varchar content "Texto de la versión"
        vector embedding "768 componentes, puede quedar nulo"
        jsonb metadata "Datos extra de la versión"
        timestamptz created_at "Alta de la versión"
        varchar author "Autor de la versión"
        uuid parent_version_id FK "Versión anterior, nula en la primera"
        float confidence "Confianza de 0 a 1"
        float importance "Importancia de 0 a 1"
        varchar status "draft, active, hypothesis, fact, superseded, archived"
        jsonb evidence "Citas con peso que la sostienen"
        float salience "Presencia de 0 a 1"
        timestamptz tombstoned_at "Archivo lógico, la fila permanece"
        uuid source_id FK "Fuente, nula si no hay"
    }
    relations {
        uuid source_id PK, FK "Objeto de origen"
        uuid target_id PK, FK "Objeto de destino"
        varchar relation_type PK "Catálogo RelationType"
        timestamptz valid_from PK "Inicio de vigencia"
        timestamptz valid_to "Fin de vigencia, nulo si sigue"
        jsonb metadata "Datos extra de la relación"
    }
    knowledge_event_log {
        uuid event_id PK "UUID versión 7 del evento"
        varchar event_type "Nombre del evento de dominio"
        jsonb payload "Cuerpo del evento"
        timestamptz logged_at "Misma transacción que el cambio"
    }
    reasoning_episodes {
        uuid id PK "UUID versión 7, por convención igual a correlation_id"
        varchar goal "Meta pedida al agente"
        uuid correlation_id "Identificador de la corrida"
        varchar agent "Nombre del agente"
        varchar status "running, completed, failed, pending_approval, rejected"
        timestamptz started_at "Inicio del episodio"
        timestamptz ended_at "Cierre, nulo si sigue abierto"
        varchar final_output "Respuesta final, nula hasta el cierre"
    }
    reasoning_steps {
        uuid id PK "UUID versión 7 del paso"
        uuid episode_id FK "Episodio del paso"
        int step_index "Orden dentro del episodio"
        varchar kind "plan, execute, review, replan, conclude"
        varchar input "Entrada del paso"
        varchar output "Salida del paso"
        varchar capability_name "Capacidad usada, nula si no hay"
        bool approved "Resultado de la revisión, nulo si no aplica"
        varchar feedback "Comentario de la revisión"
        timestamptz created_at "Alta del paso"
        jsonb knowledge_refs "UUID de nodos citados, sin clave foránea"
    }
    agent_conversations {
        varchar id PK "UUID versión 7 en 36 caracteres"
        text started_at_label "Etiqueta legible del inicio"
        jsonb messages "Historial en formato de la API de Claude"
        jsonb transcript "Historial para la interfaz"
        timestamptz created_at "Alta de la conversación"
        timestamptz updated_at "Última escritura"
    }
    agent_routines {
        varchar id PK "UUID versión 7 en 36 caracteres"
        varchar title "Título, hasta 120 caracteres"
        text prompt "Instrucción de la rutina"
        varchar schedule "Expresión cron de cinco campos"
        text schedule_description "Programación en texto"
        varchar timezone "Zona horaria"
        varchar status "pending_activation, active, paused, archived, sin borrado físico"
        varchar created_by "assistant o user"
        timestamptz created_at "Alta, la fija la aplicación"
        timestamptz next_run_at "Próxima ejecución, nula si no hay"
        timestamptz last_run_at "Última ejecución, nula si no hubo"
        int runs_count "Ejecuciones acumuladas"
    }
    agent_routine_runs {
        varchar id PK "UUID versión 7 en 36 caracteres"
        varchar routine_id FK "Rutina ejecutada"
        timestamptz started_at "Inicio de la ejecución"
        timestamptz finished_at "Fin, nulo si sigue"
        varchar status "running, ok o error"
        text output "Texto producido"
    }
    agent_usage_turns {
        varchar id PK "UUID versión 7 en 36 caracteres"
        varchar conversation_id "Conversación, sin clave foránea"
        timestamptz at "Cierre del turno"
        bool ok "Éxito del turno"
        float duration_seconds "Duración en segundos"
        jsonb tools "Nombres de herramientas usadas"
        int input_tokens "Tokens de entrada"
        int output_tokens "Tokens de salida"
        int cache_read_input_tokens "Tokens leídos de caché"
        int cache_creation_input_tokens "Tokens escritos en caché"
        varchar routine_id "Rutina, sin clave foránea"
        varchar run_id "Ejecución, sin clave foránea"
    }`,
      basedOn: [
        ...basedOnSchema,
        ...basedOnAgents,
        "schemas/mindos_schemas/domain/object_type.py",
        "schemas/mindos_schemas/domain/relation_type.py",
        "schemas/mindos_schemas/domain/source.py",
        "schemas/mindos_schemas/api/v1/thinking_dto.py",
        "common/mindos_common/ids.py",
        "agents/src/application/assistant/routines.py",
        "agents/src/application/ports/routine_store.py",
        "agents/src/infrastructure/adapters/pg_conversation_store.py",
      ],
    },
  ],
};
