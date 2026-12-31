#!/usr/bin/env python3
"""Offline, read-only asset inventory and SHA-256 manifest generator."""
from __future__ import annotations

import argparse
import hashlib
import json
import mimetypes
import os
from pathlib import Path
import stat
import sys
from datetime import datetime, timezone

SIGNATURES = (
    (b"\\x89PNG\\r\\n\\x1a\\n", "image/png"),
    (b"\\xff\\xd8\\xff", "image/jpeg"),
    (b"GIF87a", "image/gif"),
    (b"GIF89a", "image/gif"),
    (b"RIFF", "application/riff"),
    (b"glTF", "model/gltf-binary"),
    (b"PK\\x03\\x04", "application/zip"),
    (b"OggS", "application/ogg"),
    (b"fLaC", "audio/flac"),
    (b"ID3", "audio/mpeg"),
)

def detect_type(path: Path, head: bytes) -> tuple[str, str]:
    for signature, media_type in SIGNATURES:
        if head.startswith(signature):
            return media_type, "signature"
    guessed, _ = mimetypes.guess_type(path.name)
    return guessed or "application/octet-stream", "extension_guess" if guessed else "unknown"

def digest_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()

def inventory(root: Path) -> dict:
    root = root.resolve(strict=True)
    if not root.is_dir():
        raise ValueError("input path must be a directory")
    assets = []
    for current, dirs, names in os.walk(root, followlinks=False):
        current_path = Path(current)
        dirs[:] = sorted(d for d in dirs if not (current_path / d).is_symlink())
        for name in sorted(names):
            path = current_path / name
            try:
                info = path.lstat()
                if not stat.S_ISREG(info.st_mode):
                    continue
                with path.open("rb") as stream:
                    head = stream.read(32)
                media_type, detection = detect_type(path, head)
                relative = path.relative_to(root).as_posix()
                assets.append({
                    "asset_id": hashlib.sha256(relative.encode("utf-8")).hexdigest()[:24],
                    "path": relative,
                    "size_bytes": info.st_size,
                    "sha256": digest_file(path),
                    "media_type": media_type,
                    "media_type_detection": detection,
                    "license_status": "unknown",
                    "source": {"kind": "local_staging", "uri": None},
                    "engine_compatibility": {"status": "not_assessed", "targets": []},
                })
            except (OSError, PermissionError) as exc:
                assets.append({
                    "path": path.relative_to(root).as_posix(),
                    "inventory_error": type(exc).__name__,
                    "license_status": "unknown",
                })
    return {
        "schema_version": "1.0.0",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "inventory_root_label": root.name,
        "policy": {
            "network_used": False,
            "files_modified": False,
            "archives_extracted": False,
            "code_executed": False,
            "license_default": "unknown",
        },
        "assets": assets,
    }

def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--output", type=Path, default=Path("asset-manifest.json"))
    args = parser.parse_args(argv)
    try:
        manifest = inventory(args.directory)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(manifest, indent=2) + "\\n", encoding="utf-8")
    except (OSError, ValueError) as exc:
        print(f"asset-pipeline: {exc}", file=sys.stderr)
        return 2
    print(f"Inventoried {len(manifest['assets'])} entries -> {args.output}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
