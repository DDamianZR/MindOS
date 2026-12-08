# Consola de MindOS (Dashboard)

Interfaz web de MindOS en Next.js. Solo habla con el Gateway (`NEXT_PUBLIC_GATEWAY_URL`): no
conoce Memory, Agents ni Comms directamente.

## Arrancar

Con el stack local en marcha (`python scripts/dev_stack.py`, ver
[`docs/demo/guia-demo.md`](../docs/demo/guia-demo.md)):

```powershell
npm --prefix dashboard install
npm --prefix dashboard run dev
```

Abre <http://localhost:3000> e inicia sesión. Sin credenciales propias en el entorno, el stack
local usa `admin` / `mindos-dev`.

Copia `.env.example` a `.env.local` si el Gateway no está en `http://localhost:8000`.

## Vistas

| Sección | Ruta | Qué muestra |
|---|---|---|
| Inicio | `/inicio` | Estadísticas de la memoria y lo más importante ahora. `?guia=1` abre la guía de la demo. |
| Asistente | `/assistant` | Conversación con el asistente, con las fuentes que cita. |
| Telegram | `/telegram` | Conversaciones que llegaron por el bot, con su autor y sus fuentes; se actualiza cada 5 s. |
| Memoria | `/search`, `/graph`, `/timeline`, `/capture` | Buscar, grafo de relaciones, versiones en el tiempo y captura. |
| Pensamiento | `/explain`, `/cognitive`, `/contradictions` | Razonamiento, las siete preguntas y contradicciones. |
| Agentes | `/routines`, `/approvals` | Rutinas programadas y aprobaciones pendientes. |
| Diagramas | `/diagrams` | Catálogo de diagramas de arquitectura. |
| Producción | `/produccion` | El camino a producción; se ve sin iniciar sesión. |

La consola también es una PWA: se puede instalar y recibe lo que se comparte desde el celular
(`/api/share-target`).

## Sesión

- La sesión es un JWT que entrega el Gateway y se guarda en `localStorage`.
- Una sesión vencida se descarta al abrir la consola, y cualquier respuesta 401 cierra la sesión y
  lleva a «Entrar», en lugar de mostrar errores de conexión en cada vista.

## Consola publicada

La versión publicada en Vercel apunta al Gateway en `localhost`, que solo existe en la máquina
donde corre MindOS. Al abrirla, la pantalla de entrada consulta `GET /health` del Gateway local:

- si responde (la consola publicada abierta en la misma PC que corre el stack), se entra con
  normalidad;
- si no, se queda en **vista previa** y explica por qué no se puede entrar, en lugar de fallar.

## Scripts

| Comando | Para qué |
|---|---|
| `npm run dev` | Servidor de desarrollo. |
| `npm run build` / `npm start` | Compilación y servidor de producción. |
| `npm run lint` | ESLint. |
| `node scripts/check-diagrams.mjs` | Valida el catálogo de diagramas sin navegador: la forma de cada entrada y que cada código Mermaid parsee. |
