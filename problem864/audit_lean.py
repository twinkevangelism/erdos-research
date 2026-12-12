"""Check every explicit #print axioms request. Optional independent definition-only build.

Run at the repo root, after obtaining the pinned dependencies. The isolated check
runs the exact proof body with only the two input definitions, never the upstream
conjectures. It does not substitute for the ordinary project build.
"""
import argparse
import hashlib
import os
from pathlib import Path
import re
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
UPSTREAM = ROOT / ".lake/packages/formal_conjectures/FormalConjectures/ErdosProblems/864.lean"
DIGEST = "daf645019ab16c5d48d2c699dac2583ad21755c010062ba4547c667149818c74"
SOURCE = ROOT / "problem864/Reflection.lean"
VERIFY = ROOT / "Verify.lean"
ALLOW = {"propext", "Classical.choice", "Quot.sound"}
INPUTS = ["Erdos864.sumRepresentations", "Erdos864.HasAtMostOneRepeatedSum"]
IMPORTS = [
    "Analysis.Real.Sqrt", "Algebra.Order.Chebyshev", "Order.Interval.Finset.Nat",
    "Data.Finset.Prod", "Tactic.Linarith", "Tactic.FieldSimp", "Tactic.Ring",
    "Tactic.Positivity",
]


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def inventory():
    source = SOURCE.read_text()
    verify = VERIFY.read_text()
    require(source.count("namespace Erdos864") == 1, "unexpected namespace layout")
    require("import problem864.Reflection\n" in verify, "missing project import")
    require(not re.search(r"\b(sorry|admit|axiom|unsafe|opaque|native_decide|sorryAx)\b",
                          source), "forbidden token")
    own = ["Erdos864." + s for s in re.findall(
        r"^(?:noncomputable )?(?:def|theorem|lemma) +([^\s:(]+)", source, re.M)]
    checks = re.findall(r"^#print axioms +(\S+)\s*$", verify, re.M)
    require(own and len(set(checks)) == len(checks), "empty inventory or repeated check")
    require(own == [s for s in checks if s.startswith("Erdos864.")],
            "Verify.lean must list all declarations, in order")
    return own, checks


def audit(log, expected):
    require("sorryAx" not in log and "error:" not in log, "error or sorryAx in audit")
    reports = re.findall(
        r"'([^']+)'\s+(?:does not depend on any axioms|depends on axioms:\s*\[([^\]]*)\])",
        log)
    names = [name for name, _ in reports]
    require(sorted(names) == sorted(expected),
            f"missing, repeated, or unexpected reports. Expected {expected}, got {names}")
    for name, deps in reports:
        bad = {a.strip() for a in deps.split(",") if a.strip()} - ALLOW
        require(not bad, f"{name} uses forbidden axioms {bad}")
    print(f"PASS: {len(expected)} reports, each within {sorted(ALLOW)}", flush=True)


def isolated(own):
    content = UPSTREAM.read_bytes()
    require(hashlib.sha256(content).hexdigest() == DIGEST, "wrong upstream bytes")
    text = content.decode()
    defs = text[text.index("def sumRepresentations"):text.index("/--\nLet ")]
    require(defs.count("def ") == 2 and "sorry" not in defs, "unexpected definition block")
    body = SOURCE.read_text().split("namespace Erdos864\n", 1)[1]
    require("end Erdos864" in body, "missing namespace end")
    directory = ROOT / ".scratch/isolated864"
    directory.mkdir(parents=True, exist_ok=True)
    header = "module\n" + "".join(f"public import Mathlib.{s}\n" for s in IMPORTS)
    header += "@[expose] public section\nopen scoped Finset\nnamespace Erdos864\n"
    module = directory / "Isolated864.lean"
    module.write_text(header + defs + body)
    (directory / "Verify864.lean").write_text(
        "import Isolated864\n" + "".join(f"#print axioms {s}\n" for s in INPUTS + own))
    print("upstream", DIGEST, "proof body", hashlib.sha256(body.encode()).hexdigest(),
          flush=True)
    libs = [directory] + [d / ".lake/build/lib/lean" for d in
                           sorted((ROOT / ".lake/packages").iterdir()) if d.is_dir()]
    env = dict(os.environ, LEAN_PATH=os.pathsep.join(map(str, libs)))
    version = subprocess.check_output(["lean", "--version"], env=env, cwd=ROOT, text=True)
    print(version.strip(), flush=True)
    require("version 4.33.1," in version, "toolchain mismatch")
    for args in (["-o", "Isolated864.olean", "Isolated864.lean"], ["Verify864.lean"]):
        cmd = ["lean", "-j1", "-DautoImplicit=false", "-DrelaxedAutoImplicit=false"] + args
        print(" ".join(cmd), flush=True)
        start = time.monotonic()
        result = subprocess.run(cmd, cwd=directory, env=env, stdout=subprocess.PIPE,
                                stderr=subprocess.STDOUT, text=True)
        print(result.stdout, end="", flush=True)
        print(f"elapsed={time.monotonic()-start:.3f}s exit={result.returncode}", flush=True)
        result.check_returncode()
        require("error:" not in result.stdout, "compiler error")
    audit(result.stdout, INPUTS + own)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--isolated", action="store_true")
    mode.add_argument("--project-log", type=Path)
    mode.add_argument("--inventory", action="store_true")
    args = parser.parse_args()
    own, all_names = inventory()
    print(f"new={len(own)} project={len(all_names)}", flush=True)
    if args.isolated:
        isolated(own)
    elif args.project_log:
        audit(args.project_log.read_text(), all_names)
    else:
        print("\n".join(own))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, subprocess.CalledProcessError) as error:
        sys.exit(f"FAIL: {error}")
