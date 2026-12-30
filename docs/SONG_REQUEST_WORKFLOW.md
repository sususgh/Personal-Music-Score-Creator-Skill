# Song request workflow: title + style + private listening

The intended interaction is natural language, for example:

> Make a private cover project for “让风告诉你”, keeping the supplied song melody and lyrics, with a bright fantasy-adventure anime soundtrack atmosphere. Save the result locally; do not publish it.

## Two distinct production modes

### Cover mode
A cover aims to preserve the song's melody, rhythm and lyric alignment. It requires local source materials that the user is entitled to use:
- UTF-8 lyrics text
- lyric-annotated MIDI (or a score that can be converted to MIDI)
- a reference singing WAV
- prompt metadata created for that exact WAV

The current SoulX-Singer integration synthesizes vocals from score/lyrics and a reference voice. It does not independently retrieve a commercial song, extract its complete score, recreate the original instrumental master, or guarantee an exact match to the original recording.

### Original-song mode
The user may request a new song with a broad mood/style brief such as bright fantasy adventure, anime opening/ending, orchestral folk colors, sparkling piano, woodwinds and expressive vocals. This is a new composition, not the named song's original melody or lyrics.

## Style preset

`genshin-anime` is a broad descriptive preset for a bright, whimsical fantasy-adventure game/anime atmosphere. It does not copy official game recordings, a particular composer's exact arrangement, or proprietary assets.

## Prepare a local job

```powershell
python scripts/create_song_request.py --title "让风告诉你" --mode cover --style genshin-anime --lyrics-file .\\lyrics.txt --midi .\\song.mid --prompt-wav .\\reference.wav --prompt-metadata .\\reference.json --output-dir .\\private-song-project
```

This creates `song_request.json` and validates the required local inputs. It does not generate audio by itself. If any input is missing, it reports what is needed instead of inventing lyrics, notes or a completed song.

After the model and inputs are ready, run `scripts/sing_midi.py` to synthesize the vocal WAV locally.

## Lyrics and source materials

The Skill can process lyrics and scores supplied by the user or obtained from sources whose terms permit the intended use. It should not fabricate missing lyrics or scrape/reproduce complete protected lyrics from an unauthorized source. A title alone does not contain enough information to reconstruct a song's exact melody and lyrics.

## Private output

Keep project files and generated audio in the selected local folder. Do not upload or publish them automatically. Private use is not a universal exemption from local copyright rules; the user remains responsible for complying with applicable law.
