"""
Aislamiento de la suite respecto del `.env` local.

Los servicios leen el `.env` de la raíz al importarse. Si ahí hay una ANTHROPIC_API_KEY real,
el servicio de agentes resuelve el proveedor como `anthropic` y los tests llaman a la API de
pago (lentos, no deterministas y con costo). Las variables de entorno tienen precedencia sobre
el `.env` en pydantic-settings, así que basta con fijarlas vacías antes de que se importe nada.
Un test que necesite el proveedor real lo configura explícitamente con `monkeypatch`.

Lo mismo con el almacén de los agentes: con `AGENTS_STORE=postgres` en el `.env`, los tests de la
API abrirían conexiones de asyncpg en un bucle de eventos y las reusarían en otro. Las pruebas
contra Postgres construyen sus stores explícitamente con `build_stores`.
"""
import os

os.environ["ANTHROPIC_API_KEY"] = ""
os.environ.pop("ANTHROPIC_AUTH_TOKEN", None)
os.environ["LLM_PROVIDER"] = "auto"
os.environ["AGENTS_STORE"] = "in_memory"
