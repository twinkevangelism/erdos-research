"""Regression tests for the manifest and axiom-log audit. Uses the reduced-import log."""
from pathlib import Path
import unittest

from audit_lean import audit


class AxiomAuditTests(unittest.TestCase):
    def test_good_and_damaged_reports(self):
        src = (Path(__file__).parent / 'evidence' / 'compact.log').read_text()
        audit(src)
        line = next(x for x in src.splitlines(keepends=True) if 'pair_or_min_three' in x)
        cases = {
            'duplicate': src+line,
            'missing nested name': src.replace(line, ''),
            'inherited placeholder': src.replace('Quot.sound', 'sorryAx', 1),
            'custom axiom': src.replace('Quot.sound', 'extra.axiom', 1),
            'Lean error': src+'\nerror: failure',
            'no output': '',
        }
        for label, bad in cases.items():
            with self.subTest(case=label), self.assertRaises(ValueError):
                audit(bad)


if __name__ == '__main__':
    unittest.main()
