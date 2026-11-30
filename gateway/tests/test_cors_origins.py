"""
`DASHBOARD_URL` admite varios orígenes separados por comas: la consola local y, si se publica,
la de otro dominio. CORS compara el origen como texto exacto, así que se limpian espacios y la
barra final que el navegador nunca manda.
"""
from gateway.src.config import Settings


def test_a_single_origin_stays_as_before():
    assert Settings(DASHBOARD_URL="http://localhost:3000").dashboard_origins == ["http://localhost:3000"]


def test_several_origins_are_split_and_normalized():
    settings = Settings(DASHBOARD_URL=" http://localhost:3000 , https://mindos.vercel.app/ ,,")
    assert settings.dashboard_origins == ["http://localhost:3000", "https://mindos.vercel.app"]
