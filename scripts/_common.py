"""Shared utilities for pipeline scripts."""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path
from typing import Any

from dotenv import load_dotenv

load_dotenv()


def env(key: str, default: str | None = None, required: bool = False) -> str:
    val = os.getenv(key, default)
    if required and not val:
        sys.stderr.write(f"[FATAL] missing env var: {key}\n")
        sys.exit(2)
    return val or ""


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def dump_json(path: Path, data: Any) -> None:
    path.write_text(
        json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8"
    )


def episode_dir(arg: str) -> Path:
    p = Path(arg).resolve()
    if not p.exists():
        sys.stderr.write(f"[FATAL] episode dir not found: {p}\n")
        sys.exit(2)
    return p


def log(msg: str) -> None:
    print(msg, flush=True)
