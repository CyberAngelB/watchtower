"""Config: every knob comes from env; SOURCE_MODE flips mock <-> live <-> trap-pack with no code change."""
from __future__ import annotations

import os
from dataclasses import dataclass


class ConfigError(ValueError):
    pass


VALID_MODES = ("mock", "live", "trap-pack")


@dataclass(frozen=True)
class Config:
    source_mode: str = "mock"
    keenable_api_key: str | None = None
    keenable_api_base: str = "https://api.keenable.ai"
    keenable_mcp_url: str = "https://api.keenable.ai/mcp"
    fetch_timeout_s: float = 10.0
    data_dir: str = "data"
    briefs_dir: str = "briefs"
    source_dir: str = "tests/trap-pack/traps"


def load_config(env: dict[str, str] | None = None) -> Config:
    e = env if env is not None else os.environ
    mode = e.get("SOURCE_MODE", "mock").strip().lower()
    if mode not in VALID_MODES:
        raise ConfigError(f"SOURCE_MODE must be one of {VALID_MODES}, got {mode!r}")
    try:
        timeout = float(e.get("FETCH_TIMEOUT_S", "10"))
    except ValueError:
        raise ConfigError("FETCH_TIMEOUT_S must be a number")
    if timeout <= 0:
        raise ConfigError("FETCH_TIMEOUT_S must be positive")
    return Config(
        source_mode=mode,
        keenable_api_key=e.get("KEENABLE_API_KEY") or None,
        keenable_api_base=e.get("KEENABLE_API_BASE", "https://api.keenable.ai"),
        keenable_mcp_url=e.get("KEENABLE_MCP_URL", "https://api.keenable.ai/mcp"),
        fetch_timeout_s=timeout,
        data_dir=e.get("DATA_DIR", "data"),
        briefs_dir=e.get("BRIEFS_DIR", "briefs"),
        source_dir=e.get("SOURCE_DIR", "tests/trap-pack/traps"),
    )
