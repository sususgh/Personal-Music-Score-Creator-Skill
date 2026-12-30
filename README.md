# Personal Music Score Creator Skill

An independent, local-first music score and singing-creation Skill. The default singing backend is **SoulX-Singer**. Local inference does not require a paid API key, music-platform membership, or recurring AI subscription.

## Private Studio Mode

Private Studio is the default workflow:
- After setup, singing inference uses locally cached code, model weights, MIDI, reference audio and metadata.
- The singing scripts set common Hugging Face/Transformers offline flags and disable common model telemetry.
- Generated WAV files and intermediate score metadata are written to the selected local output folder.
- This repository implements no automatic song upload, public posting, cloud inference, or account sign-in.
- Use `--allow-network` only if you intentionally need network access during inference.

First-time setup needs internet access to obtain the model and upstream source. Once those assets and Python dependencies are installed, verify the cache and run inference offline.

## Natural-language song requests

The planned user experience is: name a song, choose a broad style atmosphere, and request a private local result. The workflow distinguishes:
- **Cover:** preserve a supplied melody/score and lyric alignment. It needs a lyric file, lyric-annotated MIDI, reference singing WAV and matching prompt metadata.
- **Original:** create a new composition brief using a broad atmosphere such as bright fantasy-adventure anime, orchestral folk, or piano ballad. It must not be presented as the named song's original melody.

Create and validate a local project manifest:

```powershell
python scripts/create_song_request.py --title "让风告诉你" --mode cover --style genshin-anime --lyrics-file .\\lyrics.txt --midi .\\song.mid --prompt-wav .\\reference.wav --prompt-metadata .\\reference.json --output-dir .\\private-song-project
```

This helper validates files and writes `song_request.json`; it does not pretend to generate audio. The current singer still requires lyric-annotated MIDI and matching reference metadata. See [the song request workflow](docs/SONG_REQUEST_WORKFLOW.md).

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

If dependency installation fails on Windows, try the official [Loxi Singer Studio desktop release](https://github.com/Soul-AILab/SoulX-Singer/releases/latest), a separate local desktop alternative.

## Make it sing locally

Prepare a lyric-annotated MIDI file, a reference singing WAV you are authorized to use, and metadata produced for that exact WAV by upstream preprocessing. Then:

```powershell
python scripts/sing_midi.py --midi .\\song_with_lyrics.mid --prompt-wav .\\voice_reference.wav --prompt-metadata .\\voice_reference.json --language Mandarin --output-dir .\\outputs
```

Private/offline mode is enabled by default. Output target: `outputs/generated.wav` (expected 24 kHz).

## Current limitations and roadmap

SoulX-Singer is a singing synthesis model, not a complete text-to-song composer. A song title or lyrics alone do not define its exact melody. Automatic song discovery, audio-to-MIDI transcription, lyric alignment, MusicXML/PDF score export, accompaniment generation and MP3 export remain to be implemented and validated. No claim of successful singing is valid until a real WAV is generated and played on the target machine.

## Cost, privacy and rights

- No paid API key, per-song cloud inference charge, or platform membership is required by this Skill.
- Model weights are downloaded once and reused locally; disk space, electricity and local hardware are still required.
- Offline flags reduce accidental network access but cannot prove every dependency is incapable of networking. For strict isolation, disconnect the computer or use an OS firewall after setup.
- Use voice references with consent. Private listening and public distribution are different legal situations, but private use is not a blanket exemption from every copyright rule.
- The tool does not automatically publish or upload generated songs.

## Upstream

- Code and desktop app: https://github.com/Soul-AILab/SoulX-Singer
- Model weights: https://huggingface.co/Soul-AILab/SoulX-Singer
- Preprocessing models: https://huggingface.co/Soul-AILab/SoulX-Singer-Preprocess
