"""
Stack local de desarrollo de MindOS, sin Docker (Fase 7).

    python scripts/dev_stack.py            # memory + agents + comms + gateway (+ telegram si hay token)
    python scripts/dev_stack.py agents     # un solo servicio
    python scripts/dev_stack.py telegram   # solo el canal de Telegram, contra un stack en marcha
    python scripts/dev_stack.py seed       # carga notas de ejemplo en la memoria en marcha
    python scripts/demo_escom.py           # o la memoria de demo completa (docs/demo/guia-demo.md)

Sin Redis y con embeddings léxicos. Si existe la base local de `scripts/local_db.py`, la arranca
y guarda ahí la memoria, las conversaciones, las rutinas y el uso del asistente, más los archivos
capturados en su carpeta `storage`: todo sobrevive a los reinicios. Si no existe, o con
`DEV_STACK_STORE=in_memory`, todo vive en memoria y se pierde al detener el stack. La
verificación contra Postgres/Redis en contenedores sigue siendo `docker compose` (ver plan/06).

El Dashboard se levanta aparte: `npm --prefix dashboard run dev`, y se entra con las
credenciales de desarrollo de abajo. El asistente usa Claude si `ANTHROPIC_API_KEY` está en el
entorno o en el `.env` de la raíz; si no, responde en modo demostración.

El canal de Telegram (`telegram/`) arranca solo si `TELEGRAM_BOT_TOKEN` está en el entorno o en el
`.env`; usa la misma API key de servicio que el Gateway. Si se cae, el resto sigue en marcha.
"""
import os
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from scripts import local_db  # noqa: E402

# Solo para desarrollo local: estos valores nunca deben llegar a un `.env` de producción.
DEV_USERNAME = "admin"
DEV_PASSWORD = "mindos-dev"
DEV_API_KEY = "dev-only-api-key"
DEV_JWT_SECRET = "dev-only-jwt-secret-no-usar-fuera-de-esta-maquina"

PORTS = {"gateway": 8000, "memory": 8001, "agents": 8002, "comms": 8003}
MODULES = {
    "gateway": "gateway.src.main:app",
    "memory": "memory.src.main:app",
    "agents": "agents.src.main:app",
    "comms": "comms.src.main:app",
}
CORE_SERVICES = ("memory", "agents", "comms", "gateway")


def env_or_dotenv(name: str) -> str:
    """Un valor del entorno o, si no está, del `.env` de la raíz (como lo leen los servicios)."""
    if os.environ.get(name):
        return os.environ[name]
    from dotenv import dotenv_values

    return dotenv_values(ROOT / ".env").get(name) or ""


def persistent() -> bool:
    """Guardar en la base local si ya está creada, salvo que se pida lo contrario."""
    return os.environ.get("DEV_STACK_STORE", "").lower() != "in_memory" and local_db.is_set_up()


def stt_provider() -> str:
    """faster-whisper si está instalado; si no, el simulado (las notas de voz no se entienden)."""
    import importlib.util

    return "faster_whisper" if importlib.util.find_spec("faster_whisper") else "mock"


def service_api_key() -> str:
    return os.environ.get("MINDOS_API_KEY") or DEV_API_KEY


