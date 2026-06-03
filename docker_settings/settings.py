from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "itstep-app"
    filename: str = "itstep.json"
    login: str | None = None
    password: str | None = None
    email: str | None = None

    model_config = SettingsConfigDict(
        env_file="../docker_env/.env",
        env_file_encoding = "utf-8",
    )

settings = Settings()
