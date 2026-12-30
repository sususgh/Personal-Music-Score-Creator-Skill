#!/usr/bin/env python3
"""Convert a MIDI score into editable MusicXML and optionally printable PDF."""
from __future__ import annotations

import argparse
import shutil
import subprocess
from pathlib import Path


def find_musescore(explicit: str | None) -> str | None:
    if explicit:
        return explicit
    for name in ("mscore", "musescore", "MuseScore4", "MuseScore3"):
        found = shutil.which(name)
        if found:
            return found
    candidates = [
        Path("C:/Program Files/MuseScore 4/bin/MuseScore4.exe"),
        Path("C:/Program Files/MuseScore 4/bin/mscore.exe"),
        Path("/Applications/MuseScore 4.app/Contents/MacOS/mscore"),
        Path("/usr/bin/musescore"),
        Path("/usr/bin/mscore"),
    ]
    return next((str(p) for p in candidates if p.is_file()), None)


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--midi", required=True, help="Input MIDI file")
    p.add_argument("--output-dir", default="./score-output")
    p.add_argument("--basename", default="arrangement")
    p.add_argument("--pdf", action="store_true", help="Also render PDF with installed MuseScore")
    p.add_argument("--musescore", help="Path to MuseScore executable")
    args = p.parse_args()

    try:
        from music21 import converter, metadata
    except ImportError as exc:
        raise SystemExit("Install score dependencies first: pip install -e '.[score]'") from exc

    source = Path(args.midi).expanduser().resolve()
    if not source.is_file():
        raise FileNotFoundError(source)
    out = Path(args.output_dir).expanduser().resolve()
    out.mkdir(parents=True, exist_ok=True)

    score = converter.parse(str(source))
    if not score.parts:
        raise RuntimeError("No instrument parts were found in this MIDI.")
    if score.metadata is None:
        score.metadata = metadata.Metadata()
    score.metadata.title = args.basename

    xml_path = out / f"{args.basename}.musicxml"
    score.write("musicxml", fp=str(xml_path))
    print(f"MusicXML: {xml_path}")
    print(f"Parts detected: {len(score.parts)}")
    for index, part in enumerate(score.parts, start=1):
        name = part.partName or f"Part {index}"
        print(f"  {index}. {name}")

    if args.pdf:
        executable = find_musescore(args.musescore)
        if not executable:
            raise SystemExit("MusicXML was created, but MuseScore was not found. Install MuseScore 4 or pass --musescore.")
        pdf_path = out / f"{args.basename}.pdf"
        subprocess.run([executable, str(xml_path), "-o", str(pdf_path)], check=True)
        if not pdf_path.is_file() or pdf_path.stat().st_size == 0:
            raise RuntimeError("MuseScore did not create a non-empty PDF.")
        print(f"PDF: {pdf_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