def service_env(service: str) -> dict[str, str]:
    env = dict(os.environ)
    # Una variable vacía (PowerShell 7 la conserva con `$env:X = ''`) haría que el SDK de Claude
    # use una URL en blanco y falle con «Connection error»: vacía es lo mismo que no definida.
    if not env.get("ANTHROPIC_BASE_URL"):
        env.pop("ANTHROPIC_BASE_URL", None)
    # Los paquetes compartidos se toman de ESTE checkout (importa en worktrees, donde la
    # instalación editable apunta al checkout principal).
    extra_paths = [str(ROOT), str(ROOT / "schemas"), str(ROOT / "common")]
    env["PYTHONPATH"] = os.pathsep.join(extra_paths + [p for p in [env.get("PYTHONPATH")] if p])
    env.setdefault("MINDOS_ENV", "development")
    env.update({
        "MEMORY_URL": f"http://localhost:{PORTS['memory']}",
        "AGENTS_URL": f"http://localhost:{PORTS['agents']}",
        "COMMS_URL": f"http://localhost:{PORTS['comms']}",
    })

    if service == "memory":
        if persistent():
            env.update({
                "DATABASE_TYPE": "postgres", "DATABASE_URL": local_db.database_url(),
                "STORAGE_TYPE": "local_fs", "STORAGE_LOCAL_DIR": str(local_db.STORAGE_DIR),
            })
        else:
            env.update({"DATABASE_TYPE": "in_memory", "STORAGE_TYPE": "in_memory"})
        env.update({
            # Léxicos y no `mock`: con el mock la búsqueda devuelve notas al azar. Con Ollama en
            # marcha se puede pasar EMBEDDING_PROVIDER=ollama para embeddings reales.
            "EMBEDDING_PROVIDER": os.environ.get("EMBEDDING_PROVIDER", "lexical"),
            "LLM_PROVIDER": "mock",
            "OCR_PROVIDER": "mock",
            # Notas de voz (Telegram) con faster-whisper local si está instalado. `base` cabe en
            # poca RAM; con más memoria, STT_MODEL_SIZE=small entiende mejor. La primera nota de
            # voz descarga el modelo (~150 MB) y tarda más.
            "STT_PROVIDER": os.environ.get("STT_PROVIDER") or stt_provider(),
            "STT_MODEL_SIZE": os.environ.get("STT_MODEL_SIZE") or "base",
            "STT_LANGUAGE": os.environ.get("STT_LANGUAGE", "es"),
            # La descarga «xet» de Hugging Face se quedó en 0 bytes en Windows; la HTTP normal no.
            "HF_HUB_DISABLE_XET": os.environ.get("HF_HUB_DISABLE_XET", "1"),
        })
    elif service == "agents":
        if persistent():
            env.update({"AGENTS_STORE": "postgres", "DATABASE_URL": local_db.database_url()})
        else:
            env.update({"AGENTS_STORE": "in_memory"})
    elif service == "gateway":
        from gateway.src.application.services.security import hash_password

        env.update({
            "RATE_LIMITER_TYPE": "in_memory",
            # Lista separada por comas; se respeta la del entorno para servir la consola desde otro
            # dominio (p.ej. el despliegue en Vercel) sin perder el local.
            "DASHBOARD_URL": os.environ.get("DASHBOARD_URL", "http://localhost:3000"),
            # Si el entorno trae credenciales propias (p.ej. para usar esta máquina como servidor de
            # pruebas expuesto), se usan esas; los valores de desarrollo son públicos en el repo.
            "MINDOS_API_KEY": service_api_key(),
            "JWT_SECRET": os.environ.get("JWT_SECRET") or DEV_JWT_SECRET,
            "MINDOS_ADMIN_USERNAME": os.environ.get("MINDOS_ADMIN_USERNAME") or DEV_USERNAME,
            "MINDOS_ADMIN_PASSWORD_HASH": (
                os.environ.get("MINDOS_ADMIN_PASSWORD_HASH") or hash_password(DEV_PASSWORD)
            ),
        })
    elif service == "comms":
        # Sin Redis, la captura de la consola (Capturar, la PWA, la CLI) va directo al pipeline
        # de ingestión de Memory por HTTP en vez de publicarse en el bus.
        env.update({"INBOUND_TRANSPORT": "http"})
    elif service == "telegram":
        env.update({
            "GATEWAY_URL": f"http://localhost:{PORTS['gateway']}",
            "MINDOS_API_KEY": service_api_key(),
        })
    return env


def command(service: str) -> list[str]:
    if service == "telegram":
        return [sys.executable, "-m", "telegram.src.main"]
    return [
        sys.executable, "-m", "uvicorn", MODULES[service],
        "--host", "127.0.0.1", "--port", str(PORTS[service]),
    ]


def run_one(service: str) -> int:
    return subprocess.call(command(service), cwd=ROOT, env=service_env(service))


def prepare_store() -> bool:
    """Arranca la base local y aplica migraciones pendientes. False si no se pudo."""
    if not persistent():
        return True
    return local_db.start() == 0 and local_db.migrate() == 0


def run_all() -> int:
    if not prepare_store():
        print("No se pudo preparar la base local (ver arriba). Para arrancar sin guardar nada: "
              "DEV_STACK_STORE=in_memory.")
        return 1
    processes = {
        service: subprocess.Popen(command(service), cwd=ROOT, env=service_env(service))
        for service in CORE_SERVICES
    }
    telegram = None
    if env_or_dotenv("TELEGRAM_BOT_TOKEN"):
        telegram = subprocess.Popen(command("telegram"), cwd=ROOT, env=service_env("telegram"))
    print(
        f"\nMindOS local: Gateway en http://localhost:{PORTS['gateway']}\n"
        f"Entra al Dashboard con usuario '{DEV_USERNAME}' y contraseña '{DEV_PASSWORD}'.\n"
        + (f"Memoria: se guarda en {local_db.PGDATA} (PostgreSQL local, puerto {local_db.PORT}).\n"
           if persistent() else
           "Memoria: solo en RAM, se pierde al detener (crea la base con scripts/local_db.py).\n")
        + ("Canal de Telegram: en marcha.\n" if telegram else
           "Canal de Telegram: apagado (no hay TELEGRAM_BOT_TOKEN en el .env).\n")
        + "Ctrl+C detiene todo.\n"
    )
    try:
        while all(p.poll() is None for p in processes.values()):
            if telegram and telegram.poll() is not None:
                print(f"\nEl canal de Telegram se detuvo (código {telegram.returncode}); "
                      "el resto sigue en marcha. Revisa el token y la lista de usuarios.\n")
                telegram = None
            time.sleep(0.5)
    except KeyboardInterrupt:
        pass
    finally:
        for p in [*processes.values(), telegram]:
            if p and p.poll() is None:
                p.terminate()
    return 0


