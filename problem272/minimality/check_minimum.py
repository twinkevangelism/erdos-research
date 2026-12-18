"""Replay the two minimality lemmas against the repository's pinned predicate."""
from pathlib import Path
import os
import re
import subprocess
import sys
import tempfile


HERE = Path(__file__).resolve().parent
REPO = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else HERE.parents[1]
PIN = "f606af160664c5a10952e9a957b100a1cd45bbeb"
FORMAL = REPO / ".lake/packages/formal_conjectures"


def predicate(path):
    source = path.read_text(encoding="utf-8")
    return source[source.index("def IsArithInterSet"):].split("\n\n")[0]


def verify():
    if not FORMAL.is_dir():
        raise SystemExit("Pass a prepared checkout with the pinned Lake dependencies.")
    revision = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=FORMAL, text=True)
    if revision.strip() != PIN:
        raise SystemExit("Wrong Formal Conjectures revision")
    ref = FORMAL / "FormalConjectures/ErdosProblems/272.lean"
    source = HERE / "Minimum.lean"
    if predicate(source) != predicate(ref):
        raise SystemExit("Predicate mismatch")
    print("Pinned predicate matches", flush=True)
    with tempfile.TemporaryDirectory() as tmp:
        env = os.environ.copy()
        env["LEAN_PATH"] = tmp + (os.pathsep + env["LEAN_PATH"] if env.get("LEAN_PATH") else "")
        cmd = ["lake", "env", "lean", "-j1", "-DautoImplicit=false",
               "-DrelaxedAutoImplicit=false", "-R", str(HERE)]
        subprocess.run(cmd + ["-o", str(Path(tmp) / "Minimum.olean"), str(source)],
                       cwd=REPO, env=env, check=True)
        report = subprocess.check_output(cmd + [str(HERE / "AuditMinimum.lean")],
                                         cwd=REPO, env=env, encoding="utf-8")
    print(report)
    prefix = "Erdos272.Minimality.IsArithInterSet"
    expected = {prefix, prefix+".exists_minimum_size_sum", prefix+".mem_of_minimum_size_sum"}
    found = re.findall(r"'([^'\n]+)'\s+(?:depends on axioms:\s*\[([^\]]*)\]|does not depend on any axioms)", report)
    if len(found) != len(expected) or {name for name, _ in found} != expected:
        raise SystemExit("Incomplete declaration audit")
    for name, raw in found:
        axioms = {s.strip() for s in raw.split(",") if s.strip()}
        if axioms - {"propext", "Classical.choice", "Quot.sound"}:
            raise SystemExit("Unexpected axiom in " + name)
    print("Predicate and both minimality lemmas passed the axiom audit.")


if __name__ == "__main__":
    verify()
