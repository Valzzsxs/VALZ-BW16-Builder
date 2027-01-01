"""Compile independent Arduino sketches for the Ai-Thinker BW16 on Linux."""
import argparse
import hashlib
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
FQBN = "realtek:AmebaD:Ai-Thinker_BW16"
IMAGE = "km0_km4_image2.bin"
COMPANION_SUFFIXES = {".h", ".hpp", ".hh", ".c", ".cpp", ".S"}


def sketches():
    # A loose .ino is an independent sketch. A directory may contain extra tabs.
    base = ROOT / "ino"
    entries = []
    for item in sorted(base.iterdir()):
        if item.is_file() and item.suffix == ".ino":
            entries.append((item.stem, item))
        elif item.is_dir() and any(item.rglob("*.ino")):
            main = item / f"{item.name}.ino"
            if not main.is_file():
                raise ValueError(f"File utama harus ada di {main.relative_to(ROOT)}")
            entries.append((item.name, item))
    if not entries:
        return [("HelloBW16", ROOT / "examples" / "HelloBW16")]

    seen = set()
    for name, _ in entries:
        if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,62}", name) or name.endswith("."):
            raise ValueError(f"Nama sketch tidak valid: {name!r}. Contoh: JamDigital.ino")
        if name.casefold() in seen:
            raise ValueError(f"Nama sketch ganda: {name}. Ubah salah satu nama.")
        seen.add(name.casefold())
    return entries


def compile_one(name, source, output):
    with TemporaryDirectory(prefix="bw16-") as tmp:
        work = Path(tmp)
        sketch = source
        if source.is_file():
            sketch = work / "sketches" / name
            sketch.mkdir(parents=True)
            shutil.copyfile(source, sketch / source.name)
            # Share sibling source files, but keep each loose .ino independent.
            for companion in source.parent.iterdir():
                if companion.suffix in COMPANION_SUFFIXES and companion.is_file():
                    shutil.copyfile(companion, sketch / companion.name)
        build = work / "build"
        command = ["arduino-cli", "compile", "--fqbn", FQBN, "--jobs", "2",
                   "--build-path", str(build), "--libraries", str(ROOT / "libraries"), str(sketch)]
        print(f"\nKompilasi {name} untuk {FQBN}", flush=True)
        subprocess.run(command, check=True, cwd=ROOT)
        # AmebaD also writes intermediate and boot images. Only export the combined Image2.
        image = build / IMAGE
        if not image.is_file() or image.stat().st_size == 0:
            raise RuntimeError(f"{name}: core Realtek tidak menghasilkan {IMAGE}")
        dest = output / f"{name}.bin"
        shutil.copyfile(image, dest)
        print(f"{dest.name} ({dest.stat().st_size:,} byte)", flush=True)
        return dest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sketch", nargs="?", default="", help="Nama sketch, kosong untuk semua")
    parser.add_argument("--output", type=Path, default=ROOT / "dist")
    args = parser.parse_args()
    name = args.sketch.strip().removesuffix(".ino")
    selected = [(n, p) for n, p in sketches() if not name or n == name]
    if not selected:
        raise ValueError(f"Sketch {name!r} tidak ditemukan di ino/")
    if args.output.exists() and any(args.output.iterdir()):
        raise ValueError(f"{args.output} sudah berisi file. Pilih folder kosong dengan --output.")
    args.output.mkdir(exist_ok=True, parents=True)
    # The Realtek post-build tool shares a work directory, so run sequentially.
    results = [compile_one(n, src, args.output) for n, src in selected]
    with (args.output / "SHA256SUMS.txt").open("w", encoding="utf-8") as sums:
        for result in results:
            print(hashlib.sha256(result.read_bytes()).hexdigest(), " " + result.name, file=sums)
    if os.getenv("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as report:
            print("### Firmware BW16 (RTL8720DN)\n\n| File | Byte |\n|---|---:|", file=report)
            for result in results:
                print(f"| `{result.name}` | {result.stat().st_size:,} |", file=report)


if __name__ == "__main__":
    try:
        main()
    except subprocess.CalledProcessError as error:
        sys.exit(error.returncode)
    except (OSError, RuntimeError, ValueError) as error:
        sys.exit(f"Build gagal: {error}")