SEED_NOTES = [
    ("decision", "Decisión: PostgreSQL con pgvector como único motor", 0.9,
     "Elegí PostgreSQL 16 con pgvector para guardar conocimiento, versiones, relaciones y vectores "
     "en un solo motor. Descarté Neo4j y una base vectorial aparte porque el servidor tiene 16 GB "
     "y quiero operar una sola base. El grafo se resuelve con tablas y CTE recursivas."),
    ("decision", "Decisión: Claude Sonnet 5.5 para el asistente personal", 0.9,
     "El asistente conversacional usa la API de Claude con el modelo Sonnet 5.5. Los modelos "
     "locales de 8B no sostenían bien el uso de herramientas en varios pasos y ocupaban la RAM "
     "del servidor. Ollama se queda solo para los embeddings (nomic-embed-text, 768 dimensiones)."),
    ("learning", "Aprendizaje: verificar en el navegador encuentra lo que los tests no", 0.7,
     "Al conectar el Dashboard al Gateway real aparecieron tres bugs de backend que ningún test "
     "había ejercitado: /neighbors solo seguía aristas salientes, el Gateway no ruteaba thinking "
     "ni cognitive, y el slider as-of perdía precisión de microsegundos."),
    ("idea", "Idea: digest semanal de lo que dejé a medias", 0.6,
     "Un resumen cada domingo con las preguntas abiertas, las hipótesis sin evidencia y las "
     "decisiones que llevan más de un mes sin revisarse. Llegaría por WhatsApp."),
    ("note", "Hardware del servidor de casa", 0.5,
     "Servidor Ubuntu con i7-1065G7 y 16 GB de RAM, sin GPU dedicada, encendido 24/7. La estación "
     "de trabajo es una Ryzen 9 8940HX y se usa bajo demanda por la red local."),
    ("hypothesis", "Hipótesis: bge-m3 recupera mejor que nomic-embed-text en español", 0.6,
     "Sospecho que bge-m3 (1024 dimensiones, multilingüe) daría mejor recuperación para mis notas "
     "en español que nomic-embed-text. Falta medirlo con el harness de evaluación de la Fase 5."),
    ("task", "Pendiente: probar el restore del backup en limpio", 0.8,
     "Antes de exponer el Gateway a internet falta ejecutar un restore completo de pg_dump y de "
     "los blobs en una máquina limpia. Es un requisito del gate de seguridad del Stage 3."),
    ("fact", "Solo Traefik publica puertos en producción", 0.7,
     "En infra/docker-compose.yml el único servicio con puertos al host es Traefik (80 y 443). "
     "Postgres, Redis, Memory, Agents, Comms y el Gateway solo son alcanzables dentro de mindos-net."),
]


def seed() -> int:
    import httpx

    base_url = f"http://localhost:{PORTS['memory']}"
    with httpx.Client(timeout=15.0) as client:
        for object_type, title, importance, content in SEED_NOTES:
            response = client.post(f"{base_url}/api/v1/memory/ingest", json={
                "object_type": object_type, "title": title, "content": content,
                "author": "dev-seed", "importance": importance, "on_duplicate": "force_new",
            })
            response.raise_for_status()
            print(f"  + {title}")
    print(f"\n{len(SEED_NOTES)} notas de ejemplo cargadas en la memoria local.")
    return 0


def main() -> int:
    target = sys.argv[1] if len(sys.argv) > 1 else "all"
    if target == "all":
        return run_all()
    if target == "seed":
        return seed()
    if target in MODULES or target == "telegram":
        if target in ("memory", "agents") and not prepare_store():
            return 1
        return run_one(target)
    print(f"Uso: python scripts/dev_stack.py [{' | '.join(MODULES)} | telegram | seed]")
    return 2


if __name__ == "__main__":
    sys.exit(main())
