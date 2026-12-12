# Copyright (C) 2026 Samyak Kothare
# SPDX-License-Identifier: AGPL-3.0-or-later

import json
import os
import shutil
import time
import uuid
from pathlib import Path


def read_json(path: Path, default):
    if not path.exists():
        return default
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise SystemExit(f"Cannot safely read {path.name}: {exc}")
    if not isinstance(value, type(default)):
        raise SystemExit(f"Unexpected JSON structure in {path.name}")
    return value


def atomic_write(path: Path, data: dict):
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(
        json.dumps(data, indent=2),
        encoding="utf-8"
    )
    os.replace(temporary, path)


def normalized(path: Path) -> str:
    return str(path.resolve()).casefold()


def main():
    vault_value = os.environ.get("JARVIS_VAULT_PATH")
    if not vault_value:
        raise SystemExit(
            "Set JARVIS_VAULT_PATH to your existing Obsidian vault "
            "before running this helper."
        )

    vault_path = Path(vault_value).expanduser().resolve()
    if not vault_path.is_dir():
        raise SystemExit(
            "The specified vault directory does not exist. "
            "Create or select it explicitly first."
        )

    appdata = os.environ.get("APPDATA")
    if not appdata:
        raise SystemExit("Windows APPDATA environment variable is missing.")

    obsidian_dir = Path(appdata) / "obsidian"
    obsidian_file = obsidian_dir / "obsidian.json"
    backup_file = obsidian_dir / "obsidian.json.bak"

    obsidian_dir.mkdir(parents=True, exist_ok=True)

    data = read_json(obsidian_file, {})
    vaults = data.setdefault("vaults", {})
    if not isinstance(vaults, dict):
        raise SystemExit("Obsidian vault registry has an unexpected format.")

    existing_id = next(
        (
            key for key, entry in vaults.items()
            if isinstance(entry, dict)
            and entry.get("path")
            and normalized(Path(entry["path"])) == normalized(vault_path)
        ),
        None,
    )

    vault_id = existing_id or uuid.uuid4().hex[:16]
    vaults[vault_id] = {
        "path": vault_path.as_posix(),
        "ts": int(time.time() * 1000),
        "open": True,
    }

    if obsidian_file.exists():
        shutil.copy2(obsidian_file, backup_file)

    atomic_write(obsidian_file, data)

    app_dir = vault_path / ".obsidian"
    app_dir.mkdir(parents=True, exist_ok=True)

    app_file = app_dir / "app.json"
    app_data = read_json(app_file, {})
    app_data["alwaysUpdateLinks"] = True
    atomic_write(app_file, app_data)

    print("Obsidian vault registration completed successfully.")
    print(f"Vault registry ID: {vault_id}")


if __name__ == "__main__":
    main()