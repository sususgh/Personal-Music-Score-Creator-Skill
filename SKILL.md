---
name: Personal-Music-Score-Creator
description: Create and analyze music scores and generate singing audio using local open-source singing models without paid inference APIs.
---

# Personal Music Score Creator

## Core rule
When asked to sing, invoke an actual singing-voice synthesis backend. Lyric analysis, TTS narration, humming descriptions or song recognition do not count as singing.

## Default engine: SoulX-Singer
Use SoulX-Singer locally. It supports Mandarin, English and Cantonese, with score (MIDI-note) and melody (F0) conditioning. The upstream code and weights are published under Apache-2.0. Do not route inference to a paid API.

## Installation
1. Create a dedicated Python 3.10/3.11 environment.
2. Install Git and huggingface_hub.
3. Run `python scripts/install_soulx.py --skip-deps` to fetch source and the ~2.8 GB MeanFlow checkpoint.
4. Install upstream runtime dependencies in a compatible environment. Its dependency set includes platform-sensitive GPU/audio packages; Windows users should consider the official Loxi Singer Studio desktop app if pip installation fails.
5. The optional preprocessing model repository is several GB; only download it when the user explicitly wants local automatic vocal separation/transcription, using `--with-preprocess`.

## Singing input contract
The official inference CLI needs:
- reference singing WAV;
- matching prompt metadata JSON produced by the upstream preprocessing pipeline;
- target metadata JSON with time, duration, lyric text, phonemes, note_pitch and note_type (plus F0 for melody conditioning).

Raw lyrics by themselves are insufficient. If the user provides only lyrics, explain that a melody/score and phoneme/timing alignment must first be created or transcribed. Never invent a finished WAV when inference has not run.

## Output and verification
1. Generate WAV with `adapters/soulx_singer.py`.
2. Verify it is a valid 24 kHz WAV with non-zero audio frames.
3. Keep WAV as the master; MP3 export is a separate step using an installed encoder.
4. A release is not complete until a rights-cleared short test is rendered and played back on the target device.

## Privacy and rights
Local inference does not require uploading user audio to a paid inference API. Use only voice references with consent. Respect copyright in lyrics, compositions, arrangements and recordings. Personal listening does not automatically grant rights to reproduce or distribute copyrighted recordings.
