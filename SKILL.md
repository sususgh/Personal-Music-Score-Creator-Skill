---
name: Personal-Music-Score-Creator
description: Create music scores and generate real singing audio with a locally installed open-source singing model, without paid inference APIs.
---

# Personal Music Score Creator

## Required behavior
When the user asks to sing, generate actual singing audio using SoulX-Singer. Do not substitute spoken TTS, song analysis or a text description.

## Integrated engine
SoulX-Singer is the default local engine. The installer fetches its official source and MeanFlow checkpoint into a local cache. No paid inference API or API key is used.

## Setup
1. Use Python 3.10 in a dedicated environment.
2. Run `python scripts/install_soulx.py`.
3. Ensure upstream dependencies install successfully. On Windows, if the research stack fails to install, use the official Loxi Singer Studio desktop release linked in README; it also runs locally.
4. The optional preprocessing pack is several GB and is installed only when needed.

## Singing workflow
The easiest supported command path is `scripts/sing_midi.py`:
- Input: MIDI with lyric events, a reference singing WAV, and metadata produced by upstream preprocessing for that exact WAV.
- The script converts the lyric MIDI to SoulX-Singer metadata using the official upstream MIDI parser.
- It invokes the local singing model and verifies the generated WAV.
- Output: `generated.wav` in the selected output directory.

If the user supplies only lyrics, explain that a melody/score is also needed. If the user supplies a recording as a melody reference, use the upstream preprocessing toolkit to extract and review lyrics/notes, then create/correct a MIDI score. Never fabricate a completed audio file.

## Quality and rights
- Prefer the MeanFlow checkpoint for faster inference.
- Use CUDA when available; CPU can be very slow.
- Use a reference voice only with consent.
- Respect copyright in lyrics, compositions and recordings.
- A workflow is not considered fully validated until a real WAV is generated and played on the target machine.
