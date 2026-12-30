# Private Studio: privacy and offline operation

## Data flow

The supported singing pipeline reads these files from the local machine:
- lyric-annotated MIDI
- reference singing WAV
- prompt metadata JSON for that exact WAV
- locally cached SoulX-Singer source and model checkpoint

It writes target metadata and the generated WAV to the local output directory. The repository does not implement a song-upload, social-posting, cloud-inference or account-login step.

## First-time setup versus everyday use

First-time setup needs network access to clone the upstream source, download model weights and install dependencies. Once installed, verify the cache:

```powershell
python scripts/install_soulx.py --offline
```

The singing scripts enable offline model-loading flags by default. For stronger isolation, disconnect the machine from the network or use an OS firewall after setup. Environment variables cannot guarantee that arbitrary third-party code never attempts network access.

## Run

```powershell
python scripts/sing_midi.py --midi .\\song.mid --prompt-wav .\\reference.wav --prompt-metadata .\\reference.json --output-dir .\\outputs
```

The expected result is `outputs/generated.wav`. Check that the file exists and plays before treating the task as complete.

## Important boundaries

- No paid API or platform membership is required by the local pipeline.
- Use a voice reference with consent.
- Personal/private use and public distribution are different legal situations. Private use is not a blanket exemption from copyright law; users should follow the rules where they live.
- This workflow currently requires lyric-annotated MIDI and matching prompt metadata. Automatic song discovery, audio-to-score transcription, accompaniment and printable score export remain roadmap work.
