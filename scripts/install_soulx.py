#!/usr/bin/env python3
"""Install SoulX-Singer locally. Large optional preprocessing assets are opt-in."""
from __future__ import annotations

import argparse
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path

from huggingface_hub import snapshot_download

CACHE = Path(os.environ.get(
    "PERSONAL_MUSIC_MODEL_DIR",
    Path.home() / ".cache" / "personal-music-score-creator",
)).expanduser()
SOURCE = CACHE / "upstream" / "SoulX-Singer"
MODEL = CACHE / "models" / "SoulX-Singer"
PREPROCESS = CACHE / "models" / "SoulX-Singer-Preprocess"
REPO_URL = "https://github.com/Soul-AILab/SoulX-Singer.git"


def run(cmd: list[str]) -> None:
    print("+", " ".join(cmd), flush=True)
    subprocess.run(cmd, check=True)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--with-preprocess", action="store_true",
                        help="Also download the large transcription/separation models (several GB).")
    parser.add_argument("--skip-deps", action="store_true",
                        help="Do not install upstream Python requirements.")
    parser.add_argument("--checkpoint", choices=("model-mf.pt", "model.pt"),
                        default="model-mf.pt",
                        help="MeanFlow checkpoint (recommended) or original checkpoint.")
    args = parser.parse_args()

    if sys.version_info < (3, 10) or sys.version_info >= (3, 12):
        raise SystemExit("Use Python 3.10 or 3.11 in a dedicated environment.")
    if shutil.which("git") is None:
        raise SystemExit("Git is required. Install Git and retry.")
    CACHE.mkdir(parents=True, exist_ok=True)
    SOURCE.parent.mkdir(parents=True, exist_ok=True)
    MODEL.mkdir(parents=True, exist_ok=True)

    if not SOURCE.exists():
        run(["git", "clone", "--depth", "1", REPO_URL, str(SOURCE)])
    elif not (SOURCE / "cli" / "inference.py").exists():
        raise SystemExit(f"Existing source directory is incomplete: {SOURCE}. Move it aside and retry.")

    print(f"Platform: {platform.platform()}")
    print("Note: upstream requirements include heavyweight platform-sensitive packages.")
    print("On Windows, use the official Loxi Singer Studio desktop release if dependency installation fails.")
    if not args.skip_deps:
        run([sys.executable, "-m", "pip", "install", "-r", str(SOURCE / "requirements.txt")])

    print(f"Downloading {args.checkpoint} (about 2.8 GB)...")
    snapshot_download(
        repo_id="Soul-AILab/SoulX-Singer",
        local_dir=str(MODEL),
        allow_patterns=[args.checkpoint],
    )
    checkpoint = MODEL / args.checkpoint
    if not checkpoint.is_file():
        raise FileNotFoundError(f"Checkpoint download did not produce {checkpoint}")

    if args.with_preprocess:
        print("Installing optional preprocessing dependencies...")
        run([sys.executable, "-m", "pip", "install", "-r",
             str(SOURCE / "preprocess" / "requirements.txt")])
        print("Downloading optional preprocessing assets (several GB)...")
        snapshot_download(repo_id="Soul-AILab/SoulX-Singer-Preprocess",
                          local_dir=str(PREPROCESS))

    print("\nModel checkpoint downloaded.")
    print(f"Source: {SOURCE}")
    print(f"Checkpoint: {checkpoint}")
    print(f"Preprocess assets: {'downloaded' if args.with_preprocess else 'not downloaded (opt-in)'}")
    print("Next: run the adapter with a reference WAV and upstream-format metadata JSON.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except subprocess.CalledProcessError as exc:
        print(f"Installation command failed with exit code {exc.returncode}", file=sys.stderr)
        raise SystemExit(exc.returncode)
