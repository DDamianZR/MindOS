# Flujo de navegación de la consola

> **Borrador generado con IA — pendiente de revisión y reescritura por el equipo.**
> Este archivo es un punto de partida. Antes de entregarlo, la persona responsable lo revisa contra
> el sistema, lo reescribe con sus palabras, completa los `[[PENDIENTE: …]]` y borra este aviso.

| Campo | Valor |
|---|---|
| Proyecto | MindOS |
| Disciplina | Diseño |
| Responsable | Jennifer |
| Revisó | [[PENDIENTE]] |

## Carátula de versiones

| Versión | Fecha | Autor | Descripción del cambio |
|---|---|---|---|
| 0.1 | [[PENDIENTE: fecha]] | Borrador con IA | Estructura inicial y primer contenido a partir del repositorio. |
| 1.0 | [[PENDIENTE]] | [[PENDIENTE]] | [[PENDIENTE: qué reescribiste, corregiste o agregaste]] |

## Contenido

La consola modela la navegación como páginas de Next.js. La sesión no la decide el servidor: vive en `localStorage` bajo la clave `mindos_session` (`dashboard/src/lib/auth.tsx`). El mismo menú acompaña a todas las vistas autenticadas y el logo enlaza con `/inicio`. El diagrama de flujo ya publicado está en [Diagrama de navegación](/diagrams?d=5.7). Este artefacto lo reescribe como máquina de estados: cada estado es una pantalla real (`dashboard/src/app/**/page.tsx`) y cada transición es un clic o un `router.replace` del código.

La arquitectura de información del mismo menú está en [Diagrama de arquitectura de información](/diagrams?d=5.8). El recorrido de login hasta una cita está en [User Flow](/diagrams?d=5.1).

[[PENDIENTE: ¿qué cambiarías de agrupar el menú por lo que la persona viene a hacer (Inicio, Asistente, Memoria, Pensamiento, Agentes, Diagramas) y no por servicio de backend?]]

### 1. Estados

Hay 15 páginas. `/cognitive` no estaba en la lista mínima del encargo y sí existe: es el hijo «Siete preguntas» de Pensamiento. La raíz tampoco es una vista de trabajo: solo muestra «Cargando MindOS…» y redirige.

| Estado | Ruta | Archivo | Quién puede verla |
|---|---|---|---|
| Raíz | `/` | `dashboard/src/app/page.tsx` | Cualquiera, un instante |
| Entrar | `/login` | `dashboard/src/app/login/page.tsx` | Pública |
| Producción | `/produccion` | `dashboard/src/app/produccion/page.tsx` | Pública; no usa el guard de sesión |
| Inicio | `/inicio` | `dashboard/src/app/(dashboard)/inicio/page.tsx` | Con sesión |
| Asistente | `/assistant` | `dashboard/src/app/(dashboard)/assistant/page.tsx` | Con sesión |
| Buscar | `/search` | `dashboard/src/app/(dashboard)/search/page.tsx` | Con sesión |
| Grafo | `/graph` | `dashboard/src/app/(dashboard)/graph/page.tsx` | Con sesión |
| Línea de tiempo | `/timeline` | `dashboard/src/app/(dashboard)/timeline/page.tsx` | Con sesión |
| Capturar | `/capture` | `dashboard/src/app/(dashboard)/capture/page.tsx` | Con sesión |
| Razonamiento | `/explain` | `dashboard/src/app/(dashboard)/explain/page.tsx` | Con sesión |
| Siete preguntas | `/cognitive` | `dashboard/src/app/(dashboard)/cognitive/page.tsx` | Con sesión |
| Contradicciones | `/contradictions` | `dashboard/src/app/(dashboard)/contradictions/page.tsx` | Con sesión |
| Rutinas | `/routines` | `dashboard/src/app/(dashboard)/routines/page.tsx` | Con sesión |
| Aprobaciones | `/approvals` | `dashboard/src/app/(dashboard)/approvals/page.tsx` | Con sesión |
| Diagramas | `/diagrams` | `dashboard/src/app/(dashboard)/diagrams/page.tsx` | Con sesión |

