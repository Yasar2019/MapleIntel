"""Local application configuration."""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv


@dataclass(frozen=True)
class Settings:
    data_dir: Path
    log_level: str

    @classmethod
    def from_env(cls, env_file: Path | None = None) -> Settings:
        load_dotenv(
            env_file if env_file is not None else Path.cwd() / ".env",
            override=False,
        )
        data_dir = os.getenv("MAPLEINTEL_DATA_DIR", "data").strip()
        log_level = os.getenv("MAPLEINTEL_LOG_LEVEL", "INFO").strip().upper()
        if not data_dir:
            raise ValueError("MAPLEINTEL_DATA_DIR must not be empty")
        if log_level not in {"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"}:
            raise ValueError("MAPLEINTEL_LOG_LEVEL must be a valid logging level")
        return cls(Path(data_dir).expanduser().resolve(), log_level)
