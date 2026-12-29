---
name: Personal-Music-Score-Creator
description: Create and analyze music scores and generate singing audio using local open-source singing models. Use when the user asks for singing synthesis, MIDI/score-driven vocals, music transcription, sheet music, or audio export.
---

# Personal Music Score Creator

## Core rule
When the user asks the AI to sing, route to an actual singing-voice synthesis backend. Never treat lyric analysis, TTS narration, or song recognition as completed singing.

## Default singing engine
Use **SoulX-Singer** as the default local singing synthesis engine. It supports Mandarin, English, and Cantonese; score (MIDI-note) and melody (F0) conditioning; and zero-shot singing voice synthesis. Its upstream code/model are Apache-2.0 according to the official project/model card.

## Setup
1. Use Python 3.10 in an isolated environment.
2. Run `python scripts/install_soulx.py`.
3. Check that the model checkpoint, config, phone set, and upstream inference entry point exist.
4. Prefer CUDA when available. CPU fallback is allowed but warn that generation may be very slow.
5. Keep downloaded weights in a model cache, never inside the Skill source package or Git repository.

## Required inference inputs
SoulX-Singer's published inference interface requires:
- a reference singing audio clip;
- prompt metadata produced by the upstream preprocessing pipeline;
- target metadata containing lyrics, phonemes, timing, note pitches and note durations (and F0 when using melody control).

Use `adapters/soulx_singer.py` to invoke the upstream inference CLI. Do not invent missing metadata. If the user supplies only raw lyrics, explain that score/phoneme preparation is still required and help prepare it using the Skill's transcription/score pipeline.

## Output
Generate WAV first. Convert to MP3 only as a separate, explicit export step using an installed audio encoder. Preserve the WAV master.

## Secondary engines
VocalRender may be added as an optional score-native backend only after its model and checkpoint license is respected. Its current Hugging Face model card lists CC-BY-NC-SA-4.0; do not silently use it for commercial workflows.

## Safety and rights
Only use voice references with consent. Do not impersonate a person deceptively. Verify rights for lyrics, compositions, accompaniment, and recordings. Personal listening does not automatically grant rights to reproduce or distribute copyrighted recordings.

## Acceptance test
A release is not complete until a user-provided, rights-cleared short Mandarin lyric/score test has been rendered to a non-empty WAV file and the file can be played back. A successful download or model installation alone is not a singing test.
