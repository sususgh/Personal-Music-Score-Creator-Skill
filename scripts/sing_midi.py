#!/usr/bin/env python3
"""Turn a lyric-annotated MIDI file into a local SoulX-Singer vocal WAV."""
from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path

CACHE = Path(os.environ.get(
    "PERSONAL_MUSIC_MODEL_DIR",
    Path.home() / ".cache" / "personal-music-score-creator",
)).expanduser()
SOURCE = CACHE / "upstream" / "SoulX-Singer"


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--midi", required=True, help="MIDI with one lyric event per sung note")
    p.add_argument("--prompt-wav", required=True, help="Reference singing WAV you are permitted to use")
    p.add_argument("--prompt-metadata", required=True, help="Metadata created by SoulX preprocessing for that WAV")
    p.add_argument("--language", choices=("Mandarin", "English", "Cantonese"), default="Mandarin")
    p.add_argument("--output-dir", default="./outputs")
    p.add_argument("--device", default=None)
    p.add_argument("--checkpoint", choices=("model-mf.pt", "model.pt"), default="model-mf.pt")
    p.add_argument("--fp16", action="store_true")
    p.add_argument("--private-mode", action="store_true", default=True,
                   help="Default: keep inference offline and disable common model telemetry.")
    p.add_argument("--allow-network", action="store_true",
                   help="Explicitly allow network access during inference (not normally needed).")
    args = p.parse_args()

    midi = Path(args.midi).resolve()
    prompt_wav = Path(args.prompt_wav).resolve()
    prompt_metadata = Path(args.prompt_metadata).resolve()
    if not midi.is_file() or not prompt_wav.is_file() or not prompt_metadata.is_file():
        raise FileNotFoundError("MIDI, prompt WAV and matching prompt metadata must all exist locally.")
    if not (SOURCE / "cli" / "inference.py").is_file():
        raise FileNotFoundError("SoulX-Singer source is not installed. Run scripts/install_soulx.py first.")
    if not (CACHE / "models" / "SoulX-Singer" / args.checkpoint).is_file():
        raise FileNotFoundError("Singing checkpoint is not installed. Run scripts/install_soulx.py first.")

    out_dir = Path(args.output_dir).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    target_meta = out_dir / "target_metadata.json"

    env = os.environ.copy()
    env["PYTHONPATH"] = str(SOURCE) + os.pathsep + env.get("PYTHONPATH", "")
    if args.private_mode and not args.allow_network:
        env.update({
            "HF_HUB_OFFLINE": "1",
            "TRANSFORMERS_OFFLINE": "1",
            "HF_DATASETS_OFFLINE": "1",
            "DO_NOT_TRACK": "1",
            "HF_HUB_DISABLE_TELEMETRY": "1",
            "WANDB_DISABLED": "true",
        })

    cmd = [
        sys.executable, "-m", "preprocess.tools.midi_parser",
        "--midi", str(midi),
        "--meta", str(target_meta),
        "--midi2meta",
        "--language", args.language,
    ]
    subprocess.run(cmd, check=True, cwd=SOURCE, env=env)

    adapter = Path(__file__).resolve().parents[1] / "adapters" / "soulx_singer.py"
    run = [
        sys.executable, str(adapter),
        "--prompt-wav", str(prompt_wav),
        "--prompt-metadata", str(prompt_metadata),
        "--target-metadata", str(target_meta),
        "--output-dir", str(out_dir),
        "--checkpoint", args.checkpoint,
    ]
    if args.device:
        run += ["--device", args.device]
    if args.fp16:
        run.append("--fp16")
    if args.private_mode and not args.allow_network:
        run.append("--private-mode")
    subprocess.run(run, check=True, env=env)
    print(f"Finished singing WAV: {out_dir / 'generated.wav'}")
    print("Private Studio: inference ran with offline model-loading flags; no upload step is implemented.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
