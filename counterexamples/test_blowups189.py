"""Reject incomplete orbit/assignment ledgers and check search provenance."""
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import tempfile
import unittest

from check_blowups189 import verify


class Controls(unittest.TestCase):
    def test_recorded_execution(self):
        directory = Path('counterexamples/evidence/blowups189')
        manifest = json.loads((directory/'manifest.json').read_text())
        self.assertEqual([x['name'] for x in manifest['cases']], ['controls', 'benchmark', 'full'])
        self.assertTrue(all(x['exit_code'] == 0 and x['status'] == 'exited'
                            for x in manifest['cases']))
        self.assertEqual(json.loads((directory/'controls.jsonl').read_text()),
                         dict(kind='controls', assignments=21280, bipartite_controls=2))
        for name, expected in manifest['source_sha256'].items():
            self.assertEqual(hashlib.sha256((Path('counterexamples')/name).read_bytes()).hexdigest(),
                             expected)

    def test_mutations(self):
        records = [json.loads(line) for line in
                   Path('counterexamples/evidence/blowups189/full.jsonl').read_text().splitlines()]
        variants = [records[:-1]]
        duplicate = deepcopy(records)
        qs = [x for x in duplicate if x['kind'] == 'quotient']
        qs[1]['code'] = qs[0]['code']
        variants.append(duplicate)
        sample = deepcopy(records)
        row = next(x for x in sample if x['kind'] == 'sample')
        row['path'] = 1-row['path']
        variants.append(sample)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)/'bad.jsonl'
            for i, bad in enumerate(variants):
                path.write_text(''.join(json.dumps(x)+'\n' for x in bad))
                with self.subTest(mutation=i), self.assertRaises(ValueError):
                    verify(path)


if __name__ == '__main__':
    unittest.main()
