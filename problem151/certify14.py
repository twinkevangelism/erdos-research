"""Generate and replay RUP certificates for the 14-edge stage ledgers."""

import argparse
from concurrent.futures import ProcessPoolExecutor
import gzip
from hashlib import sha256
import json
from pathlib import Path
from shutil import copyfileobj
import subprocess
import sys
from tempfile import TemporaryDirectory
from time import monotonic

from attachment_masks import graph6_rows


def run(command, seconds, **kwargs):
    return subprocess.run(command, timeout=seconds, stderr=subprocess.PIPE, check=True, **kwargs)


def verify(checker, cnf, proof, seconds, extra=()):
    result = run([checker, str(cnf), str(proof), *extra], seconds,
                 stdout=subprocess.PIPE, text=True)
    if "s VERIFIED" not in result.stdout.splitlines():
        raise RuntimeError("DRAT-trim did not verify the proof")


def build(record, seconds, cnf, proof=None):
    graph = record["graph6"]
    directory = Path(__file__).parent
    if "fibres" in record:
        script = directory / "residual14.py"
        options = ["--fibres", str(record["fibres"]), "--min-free", str(record["min_free"])]
        if record.get("density", False):
            options.append("--tight-density")
        if record.get("retain", False):
            options.append("--retain-zero-cliques")
    else:
        script = directory / "search14.py"
        options = [] if record["fixed_four"] else ["--without-four"]
    command = [sys.executable, str(script), "--dimacs", graph, *options]
    if proof is not None:
        command.extend(["--proof", str(proof), "--proof-solver", record.get("solver", "g4")])
    with cnf.open("wb") as out:
        run(command, seconds, stdout=out)
    return sha256(cnf.read_bytes()).hexdigest()


def generate_one(task):
    record, index, directory, checker, seconds = task
    start = monotonic()
    result = {k: record[k] for k in ("graph6", "fibres", "min_free", "fixed_four", "density", "retain") if k in record}
    result["id"] = index
    with TemporaryDirectory(prefix="zero14-proof-") as target:
        tmp = Path(target)
        cnf, raw, trim = (tmp / name for name in ("case.cnf", "case.drat", "trim.drat"))
        stage = "generation"
        try:
            result["cnf_sha256"] = build(record, seconds, cnf, raw)
            stage = "trimming"
            verify(checker, cnf, raw, seconds, ("-l", str(trim)))
            stage = "replay"
            verify(checker, cnf, trim, seconds, ("-U",))
            name = f"z14-{index:03}.drat.gz"
            with trim.open("rb") as src, (directory / name).open("wb") as dest:
                with gzip.GzipFile(filename="", mode="wb", fileobj=dest, mtime=0) as packed:
                    copyfileobj(src, packed)
            result.update(proof=name, status="verified-rup", proof_bytes=(directory / name).stat().st_size)
        except subprocess.TimeoutExpired:
            result.update(status="proof-timeout", step=stage)
        except (subprocess.CalledProcessError, RuntimeError) as exc:
            if isinstance(exc, subprocess.CalledProcessError) and exc.stderr:
                print(exc.stderr, file=sys.stderr)
            result.update(status="proof-failed", step=stage)
    result["elapsed"] = monotonic() - start
    return result



def replay_one(task):
    record, directory, checker, seconds = task
    with TemporaryDirectory(prefix="replay-zero14-") as target:
        cnf, proof = (Path(target) / n for n in ("case.cnf", "case.drat"))
        assert build(record, seconds, cnf) == record["cnf_sha256"]
        with gzip.open(directory / record["proof"], "rb") as packed, proof.open("wb") as out:
            copyfileobj(packed, out)
        verify(checker, cnf, proof, seconds, ("-U",))
    return record["proof"]


def read(path):
    return [json.loads(line) for line in path.read_text().splitlines()]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("checker", type=Path)
    p.add_argument("--input", action="append", type=Path, default=[])
    p.add_argument("--output", type=Path)
    p.add_argument("--workers", type=int, default=2)
    p.add_argument("--seconds", type=float, default=25)
    p.add_argument("--replay", type=Path)
    p.add_argument("--catalogue", type=Path,
                   default=Path(__file__).with_name("zero13") / "sparse-survivors.g6")
    args = p.parse_args()
    checker = str(args.checker.resolve())
    graph_ids = {g: j + 1 for j, g in enumerate(g for g in args.catalogue.read_text().splitlines()
                  if sum(row.bit_count() for row in graph6_rows(g)) == 28)}
    if args.replay:
        checked = set()
        tasks = []
        for record in read(args.replay):
            if record["status"] != "verified-rup":
                continue
            graph = record["graph6"]
            assert graph not in checked and graph_ids[graph] == record["id"]
            checked.add(graph)
            tasks.append((record, args.replay.parent, checker, args.seconds))
        with ProcessPoolExecutor(max_workers=args.workers) as pool:
            for result in pool.map(replay_one, tasks):
                print(result, "verified", flush=True)
        print(f"{len(checked)} graphs verified")
    else:
        if not args.input or not args.output:
            p.error("generation requires input ledgers and an output directory")
        by_graph = {}
        for file in args.input:
            for record in read(file):
                if record["status"] == "unsat-unverified":
                    by_graph.setdefault(record["graph6"], record)
        args.output.mkdir(parents=True, exist_ok=True)
        tasks = [(r, graph_ids[g], args.output, checker, args.seconds) for g, r in by_graph.items()]
        with ProcessPoolExecutor(max_workers=args.workers) as pool:
            for result in pool.map(generate_one, tasks):
                print(json.dumps(result), flush=True)


if __name__ == "__main__":
    main()
