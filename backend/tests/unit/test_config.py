"""
Settings parsing for list values.

Regression: .env.example documents comma-separated lists
(ALLOWED_ORIGINS=a,b), but pydantic-settings JSON-decodes list fields first,
so copying .env.example to .env crashed the API at startup with SettingsError.
"""

from __future__ import annotations

from collections.abc import Iterator
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app.config import Settings, get_settings

ENV_EXAMPLE = Path(__file__).resolve().parents[2] / ".env.example"


@pytest.fixture
def isolated_cwd(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Iterator[Path]:
    """Relative data dirs in the settings get created under tmp_path."""
    monkeypatch.chdir(tmp_path)
    get_settings.cache_clear()
    yield tmp_path
    get_settings.cache_clear()


def test_comma_separated_lists_parse(isolated_cwd: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("ALLOWED_ORIGINS", "http://localhost:8080, http://localhost:5173")
    monkeypatch.setenv("ALLOWED_EXTENSIONS", "pdf,txt")
    monkeypatch.setenv("ALLOWED_MIME_PREFIXES", "application/pdf,text/plain")
    s = Settings()
    assert s.allowed_origins == ["http://localhost:8080", "http://localhost:5173"]
    assert s.allowed_extensions == ["pdf", "txt"]
    assert s.allowed_mime_prefixes == ["application/pdf", "text/plain"]


def test_json_list_still_parses(isolated_cwd: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("ALLOWED_ORIGINS", '["http://localhost:8080"]')
    assert Settings().allowed_origins == ["http://localhost:8080"]


def test_env_example_loads(isolated_cwd: Path) -> None:
    s = Settings(_env_file=ENV_EXAMPLE)  # type: ignore[call-arg]
    assert s.allowed_origins == ["http://localhost:5173", "http://localhost:3000"]
    assert s.allowed_extensions == ["pdf", "txt", "docx"]
    assert s.max_upload_bytes == 10 * 1024 * 1024


def test_cors_allows_configured_origin_only(
    tmp_data_dir: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("ALLOWED_ORIGINS", "http://localhost:8080")
    get_settings.cache_clear()
    from app.main import create_app

    try:
        with TestClient(create_app()) as c:
            preflight = {
                "Access-Control-Request-Method": "POST",
                "Access-Control-Request-Headers": "content-type",
            }
            ok = c.options(
                "/api/v1/predict", headers={"Origin": "http://localhost:8080", **preflight}
            )
            assert ok.status_code == 200
            assert ok.headers["access-control-allow-origin"] == "http://localhost:8080"

            bad = c.options(
                "/api/v1/predict", headers={"Origin": "https://evil.example", **preflight}
            )
            assert "access-control-allow-origin" not in bad.headers
    finally:
        get_settings.cache_clear()
