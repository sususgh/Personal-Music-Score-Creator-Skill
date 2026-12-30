# Personal Music Score Creator Skill

An independent, local-first music score and singing-creation Skill. The default singing backend is **SoulX-Singer**. Local inference does not require a paid API key, music-platform membership, or recurring AI subscription.

## Private Studio Mode

Private Studio is the default workflow:
- After setup, singing inference uses locally cached code, model weights, MIDI, reference audio and metadata.
- The singing scripts set common Hugging Face/Transformers offline flags and disable common model telemetry.
- Generated WAV files and intermediate score metadata are written to the selected local output folder.
- This repository implements no automatic song upload, public posting, cloud inference, or account sign-in.
- Use `--allow-network` only if you intentionally need network access during inference.

**Important distinction:** the first installation needs an internet connection to obtain the model and upstream source. Once those assets and Python dependencies are installed, verify the cache and run inference offline.

## What is integrated

- SoulX-Singer MeanFlow singing checkpoint, fetched and cached during setup.
- Official upstream inference source and configuration.
- A MIDI-with-lyrics to singing-WAV pipeline.
- Mandarin, English and Cantonese options inherited from the upstream model.
- Local WAV output. MP3 export and automatic accompaniment are planned follow-on modules, not yet validated end-to-end.

## Install

Use a dedicated Python 3.10 environment and install Git first. For Windows, Miniconda is recommended because the upstream stack contains platform-sensitive audio/GPU dependencies.

```powershell
conda create -n personal-singer python=3.10 -y
conda activate personal-singer
python -m pip install -U pip huggingface_hub
python scripts/install_soulx.py
```

The installer clones the official inference source and downloads the default `model-mf.pt` checkpoint. The optional transcription/separation model pack is several GB and can be added with `--with-preprocess`.

After setup, verify offline readiness:

```powershell
python scripts/install_soulx.py --offline
```

If dependency installation fails on Windows, try the official [Loxi Singer Studio desktop release](https://github.com/Soul-AILab/SoulX-Singer/releases/latest), which is a local desktop alternative. Its installation and singing workflow must be validated separately.

## Make it sing locally

Prepare:
1. A MIDI file containing lyric events (one lyric syllable/token per note).
2. A reference singing WAV you are authorized to use.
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

Private/offline mode is enabled by default. To explicitly permit network access during inference, pass `--allow-network`. Output target: `outputs/generated.wav` (expected 24 kHz).

## Current input limitation

SoulX-Singer is a singing synthesis model, not a complete text-to-song composer. Lyrics alone do not define a melody. To sing a song accurately, provide a lyric-annotated MIDI/score or a melody that can be converted into MIDI. Prompt metadata must match the supplied reference WAV. The workflow must not claim success until local inference creates a valid WAV.

## Roadmap

- Automatic song/score source discovery with lawful source selection.
- Audio-to-MIDI / melody transcription and lyric alignment.
- MusicXML and printable five-line staff PDF with lyrics.
- Local accompaniment generation, mixing and MP3 export.
- A guided Windows setup that detects CPU/GPU, disk space and model compatibility.

## Cost, privacy and rights

- No paid API key, per-song cloud inference charge, or platform membership is required by this Skill.
- Model weights are downloaded once and reused locally; disk space, electricity and local hardware are still required.
- Local-only inference is the default. Offline flags reduce accidental network access, but cannot prove that every third-party dependency is incapable of networking. For strict isolation, disconnect the computer from the internet or use an OS firewall after setup.
- Use voice references with consent. Personal/private use and public distribution are legally different, but private use is not a blanket exemption from every copyright rule; follow the law where you live.
- This tool does not automatically publish or upload generated songs.

## Upstream

- Code and desktop app: https://github.com/Soul-AILab/SoulX-Singer
- Model weights: https://huggingface.co/Soul-AILab/SoulX-Singer
- Preprocessing models: https://huggingface.co/Soul-AILab/SoulX-Singer-Preprocess
