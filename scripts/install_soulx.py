#!/usr/bin/env python3
"""Download the official SoulX-Singer source and model assets into a user cache."""
from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path

from huggingface_hub import snapshot_download

ROOT = Path(__file__).resolve().parents[1]
CACHE = Path(os.environ.get("PERSONAL_MUSIC_MODEL_DIR", Path.home() / ".cache" / "personal-music-score-creator"))
SOURCE = CACHE / "upstream" / "SoulX-Singer"
MODEL = CACHE / "models" / "SoulX-Singer"
PREPROCESS = CACHE / "models" / "SoulX-Singer-Preprocess"
REPO_URL = "https://github.com/Soul-AILab/SoulX-Singer.git"


def run(cmd: list[str]) -> None:
    print("+", " ".join(cmd), flush=True)
    subprocess.run(cmd, check=True)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--skip-deps", action="store_true", help="Do not install upstream Python requirements")
    args = parser.parse_args()

    CACHE.mkdir(parents=True, exist_ok=True)
    SOURCE.parent.mkdir(parents=True, exist_ok=True)
    MODEL.parent.mkdir(parents=True, exist_ok=True)

    if not SOURCE.exists():
        run(["git", "clone", "--depth", "1", REPO_URL, str(SOURCE)])
    else:
        print(f"Using existing upstream source: {SOURCE}")

    if not args.skip_deps:
        run([sys.executable, "-m", "pip", "install", "-r", str(SOURCE / "requirements.txt")])

    print("Downloading SoulX-Singer checkpoint and configuration...")
    snapshot_download(repo_id="Soul-AILab/SoulX-Singer", local_dir=str(MODEL))
    print("Downloading official preprocessing assets...")
    snapshot_download(repo_id="Soul-AILab/SoulX-Singer-Preprocess", local_dir=str(PREPROCESS))

    checkpoint = MODEL / "model.pt"
    if not checkpoint.exists():
        candidates = list(MODEL.rglob("model.pt"))
        if candidates:
            checkpoint = candidates[0]
    if not checkpoint.exists():
        raise FileNotFoundError(
            f"Downloaded model but could not find model.pt under {MODEL}. "
            "Inspect the upstream repository layout before inference."
        )

    print("\nSoulX-Singer assets are installed.")
    print(f"Source: {SOURCE}")
    print(f"Model: {MODEL}")
    print(f"Preprocess assets: {PREPROCESS}")
    print("Next: prepare reference/target metadata, then run adapters/soulx_singer.py.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except subprocess.CalledProcessError as exc:
        print(f"Installation command failed with exit code {exc.returncode}", file=sys.stderr)
        raise SystemExit(exc.returncode)
