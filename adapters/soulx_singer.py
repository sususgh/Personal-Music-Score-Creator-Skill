#!/usr/bin/env python3
"""Thin, explicit adapter for the official SoulX-Singer inference CLI."""
from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path

CACHE = Path(os.environ.get("PERSONAL_MUSIC_MODEL_DIR", Path.home() / ".cache" / "personal-music-score-creator"))
SOURCE = CACHE / "upstream" / "SoulX-Singer"
MODEL = CACHE / "models" / "SoulX-Singer"


def main() -> int:
    p = argparse.ArgumentParser(description="Generate singing audio with SoulX-Singer.")
    p.add_argument("--prompt-wav", required=True, help="Rights-cleared reference singing clip")
    p.add_argument("--prompt-metadata", required=True, help="Upstream-preprocessed prompt JSON")
    p.add_argument("--target-metadata", required=True, help="Lyrics/phonemes/timing/note JSON")
    p.add_argument("--output-dir", default="./outputs")
    p.add_argument("--control", choices=("score", "melody"), default="score")
    p.add_argument("--device", default=None, help="Defaults to CUDA when available, otherwise CPU")
    p.add_argument("--pitch-shift", type=int, default=0)
    p.add_argument("--fp16", action="store_true")
    args = p.parse_args()

    inference = SOURCE / "cli" / "inference.py"
    config = SOURCE / "soulxsinger" / "config" / "soulxsinger.yaml"
    phoneset = SOURCE / "soulxsinger" / "utils" / "phoneme" / "phone_set.json"
    checkpoint = MODEL / "model.pt"
    for required in (inference, config, phoneset, checkpoint, Path(args.prompt_wav), Path(args.prompt_metadata), Path(args.target_metadata)):
        if not required.exists():
            raise FileNotFoundError(f"Required file not found: {required}")

    device = args.device
    if device is None:
        try:
            import torch
            device = "cuda" if torch.cuda.is_available() else "cpu"
        except Exception:
            device = "cpu"
    if device.startswith("cuda") and args.fp16 is False:
        print("Tip: pass --fp16 for lower-memory CUDA inference when supported.")

    env = os.environ.copy()
    env["PYTHONPATH"] = str(SOURCE) + os.pathsep + env.get("PYTHONPATH", "")
    cmd = [
        sys.executable, str(inference),
        "--device", device,
        "--model_path", str(checkpoint),
        "--config", str(config),
        "--prompt_wav_path", str(Path(args.prompt_wav).resolve()),
        "--prompt_metadata_path", str(Path(args.prompt_metadata).resolve()),
        "--target_metadata_path", str(Path(args.target_metadata).resolve()),
        "--phoneset_path", str(phoneset),
        "--save_dir", str(Path(args.output_dir).resolve()),
        "--control", args.control,
        "--pitch_shift", str(args.pitch_shift),
        "--auto_shift",
    ]
    if args.fp16:
        cmd.append("--fp16")
    subprocess.run(cmd, check=True, cwd=SOURCE, env=env)
    output = Path(args.output_dir).resolve() / "generated.wav"
    if not output.exists() or output.stat().st_size == 0:
        raise RuntimeError("SoulX-Singer inference exited without a non-empty generated.wav")
    print(f"SUCCESS: {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
