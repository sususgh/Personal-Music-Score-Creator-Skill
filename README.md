# Personal Music Score Creator Skill

An independent, local-first music score and singing-creation Skill. The default singing backend is **SoulX-Singer** (Apache-2.0). Local inference does not require a paid API key or recurring AI subscription.

## What is integrated

- SoulX-Singer MeanFlow singing checkpoint, fetched and cached automatically during setup (about 2.8 GB).
- Official upstream inference code and configuration.
- A one-command MIDI-with-lyrics to singing-WAV pipeline.
- Mandarin, English and Cantonese support inherited from the upstream model.
- Local WAV output. MP3 export can be added with a local encoder.

## Install

Use a dedicated Python 3.10 environment and install Git first. For Windows, Miniconda is recommended because the upstream stack contains platform-sensitive audio/GPU dependencies.

```powershell
conda create -n personal-singer python=3.10 -y
conda activate personal-singer
python -m pip install -U pip huggingface_hub
python scripts/install_soulx.py
```

The installer clones the official inference source and downloads the default `model-mf.pt` checkpoint (~2.8 GB). The original checkpoint can be selected with `--checkpoint model.pt`. The optional transcription/separation model pack is several GB and can be added with `--with-preprocess`.

If the dependency install fails on Windows, use the official [Loxi Singer Studio desktop release](https://github.com/Soul-AILab/SoulX-Singer/releases/latest), which runs locally on Windows/macOS/Linux. No paid inference API is involved.

## Make it sing

Prepare:
1. A MIDI file containing lyric events (one lyric syllable/token per note).
2. A reference singing WAV you have permission to use.
3. Prompt metadata generated for that exact WAV by the upstream preprocessing pipeline.

Then run:

```powershell
python scripts/sing_midi.py `
  --midi .\\song_with_lyrics.mid `
  --prompt-wav .\\voice_reference.wav `
  --prompt-metadata .\\voice_reference.json `
  --language Mandarin `
  --output-dir .\\outputs
```

The script uses the official upstream MIDI parser to convert lyric events, pitches and note timing into the metadata format required by SoulX-Singer, then invokes the model. Output: `outputs/generated.wav` (24 kHz).

To prepare prompt metadata, install the optional preprocessing dependencies/models and run the upstream preprocessing pipeline on the reference WAV with vocal separation disabled. The resulting metadata must correspond to the same reference audio. Never pair metadata from a different recording.

## Important input limitation

SoulX-Singer is a singing synthesis model, not a text-to-song composer. Lyrics alone do not define a melody. To sing a song accurately, provide a lyric-annotated MIDI/MusicXML-derived score or a melody/score that can be converted into MIDI. The skill must not claim to have generated audio until the local inference process has created a valid WAV.

## Cost, privacy and rights

- No paid API key or per-song cloud inference charge.
- Model weights are downloaded once and reused locally.
- Disk space, electricity and local hardware are still required. CUDA GPU is recommended; CPU generation can be very slow.
- Audio is generated locally by the model.
- Use only voice references with consent and respect rights in lyrics, compositions, arrangements and recordings.

## Upstream

- Code and desktop app: https://github.com/Soul-AILab/SoulX-Singer
- Model weights: https://huggingface.co/Soul-AILab/SoulX-Singer
- Preprocessing models: https://huggingface.co/Soul-AILab/SoulX-Singer-Preprocess
