from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    SERVICE_NAME: str = "TelegramChannel"
    MINDOS_ENV: str = "development"

    # Token que entrega @BotFather al crear el bot. Sin él el canal no arranca.
    TELEGRAM_BOT_TOKEN: str = ""
    # IDs numéricos de usuario de Telegram, separados por comas. Vacío = nadie: el bot contesta
    # a cualquiera solo con su ID, para que la persona dueña pueda copiarlo aquí.
    TELEGRAM_ALLOWED_USER_IDS: str = ""
    # Long polling: cuánto espera Telegram antes de devolver una lista vacía de mensajes.
    TELEGRAM_POLL_TIMEOUT_SECONDS: int = 50
    TELEGRAM_API_URL: str = "https://api.telegram.org"

    # El canal habla con MindOS como cualquier cliente externo: por el Gateway y con la API key
    # de servicio, nunca directo con Agents.
    GATEWAY_URL: str = "http://localhost:8000"
    MINDOS_API_KEY: str = ""
    # Una respuesta con investigación web puede tardar más de un minuto.
    ASSISTANT_TIMEOUT_SECONDS: float = 300.0

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        # El .env de la raíz es compartido por todos los servicios.
        extra = "ignore"

    def allowed_user_ids(self) -> frozenset[int]:
        ids = set()
        for raw in self.TELEGRAM_ALLOWED_USER_IDS.replace(";", ",").split(","):
            raw = raw.strip()
            if raw.lstrip("-").isdigit():
                ids.add(int(raw))
        return frozenset(ids)


settings = Settings()
