---
name: Personal-Music-Score-Creator
description: Create local singing audio and scores from user-provided song materials, with private offline inference by default.
---

# Personal Music Score Creator

## Default operating mode: Private Studio

Keep song materials, lyrics, scores, reference recordings, metadata and generated audio local. Do not upload, publish, or call cloud inference by default. First-time setup requires internet to download the local model and dependencies; subsequent inference uses offline model-loading flags.

## Natural-language request handling

When the user says something like "Make [song title] in a [broad style] and save it for my private listening":
1. Identify whether the user wants a cover or a new original song.
2. For a cover, preserve the supplied score's melody, rhythm and lyric alignment. Ask for or locate permitted source materials; a title alone is insufficient to reconstruct exact lyrics and melody.
3. For an original, create a new composition brief from broad musical traits. A style preset such as `genshin-anime` means bright fantasy-adventure anime atmosphere, cinematic strings/woodwinds, folk-inspired colors and sparkling piano; do not copy a particular soundtrack, recording or protected arrangement.
4. Create a local project manifest with `scripts/create_song_request.py`.
5. Do not claim audio exists until the local singing engine has created a valid playable WAV.

## Cover inputs

The current SoulX-Singer pipeline requires:
- UTF-8 lyrics file
- lyric-annotated MIDI
- reference singing WAV
- matching prompt metadata JSON from upstream preprocessing

The current integration does not yet automatically discover a song, extract a complete score from a recording, recreate an original instrumental master, or produce accompaniment/MP3. Explain missing steps honestly.

## Singing engine

Use SoulX-Singer locally. Run `scripts/install_soulx.py` for first-time setup and `scripts/install_soulx.py --offline` to verify cached resources. Run `scripts/sing_midi.py` with the required inputs to generate a vocal WAV.

## Rights and quality

Process user-provided or appropriately sourced materials. Do not fabricate missing lyrics, notes, metadata or output files. Private listening and public distribution differ, but private use is not a universal copyright exemption. Use voice references with consent.
