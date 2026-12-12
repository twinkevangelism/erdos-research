"""Rebuild the order-13 SAT instances and independently replay their RUP proofs."""

import argparse
from collections import Counter
from hashlib import sha256
import gzip
import json
from pathlib import Path
from shutil import copyfileobj
import subprocess
from tempfile import TemporaryDirectory

from realize_k4 import ZERO_PROFILE, graph6_edges, reconstruct, write_dimacs


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checker", type=Path, help="path to drat-trim")
    parser.add_argument("--cases", type=Path,
                        default=Path(__file__).with_name("zero13") / "cases.jsonl")
    parser.add_argument("--catalogue", type=Path, help="retained graph6 records from zero_lone_audit")
    parser.add_argument("--seconds", type=float, default=45, help="timeout for each proof check")
    args = parser.parse_args()
    records = [json.loads(line) for line in args.cases.read_text().splitlines()]
    graphs = set()
    counts = Counter()
    if args.catalogue is not None:
        complete = {g for g in args.catalogue.read_text().splitlines()
                    if 12 <= len(graph6_edges(g, tuple(range(13)))) <= 13}
        assert complete == {r["zero_graph"] for r in records}
    with TemporaryDirectory(prefix="replay-zero13-") as scratch:
        cnf, proof = (Path(scratch) / filename for filename in ("case.cnf", "case.drat"))
        for case in records:
            graph = case["zero_graph"]
            assert case["profile"] == ZERO_PROFILE and graph not in graphs
            assert not case["cuts"] and case["status"] == "unsat"
            assert case.get("min_zero_edges") is None
            graphs.add(graph)
            with cnf.open("w") as out:
                write_dimacs(reconstruct(case), out)
            with cnf.open("rb") as data:
                digest = sha256(data.read()).hexdigest()
            assert digest == case["cnf_sha256"]
            with gzip.open(args.cases.parent / case["proof"], "rb") as compressed:
                with proof.open("wb") as uncompressed:
                    copyfileobj(compressed, uncompressed)
            check = subprocess.run([str(args.checker.resolve()), str(cnf), str(proof), "-U"],
                                   capture_output=True, text=True, timeout=args.seconds)
            if check.returncode or "s VERIFIED" not in check.stdout.splitlines():
                raise RuntimeError(check.stdout + check.stderr)
            edges = len(graph6_edges(graph, tuple(range(13))))
            counts[edges] += 1
            print(f"{case['proof']} verified", flush=True)
    print({str(e): count for e, count in sorted(counts.items())})


if __name__ == "__main__":
    main()
