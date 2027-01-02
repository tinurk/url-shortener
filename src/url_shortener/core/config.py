from pathlib import Path

from pydantic_settings import SettingsConfigDict, BaseSettings

DIR_ENV_FILES = Path(__file__).resolve().parents[3]

class PostgresqlSettings(BaseSettings):
    postgres_db: str
    postgres_user: str
    postgres_password: str
    postgres_host: str = "localhost"
    postgres_port: int = 5432

    model_config = SettingsConfigDict(env_file= DIR_ENV_FILES / ".env")

    @property
    def url_db(self):
        return (
            f"postgresql+asyncpg://{self.postgres_user}:{self.postgres_password}"
            f"@{self.postgres_host}:{self.postgres_port}/{self.postgres_db}"
        )


postgresqlsettings: PostgresqlSettings = PostgresqlSettings()
