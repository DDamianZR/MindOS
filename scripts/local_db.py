"""
Base de datos local de MindOS, sin Docker: un PostgreSQL propio con pgvector en una carpeta del
usuario, para que la memoria y las conversaciones del asistente sobrevivan a los reinicios.

    python scripts/local_db.py setup --pgvector <carpeta>   # una vez: crea la base y migra
    python scripts/local_db.py start | stop | status
    python scripts/local_db.py migrate                       # aplica migraciones pendientes

Usa los binarios del PostgreSQL instalado (16 o más nuevo; con 18 no hace falta instalar nada en
"Archivos de programa") pero corre una instancia aparte, en su propio puerto y carpeta, así que no
toca la base que ya tengas. `<carpeta>` es donde se compiló pgvector (`vector.dll`, `vector.control`
y `sql/`); ver «Memoria que se guarda» en `docs/demo/guia-demo.md`.

`scripts/dev_stack.py` arranca esta base y la usa por su cuenta si ya existe.

Variables opcionales: MINDOS_DATA_DIR (por omisión ~/MindOSData), MINDOS_DB_PORT (5433),
PG_BIN (carpeta `bin` de PostgreSQL; por omisión la versión más nueva instalada).
"""
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

DATA_DIR = Path(os.environ.get("MINDOS_DATA_DIR") or Path.home() / "MindOSData")
PGDATA = DATA_DIR / "pgdata"
EXT_DIR = DATA_DIR / "ext"
STORAGE_DIR = DATA_DIR / "storage"
LOG_FILE = DATA_DIR / "postgres.log"
PORT = int(os.environ.get("MINDOS_DB_PORT") or 5433)

# Credenciales de desarrollo, las mismas que el default de los servicios y de docker-compose. La
# instancia solo escucha en localhost.
DB_USER = "mindos_user"
DB_PASSWORD = "mindos_secure_password"
DB_NAME = "mindos_db"
SUPERUSER = "postgres"

# Cada servicio con migraciones propias (la de agents guarda su versión en otra tabla).
MIGRATIONS = ("memory/alembic.ini", "agents/alembic.ini")


def database_url() -> str:
    return f"postgresql+asyncpg://{DB_USER}:{DB_PASSWORD}@localhost:{PORT}/{DB_NAME}"


def is_set_up() -> bool:
    return (PGDATA / "PG_VERSION").exists()


def pg_bin() -> Path:
    if os.environ.get("PG_BIN"):
        return Path(os.environ["PG_BIN"])
    found = shutil.which("pg_ctl")
    candidates = sorted(
        Path("C:/Program Files/PostgreSQL").glob("*/bin/pg_ctl.exe"),
        key=lambda p: int(p.parent.parent.name) if p.parent.parent.name.isdigit() else 0,
    )
    if candidates:
        return candidates[-1].parent
    if found:
        return Path(found).parent
    raise SystemExit("No encontré PostgreSQL. Instálalo o indica su carpeta bin en PG_BIN.")


def tool(name: str) -> str:
    exe = pg_bin() / (name + (".exe" if os.name == "nt" else ""))
    return str(exe)


def running() -> bool:
    if not is_set_up():
        return False
    result = subprocess.run([tool("pg_ctl"), "status", "-D", str(PGDATA)],
                            capture_output=True, text=True)
    return result.returncode == 0


def start() -> int:
    if not is_set_up():
        print("La base local no existe. Créala con: python scripts/local_db.py setup --pgvector <carpeta>")
        return 1
    if running():
        return 0
    # Sin capturar la salida: el servidor hereda los handles de pg_ctl y, en Windows, leer de un
    # pipe que el servidor mantiene abierto dejaría esta llamada esperando para siempre.
    # En Windows el servidor va en una consola propia y oculta: si heredara la de quien lo lanza,
    # al cerrarse esa terminal sus procesos hijos ya no podrían arrancar (error 0xC0000142), y
    # un Ctrl+C en `dev_stack.py` lo tumbaría a medio escribir.
    flags = (subprocess.CREATE_NO_WINDOW | subprocess.CREATE_NEW_PROCESS_GROUP) if os.name == "nt" else 0
    result = subprocess.run(
        [tool("pg_ctl"), "start", "-D", str(PGDATA), "-l", str(LOG_FILE), "-w", "-t", "60"],
        stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        creationflags=flags,
    )
    if result.returncode != 0:
        print(f"PostgreSQL local no arrancó; revisa {LOG_FILE}")
        return 1
    return 0


def stop() -> int:
    if running():
        subprocess.run([tool("pg_ctl"), "stop", "-D", str(PGDATA), "-m", "fast", "-w"], check=False)
    return 0


def status() -> int:
    if not is_set_up():
        print(f"Sin base local (se crearía en {PGDATA}).")
        return 1
    print(f"Base local en {PGDATA}, puerto {PORT}: {'en marcha' if running() else 'detenida'}.")
    return 0


def psql(sql: str, database: str = "postgres") -> None:
    env = dict(os.environ, PGPASSWORD=DB_PASSWORD)
    subprocess.run(
        [tool("psql"), "-v", "ON_ERROR_STOP=1", "-q", "-h", "localhost", "-p", str(PORT),
         "-U", SUPERUSER, "-d", database, "-c", sql],
        check=True, env=env,
    )


