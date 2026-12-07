"""
Qué almacén usa el stack local: la base de `scripts/local_db.py` si existe, si no la RAM.
"""
import pytest

from scripts import dev_stack, local_db


@pytest.fixture
def data_dir(tmp_path, monkeypatch):
    monkeypatch.setattr(local_db, "PGDATA", tmp_path / "pgdata")
    monkeypatch.setattr(local_db, "STORAGE_DIR", tmp_path / "storage")
    monkeypatch.delenv("DEV_STACK_STORE", raising=False)
    return tmp_path


def _create_local_db(data_dir):
    (data_dir / "pgdata").mkdir()
    (data_dir / "pgdata" / "PG_VERSION").write_text("18\n")


def test_sin_base_local_todo_va_en_ram(data_dir):
    assert not dev_stack.persistent()
    memory = dev_stack.service_env("memory")
    assert memory["DATABASE_TYPE"] == "in_memory"
    assert memory["STORAGE_TYPE"] == "in_memory"
    assert dev_stack.service_env("agents")["AGENTS_STORE"] == "in_memory"


def test_con_base_local_memory_y_agents_guardan_en_postgres(data_dir):
    _create_local_db(data_dir)
    assert dev_stack.persistent()

    memory = dev_stack.service_env("memory")
    assert memory["DATABASE_TYPE"] == "postgres"
    assert memory["DATABASE_URL"] == local_db.database_url()
    assert memory["STORAGE_TYPE"] == "local_fs"
    assert memory["STORAGE_LOCAL_DIR"] == str(data_dir / "storage")

    agents = dev_stack.service_env("agents")
    assert agents["AGENTS_STORE"] == "postgres"
    assert agents["DATABASE_URL"] == local_db.database_url()


def test_dev_stack_store_in_memory_ignora_la_base_local(data_dir, monkeypatch):
    _create_local_db(data_dir)
    monkeypatch.setenv("DEV_STACK_STORE", "in_memory")
    assert not dev_stack.persistent()
    assert dev_stack.service_env("memory")["DATABASE_TYPE"] == "in_memory"
    assert dev_stack.service_env("agents")["AGENTS_STORE"] == "in_memory"


def test_un_env_con_agents_store_postgres_no_rompe_el_modo_ram(data_dir, monkeypatch):
    # El .env de ejemplo trae AGENTS_STORE=postgres apuntando a la base de docker-compose.
    monkeypatch.setenv("AGENTS_STORE", "postgres")
    assert dev_stack.service_env("agents")["AGENTS_STORE"] == "in_memory"


def test_prepare_store_sin_base_local_no_arranca_nada(data_dir, monkeypatch):
    def fail():
        raise AssertionError("no debía tocar PostgreSQL")

    monkeypatch.setattr(local_db, "start", fail)
    monkeypatch.setattr(local_db, "migrate", fail)
    assert dev_stack.prepare_store()


def test_prepare_store_falla_si_la_base_no_arranca(data_dir, monkeypatch):
    _create_local_db(data_dir)
    monkeypatch.setattr(local_db, "start", lambda: 1)
    monkeypatch.setattr(local_db, "migrate", lambda: 0)
    assert not dev_stack.prepare_store()


def test_install_pgvector_quita_libdir_del_control(tmp_path, monkeypatch):
    build = tmp_path / "build"
    (build / "sql").mkdir(parents=True)
    (build / "vector.dll").write_bytes(b"dll")
    (build / "vector.so").write_bytes(b"so")
    (build / "vector.control").write_text(
        "default_version = '0.8.7'\nmodule_pathname = '$libdir/vector'\n", encoding="utf-8")
    (build / "sql" / "vector--0.8.7.sql").write_text("-- sql", encoding="utf-8")
    (build / "sql" / "vector.sql").write_text("-- sin versión", encoding="utf-8")
    monkeypatch.setattr(local_db, "EXT_DIR", tmp_path / "ext")

    local_db.install_pgvector(build)

    extension = tmp_path / "ext" / "share" / "extension"
    assert "module_pathname = 'vector'" in (extension / "vector.control").read_text(encoding="utf-8")
    assert (extension / "vector--0.8.7.sql").exists()
    assert not (extension / "vector.sql").exists()
    assert any((tmp_path / "ext" / "lib").iterdir())