`POST /api/share-target` no es un estado: responde 303 hacia `/capture` (`dashboard/src/app/api/share-target/route.ts`). El service worker hace lo mismo hacia `/capture?shared=1` (`dashboard/public/sw.js`).

Mientras `AuthGuard` no tiene sesión, la ruta privada no llega a pintarse: muestra «Cargando…» y sustituye la URL (`dashboard/src/app/(dashboard)/layout.tsx`). En la máquina ese instante es la transición, no una pantalla más.

[[PENDIENTE: ¿dejarías `/` y «Cargando…» como estados visibles en la entrega, o los cuentas solo como transiciones?]]

### 2. Máquina de estados

```mermaid
stateDiagram-v2
  [*] --> raiz: abrir la consola
  [*] --> capturar: PWA start_url o compartir

  raiz --> login: sin mindos_session
  raiz --> inicio: con sesion

  login --> inicio: Entrar correcto, sin from
  login --> capturar: Entrar correcto, from de captura o de compartir
  login --> produccion: vista previa, Ver el camino a produccion
  produccion --> login: Entrar, o Entrar a la consola

  state "Rutas con AuthGuard" as privadas {
    [*] --> inicio
    inicio --> asistente: Preguntar
    inicio --> capturar: Capturar algo, o Capturar la primera nota
    inicio --> razonar: pensamiento reciente
    asistente --> razonar: cita o fuente de memoria
    asistente --> rutinas: Revisarla en Rutinas
    buscar --> razonar: Ver como llegue a esto
    grafo --> razonar: Ver como llegue a esto
    preguntas --> razonar: Ir a razonamiento
    diagramas --> produccion: Camino a produccion

    inicio --> buscar: menu Memoria
    inicio --> grafo: menu Memoria
    inicio --> tiempo: menu Memoria
    inicio --> preguntas: menu Pensamiento
    inicio --> contras: menu Pensamiento
    inicio --> rutinas: menu Agentes
    inicio --> aprobaciones: menu Agentes
    inicio --> diagramas: menu Diagramas
  }

  privadas --> login: sin sesion, o Cerrar sesion
  login --> privadas: Entrar correcto con from
```

El menú real no pasa por Inicio. Desde cualquier pantalla privada, `TopNav` enlaza las seis secciones y, si la sección tiene hijos, la subnavegación (`dashboard/src/components/TopNav.tsx`). El diagrama usa Inicio como origen de esas flechas para no dibujar el producto cartesiano. La tabla de la sección 3 lista el origen verdadero: cualquier ruta del grupo `(dashboard)`.

`login --> privadas` significa: tras un login correcto, `router.replace` abre el valor de `from` (ruta y query) o `/inicio` si no hay `from` (`dashboard/src/app/login/page.tsx`). Credenciales rechazadas no cambian de estado.

[[PENDIENTE: ¿qué cambiarías de esta decisión de dibujar el menú saliendo de Inicio para que la máquina se pueda leer?]]

### 3. Transiciones

