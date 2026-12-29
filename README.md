# Personal Music Score Creator Skill

An independent, local-first music score and singing-creation Skill. The default singing backend is **SoulX-Singer** (Apache-2.0). No paid inference API or recurring AI subscription is required for local generation.

## What it does

- Local singing-voice synthesis using score/MIDI-note or melody/F0 conditioning.
- Mandarin, English and Cantonese singing support in the upstream model.
- Local WAV output; optional MP3 export using a separately installed encoder.
- A modular path for lyric transcription, note transcription and MIDI correction.
- Model downloads are on-demand and stay outside this Git repository.

## Install

Use a dedicated Python 3.10 or 3.11 environment. Install Git first.

```bash
python -m venv .venv
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -U pip huggingface_hub
python scripts/install_soulx.py --skip-deps
```

The default MeanFlow checkpoint is about 2.8 GB. The original checkpoint is available with `--checkpoint model.pt`. The optional upstream transcription/separation model pack is several GB and is only downloaded if explicitly requested:

```bash
python scripts/install_soulx.py --with-preprocess --skip-deps
```

Install the upstream runtime dependencies in a compatible environment before inference. Its requirements include large and platform-sensitive packages (PyTorch, NeMo and SageAttention); do not assume a one-command Windows install will work. The upstream project also publishes **Loxi Singer Studio** desktop installers for Windows, macOS and Linux, which may be the easier local GUI route.

## Generate singing

The inference adapter calls the official upstream CLI. It requires:
1. a reference singing WAV and matching prompt metadata;
2. target metadata containing lyric text, phonemes, note durations, note pitches and timing;
3. a compatible local PyTorch environment.

```bash
python adapters/soulx_singer.py \\
  --prompt-wav ./reference.wav \\
  --prompt-metadata ./reference.json \\
  --target-metadata ./target.json \\
  --output-dir ./outputs \\
  --control score
```

The output is `outputs/generated.wav` (24 kHz). Raw lyrics alone are not a valid input to the upstream inference CLI. The upstream preprocessing toolkit can separate vocals, transcribe lyrics and notes, then export metadata; its results should be reviewed and corrected in the MIDI editor.

## Cost and privacy

- No paid API key or per-request inference charge.
- Model weights are downloaded once and reused locally.
- Disk space, electricity and the user's own hardware are still required.
- The model does not upload generated audio to a cloud inference API.
- Do not use a voice reference without permission; check rights for lyrics, compositions and recordings.

## Current limitations

This Skill integrates the singing backend, but a full guided lyric-to-song workflow still needs a metadata preparation UI/pipeline and a successful end-to-end WAV playback test on the target computer. Downloading a checkpoint is not proof that singing works. CPU inference may be extremely slow; CUDA GPU is recommended.

## Upstream

- Code and Windows/macOS/Linux desktop app: https://github.com/Soul-AILab/SoulX-Singer
- Model weights: https://huggingface.co/Soul-AILab/SoulX-Singer
- Preprocessing models: https://huggingface.co/Soul-AILab/SoulX-Singer-Preprocess
