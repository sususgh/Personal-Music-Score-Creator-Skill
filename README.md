# Personal Music Score Creator Skill

A universal, local-first music understanding, score conversion and AI singing Skill. It is designed for many songs and genres—not just one title—and supports a growing set of instruments and notation formats.

## Core capabilities

- MIDI / karaoke MIDI to editable MusicXML.
- Optional printable PDF through MuseScore.
- Song request manifests and local SoulX-Singer vocal synthesis.
- Planned: audio-to-score transcription, lyric alignment, score-image recognition, piano/violin arrangement, jianpu, accompaniment and mix/export.

## Quick start: MIDI to printable score

Install score dependencies:

```powershell
python -m pip install -e ".[score]"
```

Export editable MusicXML:

```powershell
python scripts/export_score.py --midi .\\song.mid --output-dir .\\score-output --basename song
```

Also render PDF (requires MuseScore installed):

```powershell
python scripts/export_score.py --midi .\\song.mid --output-dir .\\score-output --basename song --pdf
```

The exporter preserves the parts already present in MIDI. It does not invent lyrics, create missing piano accompaniment, or automatically turn a melody into a playable violin arrangement.

## Input and output roadmap

| Source | Target |
|---|---|
| MIDI / karaoke MIDI | MusicXML, MIDI, PDF |
| MusicXML / MXL | Transpose, extract parts, PDF |
| Audio | Estimated melody/rhythm/chords, then reviewed score |
| Score image / PDF | Recognized notation with manual correction |
| Lyrics | Align to a known melody/score |
| Song title | Discover permitted sources; title alone is not enough to reconstruct exact notes |

Target outputs include vocal lead sheets, piano grand staff, violin parts, guitar tablature, ensemble scores, numbered notation, PDF, MIDI and MusicXML. Each instrument arrangement must be checked for range and playability.

## Private Studio Mode

The default workflow keeps files local. No automatic upload, public posting or cloud inference is implemented. First-time setup requires internet for model and dependency downloads; offline inference is the default once installed. For strict isolation, use an OS firewall or disconnect the machine.

## Singing

The local SoulX-Singer pipeline requires lyric-aligned MIDI, a reference singing WAV and metadata generated for that exact WAV. A real valid WAV must be generated and played before claiming success.

## Accuracy and rights

Polyphonic audio transcription and score-image recognition are not perfect. The workflow must expose uncertainty and request correction rather than silently inventing notes. Use source materials whose terms permit the intended use and voice references with consent. Private listening and public distribution are different legal situations, but private use is not a blanket exemption from copyright law.

See [Universal Score Engine Architecture](docs/UNIVERSAL_SCORE_ENGINE.md) and [Song Request Workflow](docs/SONG_REQUEST_WORKFLOW.md).
