#!/usr/bin/env python3
"""Turn a lyric-annotated MIDI file into a SoulX-Singer vocal WAV."""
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
    p.add_argument("--prompt-wav", required=True, help="Consented reference singing WAV")
    p.add_argument("--prompt-metadata", required=True, help="Metadata created by SoulX preprocessing for that WAV")
    p.add_argument("--language", choices=("Mandarin", "English", "Cantonese"), default="Mandarin")
    p.add_argument("--output-dir", default="./outputs")
    p.add_argument("--device", default=None)
    p.add_argument("--checkpoint", choices=("model-mf.pt", "model.pt"), default="model-mf.pt")
    p.add_argument("--fp16", action="store_true")
    args = p.parse_args()

    midi = Path(args.midi).resolve()
    if not midi.is_file():
        raise FileNotFoundError(midi)
    target_meta = Path(args.output_dir).resolve() / "target_metadata.json"
    target_meta.parent.mkdir(parents=True, exist_ok=True)

    # Official upstream converter handles MIDI timing, lyric events, phonemes and segmentation.
    env = os.environ.copy()
    env["PYTHONPATH"] = str(SOURCE) + os.pathsep + env.get("PYTHONPATH", "")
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
        "--prompt-wav", str(Path(args.prompt_wav).resolve()),
        "--prompt-metadata", str(Path(args.prompt_metadata).resolve()),
        "--target-metadata", str(target_meta),
        "--output-dir", str(Path(args.output_dir).resolve()),
        "--checkpoint", args.checkpoint,
    ]
    if args.device:
        run += ["--device", args.device]
    if args.fp16:
        run.append("--fp16")
    subprocess.run(run, check=True)
    print(f"Finished singing WAV: {Path(args.output_dir).resolve() / 'generated.wav'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
