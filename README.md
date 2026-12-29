# Personal Music Score Creator Skill

An independent hybrid music-creation Skill. The first integrated singing backend is **SoulX-Singer** (Apache-2.0 code/model license as published by its authors), with optional VocalRender support planned as a separate backend because its current model card specifies CC-BY-NC-SA-4.0.

## What this release adds

- SoulX-Singer local singing-voice synthesis backend.
- Model/runtime installer that downloads code and weights on demand; large model weights are deliberately not committed to this Skill repository.
- Score-conditioned (MIDI-note) and melody-conditioned inference paths through the upstream inference CLI.
- Device selection: CUDA when available, otherwise CPU (CPU generation may be very slow).
- Clear input contract: a reference singing clip + its preprocessed prompt metadata + target lyric/note metadata.
- No claim of one-click lyric-to-song transcription: score/phoneme metadata preparation remains a distinct preprocessing stage.

## Install

Use Python 3.10 in a dedicated environment:

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -U pip
python scripts/install_soulx.py
```

The installer fetches the official SoulX-Singer repository and Hugging Face model repositories into a local cache. Review the upstream license and model-card terms before use.

## Run singing inference

After preparing a reference clip and metadata JSON files in the upstream SoulX-Singer format:

```bash
python adapters/soulx_singer.py \
  --prompt-wav /path/to/reference.wav \
  --prompt-metadata /path/to/reference.json \
  --target-metadata /path/to/lyrics_notes.json \
  --output-dir ./outputs \
  --control score
```

The result is `outputs/generated.wav` (24 kHz mono). The target metadata schema is documented by the upstream examples; it includes language, time, duration, text, phoneme, note_pitch, note_type, and (for melody conditioning) f0.

## Important boundaries

- This repository contains integration code, not the multi-gigabyte model weights.
- The model requires a suitable reference singing sample and correctly prepared metadata; raw lyrics alone are not sufficient for the upstream inference CLI.
- Do not clone or imitate a real person's voice without permission. Respect rights in lyrics, compositions, recordings, and reference voices.
- CPU fallback is functional in principle but can be impractically slow. GPU/CUDA is strongly recommended.
- VocalRender is not bundled as the default backend because its published checkpoint license is non-commercial/share-alike; it must remain separately gated.

## Upstream

- SoulX-Singer code: https://github.com/Soul-AILab/SoulX-Singer
- SoulX-Singer model: https://huggingface.co/Soul-AILab/SoulX-Singer
- Preprocessing model: https://huggingface.co/Soul-AILab/SoulX-Singer-Preprocess
