#!/usr/bin/env python3
"""Set up the project's data/ folder.

    python3 scripts/get_data.py           get whatever is missing
    python3 scripts/get_data.py --check   only verify what is there
    python3 scripts/get_data.py --force   also replace files that differ

Aqueduct and USGS are downloaded from their publishers. The two IM3 files are
unpacked from data_bundled/, because MSD-LIVE requires a login to download them.
Every file is verified against scripts/data.sha256.

Needs Python 3.8+ and no other packages.
"""

import argparse
import gzip
import hashlib
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.request
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
BUNDLED = ROOT / "data_bundled"
MANIFEST = Path(__file__).resolve().with_name("data.sha256")

AQUEDUCT_URL = "https://files.wri.org/aqueduct/aqueduct-4-0-water-risk-data.zip"
AQUEDUCT_CSV = "Aqueduct40_baseline_annual_y2023m07d05.csv"
AQUEDUCT_GDB = "Aq40_Y2023D07M05.gdb/"
AQUEDUCT_ROOT = "Aqueduct40_waterrisk_download_Y2023M07D05/"

USGS_FILE = "usco2015v2.0.csv"
USGS_URL = (
    "https://www.sciencebase.gov/catalog/file/get/5af3311be4b0da30c1b245d8"
    "?f=__disk__eb%2F74%2Feb%2Feb74ebb41169c76aaf374990bd5a71cac82604c1"
)

CHUNK = 1024 * 1024


def read_manifest():
    """Return {path relative to data/: expected SHA-256}."""
    lines = MANIFEST.read_text(encoding="utf-8").splitlines()
    return {name: digest for digest, name in (line.split("  ", 1) for line in lines)}


def sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(CHUNK), b""):
            digest.update(chunk)
    return digest.hexdigest()


def find_problems(expected):
    """Return the files that are missing and the files that differ."""
    missing, changed = [], []
    for name, digest in expected.items():
        path = DATA / name
        if not path.is_file():
            missing.append(name)
        elif sha256(path) != digest:
            changed.append(name)
    return missing, changed


def install(stream, name, digest):
    """Write to a .part file and move it into place only if the checksum matches."""
    target = DATA / name
    target.parent.mkdir(parents=True, exist_ok=True)
    part = target.with_name(target.name + ".part")
    try:
        with open(part, "wb") as out:
            shutil.copyfileobj(stream, out, CHUNK)
        if sha256(part) != digest:
            raise RuntimeError(f"{name} does not match the team's copy (the source may have changed)")
        part.replace(target)
    finally:
        if part.exists():
            part.unlink()


def fetch(url, destination):
    with urllib.request.urlopen(url, timeout=60) as response, open(destination, "wb") as out:
        total, done = int(response.headers.get("Content-Length") or 0), 0
        shown = -10
        for chunk in iter(lambda: response.read(CHUNK), b""):
            out.write(chunk)
            done += len(chunk)
            percent = done * 100 // total if total else 0
            if percent >= shown + 10:
                shown = percent
                print(f"  {percent}%", flush=True)
    if total and done != total:
        raise OSError(f"connection closed after {done} of {total} bytes")


def download(url, destination, attempts=3):
    for attempt in range(1, attempts + 1):
        try:
            fetch(url, destination)
            return
        except Exception as error:
            print(f"  attempt {attempt} of {attempts} failed: {error}", flush=True)
            if attempt < attempts:
                time.sleep(2 * attempt)

    # python.org installs on macOS often lack CA certificates. The system curl has them.
    curl = shutil.which("curl")
    if curl:
        print("  trying curl instead", flush=True)
        command = [curl, "-fL", "--connect-timeout", "30", "--retry", "3", "-o", str(destination), url]
        if subprocess.run(command).returncode == 0:
            return
    raise RuntimeError(f"could not download {url}")


def get_bundled(names, expected, tmp):
    for name in names:
        print(f"Unpacking {name}", flush=True)
        with gzip.open(BUNDLED / f"{name}.gz", "rb") as stream:
            install(stream, name, expected[name])


def get_usgs(names, expected, tmp):
    print("Downloading USGS county water use (2 MB)", flush=True)
    downloaded = tmp / "usgs.csv"
    download(USGS_URL, downloaded)
    with open(downloaded, "rb") as stream:
        install(stream, USGS_FILE, expected[USGS_FILE])


def get_aqueduct(names, expected, tmp):
    print("Downloading WRI Aqueduct 4.0 (262 MB)", flush=True)
    downloaded = tmp / "aqueduct.zip"
    download(AQUEDUCT_URL, downloaded)
    print("Extracting Aqueduct", flush=True)
    with zipfile.ZipFile(downloaded) as archive:
        for name in names:
            folder = "CVS/" if name == AQUEDUCT_CSV else "GDB/"  # "CVS" is WRI's spelling
            with archive.open(AQUEDUCT_ROOT + folder + name) as stream:
                install(stream, name, expected[name])


def source_for(name):
    if name == AQUEDUCT_CSV or name.startswith(AQUEDUCT_GDB):
        return get_aqueduct
    if name == USGS_FILE:
        return get_usgs
    return get_bundled


def main():
    parser = argparse.ArgumentParser(description="Set up the project's data/ folder.")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="only verify, change nothing")
    mode.add_argument("--force", action="store_true", help="replace files that differ")
    args = parser.parse_args()

    expected = read_manifest()
    missing, changed = find_problems(expected)

    if args.check:
        for name in missing:
            print(f"missing: {name}")
        for name in changed:
            print(f"differs: {name}")
        print(f"{len(expected) - len(missing) - len(changed)} of {len(expected)} files OK")
        return 1 if missing or changed else 0

    wanted = {}
    for name in missing + (changed if args.force else []):
        wanted.setdefault(source_for(name), []).append(name)

    failures = []
    for get in (get_bundled, get_usgs, get_aqueduct):
        if get not in wanted:
            continue
        try:
            with tempfile.TemporaryDirectory() as tmp:
                get(wanted[get], expected, Path(tmp))
        except Exception as error:  # one failed source should not block the others
            print(f"  FAILED: {error}", flush=True)
            failures.append(error)

    if changed and not args.force:
        print("These files differ from the team's copy and were left untouched:")
        for name in changed:
            print(f"  {name}")
        print("Rerun with --force to replace them.")
        return 1
    if failures:
        print("Setup is incomplete. Rerun the script to get only what is still missing.")
        return 1

    print(f"All {len(expected)} files are in {DATA} and verified.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
