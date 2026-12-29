"""Combine course notes offline or download the optional lecture originals."""

import argparse
import http.client
import json
import stat
import tempfile
import zipfile
from pathlib import Path

from . import fetch
from .evidence import SlideIndex


RELEASE_URL = "https://github.com/Wang-g-d/GpuPT/releases/download/v0.5.1/"
DEFAULT_DIRECTORY = Path("resources/lecture")
KNOWLEDGE = Path("resources/knowledge")
NOTES = ("clean.jsonl", "astra_core.jsonl", "confusions.jsonl", "book.jsonl", "official.jsonl")
SLIDE_COUNT = 1422
ASSETS = {
    "lecture.pdf": (
        "e42d75c8a07518cb2801485024e170b154c8c6d9dff2cae3427479dfadf4ecd8",
        163_632_895,
    ),
    "lecture-slides.zip": (
        "29495dd7a3981cd5b0c773367ab86edf4101b7e0607d128641a27ff322758b55",
        111_765_588,
    ),
}


def _unpack(directory):
    slides = directory / "slides"
    fetch._reject_runtime_link(slides)
    names = [f"slides/slide_{i:04d}.png" for i in range(1, SLIDE_COUNT + 1)]
    with zipfile.ZipFile(directory / "lecture-slides.zip") as archive:
        if sorted(archive.namelist()) != names or any(
            stat.S_ISLNK(info.external_attr >> 16) for info in archive.infolist()
        ):
            raise ValueError("Unexpected entries in lecture-slides.zip")

        # Check every existing image before publishing any new ones. Each
        # image in the pinned archive is smaller than 300 KiB.
        with tempfile.TemporaryDirectory(dir=directory) as tmp:
            pending = []
            for name in names:
                dest = directory / name
                fetch._reject_runtime_link(dest)
                data = archive.read(name)
                if dest.exists():
                    if dest.stat().st_size != len(data) or dest.read_bytes() != data:
                        raise ValueError(f"Conflicting slide {dest}")
                    continue
                staged = Path(tmp) / dest.name
                staged.write_bytes(data)
                pending.append((staged, dest))
            slides.mkdir(exist_ok=True)
            for staged, dest in pending:
                fetch._publish(staged, dest)


def install_lecture(directory=DEFAULT_DIRECTORY):
    directory = Path(directory)
    fetch._reject_runtime_link(directory.parent)
    fetch._reject_runtime_link(directory)
    for name, (digest, size) in ASSETS.items():
        path = directory / name
        fetch._reject_runtime_link(path)
        fetch._download(RELEASE_URL + name, path, digest, size)
    _unpack(directory)


def combine_notes(target, source=KNOWLEDGE):
    """Preserve provenance, excluding duplicate OCR versions and evaluation material."""
    target = Path(target)
    if target.suffix.lower() != ".jsonl":
        raise ValueError("Choose a new .jsonl file for the combined notes")
    if target.exists() or target.is_symlink():
        raise ValueError(f"File already exists: {target}")
    target.parent.mkdir(parents=True, exist_ok=True)
    seen = set()
    with tempfile.TemporaryDirectory(dir=target.parent) as tmp:
        staged = Path(tmp) / "notes.jsonl"
        with staged.open("w", encoding="utf-8", newline="\n") as out:
            for name in NOTES:
                with (source / name).open(encoding="utf-8-sig") as stream:
                    for line in stream:
                        row = json.loads(line)
                        sid = row.get("slide_id")
                        if not sid or sid in seen:
                            raise ValueError(f"Missing or duplicate slide_id in {name}: {sid}")
                        seen.add(sid)
                        out.write(line.rstrip("\r\n") + "\n")
        if len(SlideIndex(staged).docs) != len(seen):
            raise ValueError("Combined notes contain duplicate or ineligible text")
        fetch._publish(staged, target)
    return len(seen)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_mutually_exclusive_group(required=True)
    actions.add_argument("--lecture", action="store_true",
                         help="Fetch the PDF and all slides, retaining the ZIP for offline reuse")
    actions.add_argument("--combine", type=Path, metavar="FILE",
                         help="Combine the bundled notes, cards and textbook excerpts into a new JSONL")
    parser.add_argument("--directory", type=Path,
                        help=f"Destination for --lecture (default: {DEFAULT_DIRECTORY})")
    args = parser.parse_args(argv)
    try:
        if args.combine:
            if args.directory:
                parser.error("--directory is only used with --lecture")
            count = combine_notes(args.combine)
            print(f"Wrote {count} notes to {args.combine}")
            return
        directory = args.directory or DEFAULT_DIRECTORY
        install_lecture(directory)
    except (OSError, ValueError, http.client.HTTPException, zipfile.BadZipFile) as exc:
        parser.error(str(exc))
    print(f"Verified lecture.pdf and {SLIDE_COUNT} slides in {directory}")


if __name__ == "__main__":
    main()
