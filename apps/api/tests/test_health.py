import asyncio

import pytest
from httpx import ASGITransport, AsyncClient, Response
from pydantic import SecretStr, ValidationError
from sqlalchemy import create_engine
from sqlalchemy.exc import SQLAlchemyError

from app.core.config import Settings
from app.main import app


def request_health() -> Response:
    async def get_health() -> Response:
        async with AsyncClient(
            transport=ASGITransport(app=app),
            base_url="http://testserver",
        ) as client:
            return await client.get("/health")

    return asyncio.run(get_health())


def test_health_returns_ok_when_database_is_available(monkeypatch: pytest.MonkeyPatch) -> None:
    engine = create_engine("sqlite://")
    monkeypatch.setattr("app.main.get_engine", lambda: engine)

    response = request_health()

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
    engine.dispose()


def test_health_returns_unavailable_when_database_is_down(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    def unavailable_engine() -> None:
        raise SQLAlchemyError("connection failed")

    monkeypatch.setattr("app.main.get_engine", unavailable_engine)

    response = request_health()

    assert response.status_code == 503
    assert response.json() == {"detail": "Database unavailable"}


def test_database_settings_require_all_credentials(monkeypatch: pytest.MonkeyPatch) -> None:
    for variable in ("DATABASE_URL", "POSTGRES_DB", "POSTGRES_USER", "POSTGRES_PASSWORD"):
        monkeypatch.delenv(variable, raising=False)

    with pytest.raises(ValidationError):
        Settings(_env_file=None)
    with pytest.raises(ValidationError):
        Settings(
            _env_file=None,
            postgres_db="",
            postgres_user="app",
            postgres_password=SecretStr(""),
        )


def test_database_password_is_encoded_in_connection_url() -> None:
    settings = Settings(
        _env_file=None,
        postgres_db="app",
        postgres_user="app",
        postgres_password=SecretStr("not/a-real-password"),
    )

    assert settings.sqlalchemy_url.render_as_string(hide_password=False) == (
        "postgresql+psycopg://app:not%2Fa-real-password@localhost:5432/app"
    )


def test_database_url_uses_psycopg_driver() -> None:
    settings = Settings(
        _env_file=None,
        database_url=SecretStr("postgresql://app:local-only@localhost:5432/app"),
    )

    assert settings.sqlalchemy_url.drivername == "postgresql+psycopg"
