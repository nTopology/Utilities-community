"""Check the downloaded 787-9 package. Only --build needs nTop Automate."""

import argparse
import csv
import gzip
import hashlib
import json
import subprocess
import tempfile
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def read(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


def check(condition, label):
    if not condition:
        raise SystemExit(f"Check failed for {label}")


def verify_files():
    models = read("model-index.json")["notebooks"]
    paths = {row["path"] for row in models}
    check(len(models) == len(paths) == 37, "model count")
    for row in models:
        path = ROOT / row["path"]
        check(path.is_file(), path)
        with path.open("rb") as stream:
            digest = hashlib.sha256()
            for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                digest.update(chunk)
        check(digest.hexdigest() == row["sha256"], path)

    exterior = read("exterior-groups.json")
    names = [part for group in exterior for part in group["parts"]]
    check(len(names) == len(set(names)) == 267, "exterior membership")
    with gzip.open(ROOT / "parts.csv.gz", "rt", encoding="utf-8") as stream:
        parts = {int(row["part"]): row["system"] for row in csv.DictReader(stream)}
    expected = {row["title"]: row["items"] for row in models if "items" in row}
    check(len(parts) == 92298 and len(expected) == 23, "system inventory")
    check(Counter(parts.values()) == expected, "per-system totals")
    with gzip.open(ROOT / "routes.csv.gz", "rt", encoding="utf-8") as stream:
        routes = [int(row["part"]) for row in csv.DictReader(stream)]
    check(len(routes) == len(set(routes)) == 19700, "route count")
    check(set(routes) <= parts.keys(), "route membership")
    print("Verified 37 notebooks, 267 exterior meshes, 92,298 items and 19,700 routes.")
    return sorted(paths)


def build_all(paths):
    cases = [
        ("787-9-aircraft.ntop", "deployed"),
        ("airframe-structure.ntop", "separated"),
        ("systems/electric-brakes.ntop", "brake-section"),
    ]
    with tempfile.TemporaryDirectory() as work:
        for path, variant in [(p, None) for p in paths] + cases:
            args = ["ntopcl", "-v", "2"]
            if variant:
                args.extend(["-j", str(ROOT / "examples" / (variant + ".json"))])
            print("Building", path, variant or "default", flush=True)
            result = subprocess.run(
                args + [str(ROOT / path)], cwd=work,
                stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                text=True, errors="replace", timeout=600,
            )
            log = result.stdout
            if result.returncode or "[E]" in log or "successfully built" not in log:
                raise SystemExit(log or f"Build failed for {path}")
            for line in log.splitlines():
                if "[W]" in line:
                    print(line)
    print("All 40 runs completed.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", action="store_true", help="Run each case with ntopcl")
    options = parser.parse_args()
    files = verify_files()
    if options.build:
        build_all(files)
