# Universal Score Engine Architecture

## Product contract

The Skill is a general-purpose music understanding and score-production workflow, not a single-song converter. It should accept common source types, preserve provenance, expose confidence/uncertainty, and never invent uncertain notes or lyrics.

## Supported input families

| Input | First implementation | Notes |
|---|---|---|
| MIDI / karaoke MIDI | Parse with music21 | Best structured input; lyric events may be embedded |
| MusicXML / MXL | Parse and transform with music21 | Editable notation source |
| Audio (WAV/FLAC/MP3) | Planned transcription front-end | Polyphonic transcription is approximate and needs review |
| Image/PDF score | Planned OMR front-end | Detect notes, staff, clefs, key/time signatures; user correction required |
| Lyrics text | Alignment input | Lyrics alone do not reveal melody or note durations |
| Song title | Source discovery task | Never imply title-only retrieval guarantees an exact score |

## Processing stages

1. **Ingest**: identify file type, validate duration/size, preserve original.
2. **Audio preparation** (optional): decode audio, separate vocal/instrument stems where supported.
3. **Transcription**: estimate melody, rhythm, chords and instrument parts; attach confidence values.
4. **Human correction gate**: low-confidence notes, lyrics and bar boundaries must be reviewed.
5. **Score model**: normalize to MusicXML/Music21 representation with parts, clefs, tempo, key/time signatures and lyrics.
6. **Arrangement**: derive instrument-specific parts only when a valid arrangement/transposition is available; do not simply relabel one part as piano or violin.
7. **Rendering**: MusicXML for editing; MuseScore for PDF; MIDI for playback/editing.
8. **Singing**: send lyric-aligned score and permitted reference vocal to the local SoulX-Singer adapter.
9. **Mix/export**: accompaniment, vocal alignment, mastering and WAV/MP3 export are separate validated stages.

## First implemented slice

`scripts/export_score.py` imports a MIDI file and exports editable MusicXML. Optional PDF rendering uses an installed MuseScore executable. It preserves MIDI parts; it does not invent piano accompaniment, violin orchestration, lyrics or missing notes.

Install:

```powershell
python -m pip install -e ".[score]"
```

Export:

```powershell
python scripts/export_score.py --midi .\\song.mid --output-dir .\\score-output --basename song --pdf
```

If MuseScore is not installed, MusicXML is still generated and can be opened in notation software. Pass `--musescore` to specify a custom executable path.

## Instrument and notation targets

- Keyboard: grand staff (treble + bass), two-hand arrangement.
- Violin and other treble instruments: treble clef with playable range checks.
- Guitar/bass: tablature and chord symbols where source data supports them.
- Vocal lead: melody staff with lyric syllables aligned to note events.
- Ensemble: multi-part score and extracted individual parts.
- Alternate notation: numbered notation (jianpu) is a future renderer, not inferred from arbitrary MIDI without key/scale context.

## Accuracy gates

- Report detected part count, tempo/key/time signature when available.
- Preserve rests, ties, tuplets, accidentals and note durations through round-trip tests.
- Mark uncertain transcription events rather than silently quantizing them.
- Compare rendered notation against source audio or reference score before calling it production-ready.
- A generated PDF must be checked for page overflow, lyric collisions and instrument ranges.

## Privacy and licensing

All intermediate files remain in the local project directory by default. Audio transcription, source discovery and model downloads may require one-time setup/network access; inference should use local models when installed. Private use is not a blanket copyright exception. Respect source terms and voice consent.
