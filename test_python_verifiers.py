"""Run with python3 -m unittest -v test_python_verifiers from the repository root."""

import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


ROOT = Path(__file__).resolve().parent
REPLAY = "problem151/incremental_probe.py"
CERTIFICATE = ROOT / "problem151/incremental_probe.json"
TRIPLES = "check_erdos137_triples.py"


class VerifierTests(unittest.TestCase):
    def check_cli(self, *args, error=None, output=None):
        # -E prevents an inherited PYTHONOPTIMIZE from changing the baseline.
        for flags in ([], ["-O"], ["-OO"]):
            with self.subTest(flags=flags):
                result = subprocess.run([sys.executable, "-E", *flags, *args], cwd=ROOT,
                                        text=True, capture_output=True, timeout=30)
                if error is not None:
                    self.assertNotEqual(result.returncode, 0)
                    self.assertIn(error, result.stderr)
                else:
                    self.assertEqual(result.returncode, 0, result.stderr)
                    self.assertIn(output, result.stdout)

    def test_duplicate_catalogue(self):
        # Valid records from the two McKay files referenced in OMEGA4.md.
        with TemporaryDirectory() as folder:
            catalogue = Path(folder) / "repeat.g6"
            base = Path(folder) / "base.g6"
            catalogue.write_text("P??GaOo`XMGsIcT?pSLaGuA?\n" * 7)
            base.write_text("Ls`?XGRQR@B`Kc\n")
            self.check_cli("problem151/audit_r36_catalogue.py", catalogue, base,
                           error="seven distinct records")

    def test_archived_replay(self):
        self.check_cli(REPLAY, "--replay", CERTIFICATE, output=CERTIFICATE.read_text())

    def test_uncovered_switch_assignments(self):
        families = json.loads(CERTIFICATE.read_text())
        families[0]["cuts"].pop()  # Leave the claimed zero remaining count untouched.
        with TemporaryDirectory() as folder:
            path = Path(folder) / "partial.json"
            path.write_text(json.dumps(families))
            self.check_cli(REPLAY, "--replay", path, error="16 uncovered assignments")

    def test_empty_replay(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "empty.json"
            path.write_text("[]")
            self.check_cli(REPLAY, "--replay", path, error="nonempty family list")

    def test_fake_generator(self):
        # A summary alone also omits all the unfiltered position rows.
        for fake, error in [("", "missing generator summary"),
                            ("endpoint=27 hits=0\n", "differing rows")]:
            with self.subTest(fake=fake):
                self.check_cli("-c", "import check_erdos137_triples as c\n"
                               f"c.check_output = lambda *a, **k: {fake!r}\n"
                               "c.check_small(27)", error=error)

    def test_overlap_counts(self):
        # No centers in the first block at step 1. The first true overlap
        # starts at endpoint 6, and the boundary at 49 duplicates 50 too.
        for bound, count in [(3, 2), (5, 3), (6, 4), (50, 18), (51, 20)]:
            with self.subTest(bound=bound):
                self.check_cli(TRIPLES, "--count", str(bound), "1", str(count),
                               output=f"generated_with_overlap={count}\n")

    def test_incorrect_reported_count(self):
        self.check_cli(TRIPLES, "--count", "3", "1", "4", error="computed 2 generations")

    def test_missing_factor_output(self):
        self.check_cli("-c", "import check_erdos137_triples as c\n"
                       "c.check_output = lambda *a, **k: ''\n"
                       "c.check_generation_count(6, 1, 4)", error="factor output rows")


if __name__ == "__main__":
    unittest.main()
