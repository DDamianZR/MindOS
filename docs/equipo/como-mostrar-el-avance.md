# Cómo mostrar el avance de MindOS

Guía para que cualquiera del equipo (Aldo, Diego, Israel, Jenifer) pueda enseñar en qué va el
proyecto: en una revisión con la profesora, en una exposición o al grabar el video ejecutivo.

Hay tres niveles, de menos a más preparación:

1. **Sin instalar nada:** enlaces que abren en cualquier navegador (5 minutos).
2. **El sistema corriendo en tu laptop:** la consola con la memoria de demostración (30 minutos la
   primera vez, 5 las siguientes).
3. **El recorrido completo:** la guía interactiva dentro de la consola, paso a paso.

---

## 1. Sin instalar nada

| Qué | Dónde | Qué enseñar |
|---|---|---|
| Video de presentación (40 s) | [`proyMindOS/VideoEntrega/video/mindos-agente-personal.mp4`](../../proyMindOS/VideoEntrega/video/mindos-agente-personal.mp4) (en GitHub: botón de descarga) | Qué es MindOS en una frase: un agente personal que te dice qué falta, planifica y se conecta con tus herramientas |
| Repositorio | <https://github.com/DDamianZR/MindOS> | El código por servicio (`memory/`, `agents/`, `gateway/`, `comms/`, `telegram/`, `whatsapp/`, `mcp_server/`, `dashboard/`) y el historial de PR |
| Consola publicada | <https://mindos-five.vercel.app> | Cómo se ve la consola. Es una **vista previa**: no deja entrar porque no hay servidor público. Desde ahí se abre el camino a producción |
| Camino a producción | <https://mindos-five.vercel.app/produccion> | Las etapas para llevar MindOS a un servidor, cuáles están en curso y cuáles pendientes |
| Diagramas | [`proyMindOS/`](../../proyMindOS/) (en la subcarpeta `diagramas/` de cada artefacto) y, con la consola levantada, la página `/diagrams` | Los 27 diagramas del documento como capturas de draw.io: casos de uso, clases, secuencia, estados, componentes, despliegue y los demás |
| Documento de entregables (Word) | [`documento-word/Entregables_MindOS_AyDS.docx`](../documento-word/Entregables_MindOS_AyDS.docx) | Todos los artefactos completos, los diagramas como capturas de draw.io (archivos en la subcarpeta `diagramas/` de cada artefacto), el manual de usuario en cuatro partes y, en el anexo A, lo que le falta a cada quien. Faltan apellidos, profesora y grupo en la portada |
| Estado de los entregables | [`estado-de-los-entregables.md`](estado-de-los-entregables.md) | Qué pide el curso, qué ya está (✅), qué está a medias (🟡) y qué falta (❌), y quién hace qué |

**Para una revisión rápida:** abre el video, luego los diagramas del documento y termina en la tabla de estado
de los entregables. Con eso se cuenta qué es, cómo está hecho y qué falta.

---

## 2. El sistema corriendo en tu laptop

### Qué necesitas

- Git, **Python 3.12** o más reciente y **Node 20** o más reciente.
- Windows con PowerShell (los comandos de abajo son para PowerShell).
- No hace falta Docker, PostgreSQL ni Redis: el stack local corre todo en memoria.

### Instalar (solo la primera vez)

```powershell
git clone https://github.com/DDamianZR/MindOS.git
cd MindOS
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -e ./schemas -e ./common -e ./mcp_server
pip install -r memory/requirements.txt -r agents/requirements.txt -r gateway/requirements.txt -r comms/requirements.txt -r telegram/requirements.txt
npm --prefix dashboard install
```

**No copies `.env.example` como `.env`.** Ese archivo es para el servidor con PostgreSQL: trae
`AGENTS_STORE=postgres` y, en local, el servicio de agentes no arranca sin base de datos. Para el
arranque local no hace falta ningún `.env` (ver abajo cuándo crear uno con la clave de Claude).

### Levantarlo (cada vez)

Necesitas **tres terminales** abiertas en la carpeta `MindOS`, con el entorno activado
(`.venv\Scripts\Activate.ps1`):

| Terminal | Comando | Qué hace |
|---|---|---|
| 1 | `python scripts/dev_stack.py` | Levanta Memory (8001), Agents (8002), Comms (8003) y Gateway (8000). Déjala abierta |
| 2 | `npm --prefix dashboard run dev` | Levanta la consola en <http://localhost:3000>. Déjala abierta |
| 3 | `python scripts/demo_escom.py` | Carga la memoria del estudiante de la ESCOM. Tarda 4 o 5 minutos; espera a que termine |

Entra a <http://localhost:3000> con el usuario `admin` y la contraseña `mindos-dev` (son las
credenciales de desarrollo, solo funcionan en tu máquina).

> Todo vive en memoria: si cierras la terminal 1, se pierde la memoria de demostración y hay que
> volver a correr la terminal 3.

### El asistente y la clave de Claude

El asistente, la investigación web y las rutinas usan la API de Claude. **Sin clave funcionan en
«modo demostración»**: responden con un aviso en vez de con Claude, y lo demás de la consola
(buscar, grafo, línea de tiempo, contradicciones, razonamiento, diagramas) funciona igual.

