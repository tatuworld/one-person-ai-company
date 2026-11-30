from functools import lru_cache
from pathlib import Path
from typing import Literal, Self

from pydantic import AliasChoices, Field, SecretStr, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy import URL, make_url

REPOSITORY_ROOT = Path(__file__).resolve().parents[4]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=REPOSITORY_ROOT / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    database_url: SecretStr | None = Field(default=None, validation_alias="DATABASE_URL")
    postgres_db: str | None = Field(default=None, min_length=1)
    postgres_user: str | None = Field(default=None, min_length=1)
    postgres_password: SecretStr | None = Field(default=None, min_length=1)
    postgres_host: str = Field(default="localhost", min_length=1)
    postgres_port: int = Field(default=5432, ge=1, le=65535)
    app_env: Literal["development", "test", "production"] = Field(
        default="development",
        validation_alias=AliasChoices("APP_ENV", "ENVIRONMENT"),
    )

    @model_validator(mode="after")
    def validate_database_configuration(self) -> Self:
        postgres_fields = (self.postgres_db, self.postgres_user, self.postgres_password)
        if self.database_url is None and any(value is None for value in postgres_fields):
            raise ValueError(
                "Configure DATABASE_URL or POSTGRES_DB, POSTGRES_USER, and POSTGRES_PASSWORD."
            )
        return self

    @property
    def sqlalchemy_url(self) -> URL:
        if self.database_url is not None:
            url = make_url(self.database_url.get_secret_value())
            if url.drivername in {"postgres", "postgresql"}:
                return url.set(drivername="postgresql+psycopg")
            if url.drivername == "postgresql+psycopg":
                return url
            raise ValueError("DATABASE_URL must use PostgreSQL.")

        if (
            self.postgres_db is None
            or self.postgres_user is None
            or self.postgres_password is None
        ):
            raise ValueError("PostgreSQL connection settings are incomplete.")

        return URL.create(
            drivername="postgresql+psycopg",
            username=self.postgres_user,
            password=self.postgres_password.get_secret_value(),
            host=self.postgres_host,
            port=self.postgres_port,
            database=self.postgres_db,
        )


@lru_cache
def get_settings() -> Settings:
    return Settings()
