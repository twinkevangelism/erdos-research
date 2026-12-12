#!/usr/bin/env python3
"""Check ancillary arithmetic and optionally compare the OEIS running minimum."""
import argparse
import csv
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import tempfile
import shutil
import sys
import time

from checker import require
from profile import separate

ROOT = Path(__file__).resolve().parent


def negative():
    with tempfile.TemporaryDirectory() as work:
        folder = Path(work) / "records"
        shutil.copytree(ROOT / "envelope", folder)
        path = folder / "extra.json"
        doc = json.loads(path.read_text())
        record = folder / "M240_N240.json"
        original = record.read_bytes()
        def invalid(label, reason):
            try:
                separate(folder, 256)
            except ValueError as exc:
                require(reason in str(exc), f"unexpected error {exc}")
                print(f"rejected {label}: {exc}")
                return
            raise ValueError(f"accepted malformed {label}")

        path.write_text("{}")
        invalid("absent extra witnesses", "missing lower witness")
        path.write_text(json.dumps({**doc, "256": []}))
        invalid("unfiltered set", "repeated pair sum")
        path.write_text(json.dumps({**doc, "256": [True]}))
        invalid("boolean root", "bad vertex")
        path.write_text(json.dumps(doc))
        record.unlink()
        invalid("missing upper record", "missing lower witness")
        record.write_bytes(original)
        (folder / "M240_N239.json").write_bytes(original)
        invalid("wrong endpoint filename", "unrecognized record")


def oeis(path):
    # Comparison only. No decisions in either verifier consult this file.
    raw = path.read_bytes()
    print(f"b401479.txt sha256={sha256(raw).hexdigest()}")
    vals = [tuple(map(int, line.split())) for line in raw.decode().splitlines()
            if line.strip() and not line.startswith("#")]
    require([n for n, _ in vals] == list(range(1, 301)), "expected 300 ordered terms")
    with (ROOT / "results.csv").open() as f:
        rows = list(csv.DictReader(f))
    require(len(rows) == 245, "expected 245 rows")
    running = Fraction(1)
    for n, k in vals[11:256]:
        row = rows[n - 12]
        running = min(running, Fraction(k, n))
        require(int(row["N"]) == n and Fraction(row["separate_minimum"]) == running,
                f"OEIS running minimum differs at {n}")
    print("All 245 running minima agree with the 300-term b-file restricted to 12..256.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--oeis", type=Path)
    args = parser.parse_args()
    start = time.monotonic()
    print(f"Python {sys.version.split()[0]} optimize={sys.flags.optimize}")
    negative()
    if args.oeis:
        oeis(args.oeis)
    print(f"PASS seconds={time.monotonic() - start:.4f}")


if __name__ == "__main__":
    main()
