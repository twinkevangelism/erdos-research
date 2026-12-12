"""Run from the root with python3 -m unittest problem151.test_check_axioms."""

import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPLIT = "Erdos151.CoversTriangles.split"
SOLUTION = "Erdos151.cliqueTransversal_partial"
ADAPTER = HERE.parent / "papers/151/PalomarOrder41.lean"
VERIFY = HERE.parent / "Verify.lean"


def commands(path, prefix=""):
    return [prefix + name for name in
            re.findall(r"^#print axioms (\S+)$", path.read_text(encoding="utf-8"), re.M)]


def report(name, deps="propext, Classical.choice, Quot.sound"):
    if deps is None:
        return f"'{name}' does not depend on any axioms\n"
    return f"'{name}' depends on axioms: [{deps}]\n"


class AxiomAudit(unittest.TestCase):
    def check_log(self, scope, text, failure=None, flags=()):
        with tempfile.TemporaryDirectory() as run:
            log = Path(run) / "reports"
            log.write_text(text, encoding="utf-8")
            proc = subprocess.run(
                [sys.executable, *flags, str(HERE / "check_axioms.py"), scope, str(log)],
                capture_output=True, text=True, cwd=run,
            )
        if failure is None:
            self.assertEqual(proc.returncode, 0, proc.stderr)
        else:
            self.assertEqual(proc.returncode, 1, proc)
            self.assertIn(failure, proc.stderr)

    def test_inventory(self):
        # These 11 files use one namespace each and column-zero public theorems.
        # Private helpers and the archived #137/#963 placeholders are out of scope.
        public = []
        for path in sorted(HERE.glob("*.lean")):
            src = path.read_text(encoding="utf-8")
            self.assertEqual(re.findall(r"^namespace (\S+)$", src, re.M), ["Erdos151"])
            public.extend("Erdos151." + name for name in
                          re.findall(r"^(?:theorem|lemma) +(\S+)", src, re.M))
        self.assertEqual(len(public), 89)
        self.assertEqual(sum(name.count(".") > 1 for name in public), 18)
        manifest = (HERE / "root_axioms.txt").read_text(encoding="utf-8").splitlines()
        self.assertCountEqual(public, [n for n in manifest if n.startswith("Erdos151.")])
        self.assertCountEqual(manifest, commands(VERIFY))

    def test_root(self):
        log = "".join(map(report, commands(VERIFY)))
        self.check_log("root", log)
        self.check_log("root", log.replace(report(SPLIT), ""), "missing reports")
        self.check_log("root", log + report(SPLIT, None), "duplicate report")
        self.check_log("root", log + report("Other.Nested.theorem"), "unexpected report")
        self.check_log("root", log.replace(report(SPLIT), report(SPLIT, "sorryAx")), SPLIT)
        self.check_log("root", log + "malformed\n", "malformed report")

    def test_cross_problem_inventory(self):
        # Simulate an integration that kept only the old campaign reports.
        names = commands(VERIFY)
        old = [n for n in names if n.startswith(("Erdos137.", "Erdos151.", "Erdos963."))]
        self.assertEqual(len(old), 92)
        self.check_log("root", "".join(map(report, old)), "missing reports (62)")
        for namespace in ("Erdos272.", "Erdos864.", "Erdos1206."):
            target = next(n for n in names if n.startswith(namespace))
            with self.subTest(target=target):
                log = "".join(report(n, "sorryAx") if n == target else report(n)
                              for n in names)
                self.check_log("root", log, "forbidden axioms")

    def test_external(self):
        names = commands(ADAPTER, "Erdos151Order41Audit.")
        log = "".join(map(report, names))
        self.check_log("adapter", log)
        self.check_log("adapter", log + report(SOLUTION), "unexpected report")
        self.check_log("adapter", log + report(names[0]), "duplicate report")
        self.check_log("adapter", log.replace(report(names[0]), ""), "missing reports")
        self.check_log("adapter", log.replace(report(names[0]), report(names[0], "bad")), "bad")
        self.check_log("solution", report(SOLUTION, None))
        self.check_log("solution", report(SOLUTION, "\n  propext,\n  Quot.sound\n"))
        self.check_log("solution", "", "missing reports")

    def test_malformed(self):
        for deps in ("", " ", ",propext", "propext,", "propext,,Quot.sound",
                     "propext, propext", "propext] junk [Quot.sound"):
            with self.subTest(deps=deps):
                self.check_log("solution", report(SOLUTION, deps), "malformed")
        for text in (report(SOLUTION)[:-2], report(SOLUTION).rstrip() + " junk",
                     report(SOLUTION) + f"'{SOLUTION}' depends on axioms: [sorryAx"):
            with self.subTest(text=text):
                self.check_log("solution", text, "malformed report")

    def test_optimized_python(self):
        log = "".join(map(report, commands(VERIFY)))
        for flag in ("-O", "-OO"):
            with self.subTest(flag=flag):
                self.check_log("root", log, flags=(flag,))
                bad = log.replace(report(SPLIT), report(SPLIT, "propext, sorryAx"))
                self.check_log("root", bad, "sorryAx", (flag,))
                self.check_log("solution", report(SOLUTION, "Lean.trustCompiler"),
                               "forbidden axioms", (flag,))
                self.check_log("adapter", "", "missing reports", (flag,))


if __name__ == "__main__":
    unittest.main()