def migrate() -> int:
    env = dict(os.environ, DATABASE_TYPE="postgres", DATABASE_URL=database_url())
    paths = [str(ROOT), str(ROOT / "schemas"), str(ROOT / "common")]
    env["PYTHONPATH"] = os.pathsep.join(paths + [p for p in [env.get("PYTHONPATH")] if p])
    for ini in MIGRATIONS:
        result = subprocess.run([sys.executable, "-m", "alembic", "-c", ini, "upgrade", "head"],
                                cwd=ROOT, env=env, capture_output=True, text=True)
        if result.returncode != 0:
            print(f"Falló la migración de {ini}:\n{result.stderr[-2000:]}")
            return 1
    return 0


def install_pgvector(build_dir: Path) -> None:
    """Copia pgvector compilado a EXT_DIR, que la instancia lee con extension_control_path."""
    dll = build_dir / ("vector.dll" if os.name == "nt" else "vector.so")
    control = build_dir / "vector.control"
    if not dll.exists() or not control.exists():
        raise SystemExit(f"No encontré {dll.name} y vector.control en {build_dir}: compila pgvector primero.")
    (EXT_DIR / "lib").mkdir(parents=True, exist_ok=True)
    extension_dir = EXT_DIR / "share" / "extension"
    extension_dir.mkdir(parents=True, exist_ok=True)
    shutil.copy2(dll, EXT_DIR / "lib" / dll.name)
    for sql in (build_dir / "sql").glob("vector--*.sql"):
        shutil.copy2(sql, extension_dir / sql.name)
    # `$libdir/vector` apuntaría a la carpeta de PostgreSQL; sin prefijo se busca en
    # dynamic_library_path, que incluye EXT_DIR/lib.
    text = control.read_text(encoding="utf-8").replace("'$libdir/vector'", "'vector'")
    (extension_dir / "vector.control").write_text(text, encoding="utf-8")


def ensure_database() -> None:
    """Rol, base y extensión; se puede repetir sin efecto si ya existen."""
    psql(
        "DO $$ BEGIN "
        f"IF NOT EXISTS (SELECT FROM pg_roles WHERE rolname = '{DB_USER}') THEN "
        f"CREATE ROLE {DB_USER} LOGIN PASSWORD '{DB_PASSWORD}'; END IF; END $$"
    )
    exists = subprocess.run(
        [tool("psql"), "-tA", "-h", "localhost", "-p", str(PORT), "-U", SUPERUSER, "-d", "postgres",
         "-c", f"SELECT 1 FROM pg_database WHERE datname = '{DB_NAME}'"],
        capture_output=True, text=True, env=dict(os.environ, PGPASSWORD=DB_PASSWORD), check=True,
    ).stdout.strip()
    if not exists:
        psql(f"CREATE DATABASE {DB_NAME} OWNER {DB_USER}")
    # pgvector requiere superusuario para crearse; la migración solo hace IF NOT EXISTS.
    psql("CREATE EXTENSION IF NOT EXISTS vector", database=DB_NAME)


def setup(build_dir: Path | None) -> int:
    if build_dir is not None:
        install_pgvector(build_dir)
    if is_set_up():
        print(f"La base local ya existe en {PGDATA}; se arranca, se completa y se migra.")
        if start():
            return 1
        ensure_database()
        return migrate()
    if build_dir is None:
        print("Falta --pgvector <carpeta donde se compiló pgvector>.")
        return 2
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    with tempfile.NamedTemporaryFile("w", delete=False, suffix=".txt") as pwfile:
        pwfile.write(DB_PASSWORD)
    try:
        subprocess.run([
            tool("initdb"), "-D", str(PGDATA), "-U", SUPERUSER, "--pwfile", pwfile.name,
            "--auth", "scram-sha-256", "--encoding", "UTF8", "--no-instructions",
        ], check=True)
    finally:
        os.unlink(pwfile.name)

    ext = EXT_DIR.as_posix()
    with open(PGDATA / "postgresql.conf", "a", encoding="utf-8") as conf:
        conf.write(
            "\n# --- MindOS (scripts/local_db.py) ---\n"
            f"port = {PORT}\n"
            "listen_addresses = 'localhost'\n"
            f"extension_control_path = '$system;{ext}/share'\n"
            f"dynamic_library_path = '$libdir;{ext}/lib'\n"
        )
    STORAGE_DIR.mkdir(parents=True, exist_ok=True)

    if start():
        return 1
    ensure_database()
    if migrate():
        return 1
    print(f"Base local lista en {PGDATA} (puerto {PORT}).")
    return 0


def main() -> int:
    args = sys.argv[1:]
    command = args[0] if args else "status"
    if command == "setup":
        build_dir = None
        if "--pgvector" in args:
            index = args.index("--pgvector")
            if index + 1 >= len(args):
                print("Falta la carpeta después de --pgvector.")
                return 2
            build_dir = Path(args[index + 1])
        return setup(build_dir)
    actions = {"start": start, "stop": stop, "status": status,
               "migrate": lambda: start() or migrate()}
    if command in actions:
        return actions[command]()
    print("Uso: python scripts/local_db.py [setup --pgvector <carpeta> | start | stop | status | migrate]")
    return 2


if __name__ == "__main__":
    sys.exit(main())
