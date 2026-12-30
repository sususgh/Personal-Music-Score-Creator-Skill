#!/usr/bin/env python3
"""Invoke the official SoulX-Singer CLI with validated local paths."""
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
MODEL = CACHE / "models" / "SoulX-Singer"


def main() -> int:
    p = argparse.ArgumentParser(description="Generate singing audio with SoulX-Singer.")
    p.add_argument("--prompt-wav", required=True)
    p.add_argument("--prompt-metadata", required=True)
    p.add_argument("--target-metadata", required=True)
    p.add_argument("--output-dir", default="./outputs")
    p.add_argument("--checkpoint", choices=("model-mf.pt", "model.pt"), default="model-mf.pt")
    p.add_argument("--control", choices=("score", "melody"), default="score")
    p.add_argument("--device", default=None)
    p.add_argument("--pitch-shift", type=int, default=0)
    p.add_argument("--fp16", action="store_true")
    p.add_argument("--private-mode", action="store_true",
                   help="Force offline model loading and disable common telemetry.")
    args = p.parse_args()

    inference = SOURCE / "cli" / "inference.py"
    config = SOURCE / "soulxsinger" / "config" / "soulxsinger.yaml"
    phoneset = SOURCE / "soulxsinger" / "utils" / "phoneme" / "phone_set.json"
    checkpoint = MODEL / args.checkpoint
    required = [inference, config, phoneset, checkpoint,
                Path(args.prompt_wav), Path(args.prompt_metadata), Path(args.target_metadata)]
    missing = [str(x) for x in required if not x.is_file()]
    if missing:
        raise FileNotFoundError("Missing required files:\n- " + "\n- ".join(missing))

    device = args.device
    if device is None:
        try:
            import torch
            device = "cuda" if torch.cuda.is_available() else "cpu"
        except Exception:
            device = "cpu"
    if device.startswith("cuda"):
        import torch
        if not torch.cuda.is_available():
            raise RuntimeError("CUDA was requested but PyTorch cannot see a CUDA device.")
    elif args.fp16:
        raise SystemExit("--fp16 is only supported for CUDA inference.")

    env = os.environ.copy()
    env["PYTHONPATH"] = str(SOURCE) + os.pathsep + env.get("PYTHONPATH", "")
    if args.private_mode:
        env.update({
            "HF_HUB_OFFLINE": "1",
            "TRANSFORMERS_OFFLINE": "1",
            "HF_DATASETS_OFFLINE": "1",
            "DO_NOT_TRACK": "1",
            "HF_HUB_DISABLE_TELEMETRY": "1",
            "WANDB_DISABLED": "true",
        })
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
    if not output.is_file() or output.stat().st_size <= 44:
        raise RuntimeError("Inference did not produce a valid, non-empty WAV file.")
    try:
        import soundfile as sf
        info = sf.info(str(output))
        if info.frames <= 0 or info.samplerate != 24000:
            raise RuntimeError(f"Unexpected WAV output: {info}")
        print(f"SUCCESS: {output} ({info.duration:.2f}s, {info.samplerate} Hz)")
    except ImportError:
        print(f"SUCCESS: {output} (install soundfile to inspect audio metadata)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
