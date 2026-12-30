#!/usr/bin/env python3
"""Create a private local song-production job manifest.

This helper prepares and validates inputs. It does not scrape copyrighted lyrics,
download commercial recordings, or claim to render audio by itself.
"""
from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path


STYLE_PRESETS = {
    "genshin-anime": {
        "description": "Bright fantasy-adventure anime soundtrack atmosphere",
        "traits": [
            "uplifting and whimsical fantasy-adventure mood",
            "cinematic orchestral strings and woodwinds",
            "light folk-inspired acoustic colors",
            "sparkling piano and delicate percussion",
            "clear melodic hooks and warm, expressive vocals",
        ],
        "restriction": "Create an original arrangement; do not copy official game recordings or claim affiliation.",
    },
    "anime-opening": {
        "description": "Energetic anime opening atmosphere",
        "traits": ["driving rhythm", "memorable chorus", "cinematic band and orchestral layers", "expressive lead vocal"],
        "restriction": "Use an original arrangement and melody unless the user supplies an authorized score for a cover.",
    },
    "piano-ballad": {
        "description": "Intimate piano-led ballad",
        "traits": ["expressive piano", "gentle strings", "intimate vocal", "gradual emotional build"],
        "restriction": "Use an original arrangement and melody unless the user supplies an authorized score for a cover.",
    },
}


def existing_file(value: str | None, label: str, required: bool, errors: list[str]) -> str | None:
    if not value:
        if required:
            errors.append(f"Missing {label}.")
        return None
    path = Path(value).expanduser().resolve()
    if not path.is_file():
        errors.append(f"{label} does not exist: {path}")
        return str(path)
    return str(path)


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--title", required=True, help="Song title, e.g. 让风告诉你")
    p.add_argument("--mode", choices=("cover", "original"), default="cover",
                   help="cover preserves a supplied score; original creates a new song brief")
    p.add_argument("--style", choices=tuple(STYLE_PRESETS), default="genshin-anime")
    p.add_argument("--lyrics-file", help="Local UTF-8 lyrics file supplied by the user")
    p.add_argument("--midi", help="Lyric-annotated MIDI score")
    p.add_argument("--prompt-wav", help="Local reference singing WAV")
    p.add_argument("--prompt-metadata", help="SoulX-Singer metadata for that exact WAV")
    p.add_argument("--output-dir", default="./private-song-project")
    args = p.parse_args()

    errors: list[str] = []
    lyrics = existing_file(args.lyrics_file, "lyrics file", True, errors)
    midi = existing_file(args.midi, "lyric-annotated MIDI", True, errors)
    prompt_wav = existing_file(args.prompt_wav, "reference singing WAV", True, errors)
    prompt_meta = existing_file(args.prompt_metadata, "matching prompt metadata JSON", True, errors)

    out = Path(args.output_dir).expanduser().resolve()
    out.mkdir(parents=True, exist_ok=True)
    preset = STYLE_PRESETS[args.style]
    manifest = {
        "title": args.title,
        "mode": args.mode,
        "style_preset": args.style,
        "style_brief": preset,
        "privacy": {
            "private_local_project": True,
            "automatic_upload": False,
            "cloud_inference": False,
        },
        "inputs": {
            "lyrics_file": lyrics,
            "lyric_annotated_midi": midi,
            "reference_vocal_wav": prompt_wav,
            "reference_metadata": prompt_meta,
        },
        "created_at": datetime.now(timezone.utc).isoformat(),
        "status": "ready_for_local_singing" if not errors else "needs_inputs",
        "missing_or_invalid": errors,
        "next_step": (
            "Run scripts/sing_midi.py with the validated local inputs after confirming the SoulX-Singer model is installed."
            if not errors else
            "Add the missing local files, then rerun this command. No audio has been generated yet."
        ),
    }
    manifest_path = out / "song_request.json"
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Project manifest: {manifest_path}")
    print(f"Status: {manifest['status']}")
    for error in errors:
        print(f"- {error}")
    print(manifest["next_step"])
    return 0 if not errors else 2


if __name__ == "__main__":
    raise SystemExit(main())