| Desde | Disparador | Hacia | Dónde está |
|---|---|---|---|
| `/` | Al montar, si `isLoading` ya terminó y hay sesión | `/inicio` | `dashboard/src/app/page.tsx` |
| `/` | Al montar, sin sesión | `/login` | `dashboard/src/app/page.tsx` |
| Cualquier ruta de `(dashboard)` | `isLoading` o sin sesión | Se ve «Cargando…»; luego `replace` a `/login?from=` con la ruta y la query, codificadas | `dashboard/src/app/(dashboard)/layout.tsx` |
| `/login` | Ya hay sesión, o `login()` acaba de guardarla | `from`, o `/inicio` | `dashboard/src/app/login/page.tsx` |
| `/login` | Enviar el formulario con usuario o contraseña incorrectos | Se queda en `/login`. Aviso: «Usuario o contraseña incorrectos.» | `gateway/src/main.py`, mostrado por `ErrorNotice` |
| `/login` | El `fetch` no llega al Gateway | Se queda. «No se pudo conectar con MindOS. Revisa que el Gateway esté en marcha.» | `dashboard/src/app/login/page.tsx` |
| `/login` | La consola publicada apunta a un Gateway en localhost | No llama a `login()`. Aviso de vista previa y enlace a `/produccion` | `dashboard/src/app/login/page.tsx` (`usePreviewMode`) |
| `/produccion` | «Entrar» o «Entrar a la consola» | `/login` | `dashboard/src/app/produccion/page.tsx` |
| `/produccion` o cualquier barra con logo | Clic en el logo | `/inicio` (si no hay sesión, el guard manda a `/login?from=%2Finicio`) | `BrandLogo` en `dashboard/src/components/TopNav.tsx` |
| Cualquier privada | «Cerrar sesión» (menú de cuenta en `lg+`, o el pie del cajón) | Borra `mindos_session` y el guard redirige a `/login?from=` de la ruta actual | `logout` en `dashboard/src/lib/auth.tsx` y `AuthGuard` |
| Cualquier privada | Sección o hijo de `NAV_SECTIONS` | La `href` de esa sección o hijo | `dashboard/src/components/TopNav.tsx` |
| Cualquier privada, ancho `sm` a `lg` excluido `lg`, y de nuevo desde `xl` | Botón «Capturar» | `/capture` | `TopNav`: `lg:hidden xl:inline-flex` |
| Cualquier privada, desde `sm` | Botón «Preguntar» | `/assistant` | `TopNav` |
| `/inicio` | «Preguntar», «Capturar algo», «Capturar la primera nota», «Preguntar» del pensamiento vacío | `/assistant` o `/capture` | `dashboard/src/app/(dashboard)/inicio/page.tsx` |
| `/inicio` | Tarjeta de pensamiento reciente | `/explain?node_id=` | `inicio/page.tsx` |
| `/assistant` | Cita de memoria en la prosa, o fuente con `node_id` en el margen | `/explain?node_id=` | `AnswerProse.tsx`, `Marginalia.tsx` |
| `/assistant` | El turno dejó `create_routine` en ok y se pulsa «Revisarla en Rutinas» | `/routines` | `assistant/page.tsx` |
| `/search` o `/graph` | «Ver cómo llegué a esto» en el panel del nodo | `/explain?node_id=` | `dashboard/src/components/NodeDetailPanel.tsx` |
| `/cognitive` | «Ir a razonamiento» en la séptima pregunta | `/explain` | `cognitive/page.tsx` |
| `/diagrams` | «Camino a producción» | `/produccion` | `diagrams/page.tsx` |
| `/diagrams` | Elegir un diagrama | La misma ruta con `?d=<id>` (`router.replace`, sin scroll) | `diagrams/page.tsx` |
| `/diagrams` | «C4 interactivo» | `https://ddamianzr.github.io/MindOS/` en otra pestaña | `diagrams/page.tsx` |
| Instalación PWA | Arranque | `/capture` (`start_url`) | `dashboard/src/app/manifest.ts` |
| Compartir hacia la PWA | El service worker intercepta | `/capture?shared=1`; al leer la cache, `history.replaceState` deja la URL en `/capture` | `dashboard/public/sw.js`, `capture/page.tsx` |

La guía `?guia=1` no es otra pantalla. `DemoGuide` vive en el layout autenticado y hace `router.push` a la ruta del paso (`dashboard/src/components/guide/DemoGuide.tsx`).

[[PENDIENTE: ¿qué cambiarías de conservar `from` (incluida `?shared=1`) en vez de volver siempre a Inicio después de entrar?]]

### 4. Parámetros que dejan la misma pantalla

| Ruta | Query | Efecto al abrir |
|---|---|---|
| `/search` | `q` | La guía deja la búsqueda hecha. El límite del formulario va de 1 a 20. |
| `/graph` | `node_id` | Dibuja el grafo de esa nota. Alcance: 1, 2 o 3 pasos. |
| `/timeline` | `node_id` | Carga las versiones y el control «Momento». |
| `/explain` | `node_id` | Rellena el identificador. El selector también admite un episodio, sin query propia. |
| `/contradictions` | `tema` | Busca ese tema al montar. |
| `/assistant` | `pregunta` | Deja el texto en el compositor; no lo envía. |
| `/capture` | `texto` | Deja la nota escrita. `shared=1` recoge título, texto, enlace y como mucho un archivo de la cache. |
| `/diagrams` | `d` | Abre ese id del catálogo. |
| Cualquier privada | `guia=1` o `guia=0` | Abre o cierra el panel de la demo. |

