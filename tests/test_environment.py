"""Smoke tests for the installed package and environment configuration."""

import pytest

from mapleintel.config import Settings
from mapleintel.main import main


@pytest.fixture(autouse=True)
def clean_environment(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    for key in ("MAPLEINTEL_DATA_DIR", "MAPLEINTEL_LOG_LEVEL"):
        monkeypatch.setenv(key, "")
        monkeypatch.delenv(key)


def test_defaults(tmp_path):
    settings = Settings.from_env()
    assert settings.data_dir == tmp_path / "data"
    assert settings.log_level == "INFO"


def test_dotenv_and_environment_precedence(monkeypatch, tmp_path):
    (tmp_path / ".env").write_text(
        "MAPLEINTEL_DATA_DIR=raw\nMAPLEINTEL_LOG_LEVEL=debug\n", encoding="utf-8"
    )
    monkeypatch.setenv("MAPLEINTEL_LOG_LEVEL", "warning")
    settings = Settings.from_env()
    assert settings.data_dir == tmp_path / "raw"
    assert settings.log_level == "WARNING"


@pytest.mark.parametrize(
    ("key", "value"), [("MAPLEINTEL_DATA_DIR", ""), ("MAPLEINTEL_LOG_LEVEL", "nope")]
)
def test_invalid_settings(monkeypatch, key, value):
    monkeypatch.setenv(key, value)
    with pytest.raises(ValueError, match=key):
        Settings.from_env()


def test_cli_check(capsys):
    assert main(["--check"]) == 0
    assert "MapleIntel configuration OK" in capsys.readouterr().out


def test_cli_invalid_config(monkeypatch, capsys):
    monkeypatch.setenv("MAPLEINTEL_LOG_LEVEL", "invalid")
    with pytest.raises(SystemExit) as exc:
        main(["--check"])
    assert exc.value.code == 2
    assert "MAPLEINTEL_LOG_LEVEL" in capsys.readouterr().err
