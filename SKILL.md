---
name: Personal-Music-Score-Creator
description: Universal local-first music understanding, score conversion and AI singing workflow for many songs, instruments and notation formats.
---

# Personal Music Score Creator

## Mission

Support a broad range of songs and notation workflows: pop, anime/game music, classical, folk, rock, film scores and user compositions. Do not claim perfect recognition of every recording. Use confidence scores and a correction step for uncertain transcription.

## Input types

- MIDI and karaoke MIDI
- MusicXML/MXL
- Audio recordings (WAV/FLAC/MP3) through optional transcription/separation models
- Score images/PDF through future OMR integration
- User-provided lyrics and song titles as metadata/source-discovery requests

A title or lyric text alone cannot reveal exact melody, rhythm, harmony or full score. For protected lyrics and scores, use user-provided materials or sources whose terms permit the intended use; do not fabricate missing content.

## Score workflow

1. Ingest and validate source files.
2. Prefer MIDI/MusicXML when available.
3. For audio, separate sources where appropriate, transcribe notes and rhythm, and mark uncertain passages for user review.
4. Align supplied lyrics to note events; do not guess syllable-to-note timing.
5. Normalize to an editable score representation.
6. Export MusicXML and MIDI; render printable PDF using MuseScore.
7. Create instrument-specific arrangements only when the notes/ranges/voicing are actually arranged and validated.

## Current score exporter

Install: `python -m pip install -e ".[score]"`

MIDI to MusicXML:
`python scripts/export_score.py --midi song.mid --output-dir score-output`

MIDI to MusicXML and PDF (MuseScore must be installed):
`python scripts/export_score.py --midi song.mid --output-dir score-output --pdf`

This first exporter preserves existing MIDI parts. It does not automatically create a two-hand piano accompaniment, violin arrangement, jianpu or accurate transcription from audio.

## Instrument targets

- Piano grand staff, two-hand arrangement
- Violin and other treble-clef solo parts
- Guitar/bass tablature and chord symbols
- Vocal melody staff with lyrics
- Multi-instrument ensemble score and extracted parts
- Numbered notation (jianpu) as a future module

## Private Studio

Keep source audio, lyrics, scores, metadata and generated output local. Do not upload or publish by default. Initial model/dependency downloads may require internet. After setup, use local models and offline flags. For strict isolation, use OS firewall or disconnect networking.

## Local singing

SoulX-Singer requires lyric-aligned MIDI/score data, a reference singing WAV and matching prompt metadata. Use the existing local adapter. Do not claim a vocal file exists until a valid playable WAV has been generated.

## Accuracy, privacy and rights

Do not invent notes, lyrics, missing measures or instrument arrangements. Report confidence and ask for review when uncertain. Use reference voices with consent. Private listening differs from public distribution, but private use is not a universal copyright exemption.
