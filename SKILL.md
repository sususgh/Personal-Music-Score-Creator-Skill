---
name: Personal-Music-Score-Creator
description: Create music scores and generate real singing audio with a locally installed singing model, with private offline inference by default and no paid inference API.
---

# Personal Music Score Creator

## Default operating mode: Private Studio

Treat the user's computer as a private music workspace. Do not upload songs, lyrics, reference recordings, generated vocals, scores or intermediate metadata. Do not call cloud inference APIs or require a music-platform membership. The included scripts implement local inference only.

The first setup requires internet access to download the model, upstream source and dependencies. After setup, run `python scripts/install_soulx.py --offline` to verify that the source and checkpoint are cached. During singing, offline model-loading flags and common telemetry opt-outs are enabled by default. For strict network isolation, recommend disconnecting the machine or applying an OS firewall; environment flags alone cannot guarantee that every dependency is network-incapable.

## Required behavior

When the user asks to sing, generate actual singing audio using SoulX-Singer. Do not substitute spoken TTS, song analysis or a text description. Never claim a song is generated until a valid local audio file exists.

## Integrated engine

SoulX-Singer is the default local engine. The installer fetches its official source and MeanFlow checkpoint into a local cache. No paid inference API, API key or platform subscription is required.

## Setup

1. Use Python 3.10 or 3.11 in a dedicated environment.
2. Run `python scripts/install_soulx.py`.
3. Ensure upstream dependencies install successfully.
4. Verify cached assets with `python scripts/install_soulx.py --offline`.
5. On Windows, if the research stack fails to install, the official Loxi Singer Studio desktop release is a separate local alternative; do not claim it is integrated into this Skill without testing.

## Singing workflow

Use `scripts/sing_midi.py`:
- Input: MIDI with lyric events, a reference singing WAV, and metadata produced by upstream preprocessing for that exact WAV.
- The script converts the lyric MIDI to SoulX-Singer metadata using the official upstream MIDI parser.
- It invokes the local singing model in private/offline mode by default.
- Output: `generated.wav` in the selected output directory.

If the user supplies only lyrics, explain that a melody/score is also needed. If the user supplies a recording as a melody reference, use a suitable local transcription workflow to extract and review lyrics/notes, then create/correct a MIDI score. Never fabricate a completed audio file.

## Quality, privacy and rights

- Prefer the MeanFlow checkpoint; use CUDA when available. CPU inference may be slow.
- Use a reference voice only with consent.
- Private, non-public use differs from public distribution, but is not a universal copyright exemption. Explain practical distinctions without treating a paid membership as a technical prerequisite.
- No automatic upload or publishing function is implemented.
- A workflow is not fully validated until a real WAV is generated and played on the target machine.