- Para la demostración con el asistente real, hazla desde la laptop de Diego, que ya tiene la clave.
- Si alguien usa su propia clave, crea en la raíz del repositorio un archivo `.env` con una sola
  línea: `ANTHROPIC_API_KEY=` seguida de la clave, y reinicia la terminal 1. El `.env` nunca se sube
  al repositorio, y la clave no se comparte por chat ni en capturas.
- Cada respuesta del asistente cuesta unos centavos de dólar; no dejen corriendo «Ejecutar ahora»
  en las rutinas.

---

## 3. El recorrido completo

Con el sistema arriba, abre <http://localhost:3000/inicio?guia=1>. Aparece un panel que te lleva paso
a paso: abre cada vista ya preparada, marca con un aro morado lo que hay que mostrar y te dice, en
ámbar, **qué decir**. Se avanza con **Siguiente** o con las flechas del teclado.

El detalle de cada paso, con las búsquedas y preguntas que funcionan bien, está en
[`docs/demo/guia-demo.md`](../../docs/demo/guia-demo.md).

### Qué mostrar según el tiempo

| Tiempo | Recorrido |
|---|---|
| 2 min | Video de 40 s y Contradicciones (la fecha del TT1: WhatsApp dice 12, el correo oficial dice del 8 al 10) |
| 5 min | Inicio → Buscar (de dónde vino cada dato) → Contradicciones → Asistente con fuentes → Rutinas |
| 12–15 min | La guía interactiva completa (`?guia=1`) |

### Qué mostrar según quién presenta

| Quién | Su parte del avance | Dónde está |
|---|---|---|
| Aldo | Visión, requerimientos y casos de uso | `proyMindOS/Requerimientos/` y `proyMindOS/ModAnalisis/3.07-especificacion-de-casos-de-uso/`, diagrama de casos de uso en la consola (`/diagrams?d=casos-de-uso`) |
| Diego | Código, modelo de dominio, robustez y pruebas | `/diagrams?d=clases`, `/diagrams?d=robustez-cu-01`, la guía interactiva y `pytest` (342 pruebas) |
| Israel | Arquitectura, componentes y despliegue | `/diagrams?d=contexto-c4`, `/diagrams?d=arquitectura`, `/diagrams?d=despliegue`, `/produccion` y levantar el stack en vivo |
| Jenifer | Experiencia de usuario y navegación | La consola en vivo, `/diagrams?d=navegacion` y `/diagrams?d=storyboard`, `proyMindOS/ModAnalisis/3.10-flujo-de-navegacion/`, `proyMindOS/ModAnalisis/3.11-storyboard/` y `proyMindOS/ModDiseño/4.07-diseno-de-gui/` |

Los diagramas del documento también están en <http://localhost:3000/diagrams> (solo con el sistema
corriendo, porque pide sesión).

---

## 4. El video

- [`proyMindOS/VideoEntrega/video/mindos-agente-personal.mp4`](../../proyMindOS/VideoEntrega/video/mindos-agente-personal.mp4): 40 s, 1920×1080. Sirve como
  apertura del video ejecutivo, **no lo sustituye**: el curso pide de 3 a 7 minutos con cámara
  abierta de quienes presentan (plantilla en [`guion-del-video.md`](guion-del-video.md)).
- Las voces son **sintéticas y provisionales**. Cada quien graba su línea de
  [`proyMindOS/VideoEntrega/video/fuente/GUION.md`](../../proyMindOS/VideoEntrega/video/fuente/GUION.md) y se vuelve a exportar; los pasos están en
  [`proyMindOS/VideoEntrega/video/fuente/README.md`](../../proyMindOS/VideoEntrega/video/fuente/README.md).
- Todo lo que aparece pasó de verdad en la consola: la rutina del domingo se ejecutó con Claude y el
  asistente buscó los artículos y propuso la rutina en vivo. La memoria es la de demostración
  (personas y cifras ficticias).

---

## 5. Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| La consola dice que la memoria está vacía | Se reinició la terminal 1. Corre otra vez `python scripts/demo_escom.py` |
| «No se pudo conectar con MindOS» al entrar | La terminal 1 no está corriendo o falló. Revisa su salida |
| El asistente contesta en «modo demostración» | No hay `ANTHROPIC_API_KEY` en el `.env`. Es normal sin clave |
| El servicio de agentes no arranca | Copiaste `.env.example` como `.env`. Bórralo o deja solo la línea de `ANTHROPIC_API_KEY` |
| Un puerto está ocupado (8000–8003 o 3000) | Cierra la otra copia que esté corriendo o reinicia la laptop |
| En Vercel no deja entrar | Es lo esperado: es una vista previa. Para entrar, corre el sistema en tu laptop |
| Nada funciona en vivo | Usa el video y las capturas en diapositivas como respaldo |

---

## Uso de IA

Esta guía se redactó con ayuda de IA a partir del repositorio. Quien la use, que la pruebe una vez
en su laptop antes de presentar y corrija lo que no le funcione.
