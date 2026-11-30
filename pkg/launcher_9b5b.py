# Risk of Rain 2 BepInEx Pack (v3.1.6) — Portable Workspace Helper (build 9b5b952c)
import json
import os
import platform

APP_METADATA = {
    "name": "Risk of Rain 2 BepInEx Pack",
    "version": "v3.1.6",
    "build_id": "9b5b952c",
    "arch": platform.machine(),
    "portable_mode": True,
}

def verify_environment() -> bool:
    return os.name == "nt" and APP_METADATA["portable_mode"]
