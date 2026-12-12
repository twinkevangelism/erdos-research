"""Negative controls for the report parser. Run with python3 -BO."""
import contextlib
import io
import unittest

if __package__:
    from .audit_lean import audit, inventory
else:
    from audit_lean import audit, inventory


class ReportTests(unittest.TestCase):
    def test_require_exact_names_and_dependencies(self):
        names = inventory()[0] + ["Example.nested.lemma_name"]
        sample = "".join(
            f"'{name}' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
            for name in names
        )
        with contextlib.redirect_stdout(io.StringIO()):
            audit(sample, names)
        for tag, bad in [
            ("empty", ""),
            ("missing", sample.split("\n", 1)[1]),
            ("duplicate", sample + sample.splitlines()[0]),
            ("wrong nested name", sample.replace(".nested.", ".")),
            ("bad axiom", sample.replace("propext", "X.forbidden", 1)),
            ("placeholder", sample.replace("Quot.sound", "sorryAx", 1)),
            ("compiler error", sample + "a.lean:5:1: error: bad term"),
        ]:
            with self.subTest(tag=tag), self.assertRaises(ValueError):
                audit(bad, names)


if __name__ == "__main__":
    unittest.main()