### 5. Menú que dispara las transiciones entre privadas

Definido en `NAV_SECTIONS` (`dashboard/src/components/TopNav.tsx`).

| Sección | Enlace de la sección | Hijos |
|---|---|---|
| Inicio | `/inicio` | — |
| Asistente | `/assistant` | — |
| Memoria | `/search` | Buscar `/search`, Grafo `/graph`, Línea de tiempo `/timeline`, Capturar `/capture` |
| Pensamiento | `/explain` | Razonamiento `/explain`, Siete preguntas `/cognitive`, Contradicciones `/contradictions` |
| Agentes | `/routines` | Rutinas `/routines`, Aprobaciones `/approvals` |
| Diagramas | `/diagrams` | — |

En `lg` o más el menú es horizontal. Por debajo de `lg` es un cajón de `w-80` y `max-w-[88vw]`; Escape o el fondo lo cierran, y cada enlace también. La cuenta (iniciales del `username`) y «Cerrar sesión» en la barra solo aparecen desde `lg`.

`/inicio` y `/assistant` son las dos rutas de ancho completo (`FULL_BLEED_ROUTES` en el layout). El resto de las privadas va en una columna de `max-w-[1200px]`.

[[PENDIENTE: ¿qué cambiarías de esconder «Capturar» entre 1024 px y 1280 px, dejándolo solo en Memoria → Capturar?]]

## Referencias

- OMG, *OMG Unified Modeling Language*, diagrama de máquina de estados. [[PENDIENTE: edición y apartado que pide el PDF del curso]]
- Scott W. Ambler, *User Interface Flow Diagram* (Agile Modeling), como antecedente del flujo de pantallas. [[PENDIENTE: confirmar si el curso cita a Ambler o a otra fuente]]
- Archivos del repositorio en los que se basa: `dashboard/src/app/page.tsx`, `dashboard/src/app/login/page.tsx`, `dashboard/src/app/produccion/page.tsx`, `dashboard/src/app/(dashboard)/layout.tsx`, `dashboard/src/app/(dashboard)/inicio/page.tsx`, `dashboard/src/app/(dashboard)/assistant/page.tsx`, `dashboard/src/app/(dashboard)/search/page.tsx`, `dashboard/src/app/(dashboard)/graph/page.tsx`, `dashboard/src/app/(dashboard)/timeline/page.tsx`, `dashboard/src/app/(dashboard)/capture/page.tsx`, `dashboard/src/app/(dashboard)/explain/page.tsx`, `dashboard/src/app/(dashboard)/cognitive/page.tsx`, `dashboard/src/app/(dashboard)/contradictions/page.tsx`, `dashboard/src/app/(dashboard)/routines/page.tsx`, `dashboard/src/app/(dashboard)/approvals/page.tsx`, `dashboard/src/app/(dashboard)/diagrams/page.tsx`, `dashboard/src/components/TopNav.tsx`, `dashboard/src/components/NodeDetailPanel.tsx`, `dashboard/src/components/assistant/AnswerProse.tsx`, `dashboard/src/components/assistant/Marginalia.tsx`, `dashboard/src/components/guide/DemoGuide.tsx`, `dashboard/src/lib/auth.tsx`, `dashboard/src/app/manifest.ts`, `dashboard/src/app/api/share-target/route.ts`, `dashboard/public/sw.js`, `gateway/src/main.py`, `dashboard/src/content/diagrams/ux-ui.ts`.

## Uso de IA

| Pregunta | Respuesta |
|---|---|
| ¿Qué herramienta se usó? | [[PENDIENTE: herramienta y modelo]] |
| ¿Para qué? | Generar la estructura y un primer borrador a partir del código y la documentación del repositorio. |
| ¿Qué cambió el equipo? | [[PENDIENTE: qué partes reescribiste, qué estaba mal o faltaba, qué decidiste distinto]] |
| ¿Quién lo revisó? | [[PENDIENTE: responsable]] lo reescribió; [[PENDIENTE: otra persona]] lo revisó. |
| ¿Qué partes son 100 % del equipo? | [[PENDIENTE]] |
