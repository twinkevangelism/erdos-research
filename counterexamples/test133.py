"""Adversarial certificate checks plus independent equality and orbit controls."""
import json
from copy import deepcopy
from pathlib import Path
import subprocess
import shutil
import tempfile
import unittest

from check133 import analyse, catalogue, decode, encode, replay


class Controls(unittest.TestCase):
    def test_final_ledger_and_mutations(self):
        source = Path('counterexamples/evidence/c4free133')
        manifest = json.loads((source/'manifest.json').read_text())
        completed = replay(source)['completed_orders']
        self.assertEqual(completed, list(range(2, 15)))
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)/'records'
            shutil.copytree(source, directory)
            for key in ['graphs', 'verification_exit_code', 'name']:
                bad = deepcopy(manifest)
                row = bad['cases'][-1]
                row[key] = row[key]+1 if isinstance(row[key], int) else 'n99'
                (directory/'manifest.json').write_text(json.dumps(bad))
                with self.subTest(key=key), self.assertRaises(ValueError):
                    replay(directory)
            partial = deepcopy(manifest)
            partial['cases'][-1]['status'] = 'verification_timeout'
            (directory/'manifest.json').write_text(json.dumps(partial))
            self.assertEqual(replay(directory)['completed_orders'], list(range(2, 14)))

    def reject(self, line):
        result = subprocess.run(['counterexamples/runs/verify133'], input=line+'\n',
                                text=True, capture_output=True)
        self.assertEqual(result.returncode, 2)

    def test_equality_and_mutations(self):
        records = Path('counterexamples/evidence/c4free133/equality.cert').read_text().splitlines()
        for line, expected in zip(records, [(5, 2, 10, 4), (10, 2, 30, 5)]):
            encoded, length, code = line.split()
            n, edges = decode(encoded)
            result = analyse(n, edges)
            self.assertEqual((n, result['radius'], result['local_sum'], result['longest_path']), expected)
            self.assertFalse(result['counterexample'])
            valid = subprocess.run(['counterexamples/runs/verify133'], input=line+'\n',
                                   text=True, capture_output=True)
            self.assertEqual(valid.returncode, 0)
            self.reject(f'{encoded} {length} 0')
            self.reject(f'{encoded} 2 {int(code) & 255}')
            self.reject(f'{encoded} {length} {1 << 63}')
        c5 = encode(5, [(v, (v+1) % 5) for v in range(5)])
        for vertices in [[0, 1, 2, 3, 4], [0, 2, 3, 4]]:
            code = sum(v << (4*i) for i, v in enumerate(vertices))
            self.reject(f'{c5} {len(vertices)} {code}')

    def test_invalid_graphs(self):
        graphs = [encode(4, [(0, 1), (1, 2), (2, 3), (3, 0)]), encode(4, [(0, 1)])]
        with tempfile.TemporaryDirectory() as tmp:
            for encoded in graphs:
                self.reject(f'{encoded} 2 16')
                result = subprocess.run(['counterexamples/runs/search133', str(Path(tmp)/'candidate.json')],
                                        input=encoded+'\n', text=True, capture_output=True)
                self.assertEqual(result.returncode, 2)
                self.assertFalse((Path(tmp)/'candidate.json').exists())

    def test_catalogue_and_mutations(self):
        source = Path('counterexamples/evidence/c4free133/n6.cert')
        result = catalogue(source)
        self.assertEqual(result['representatives'], 19)
        lines = source.read_text().splitlines()
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)/'bad.cert'
            for changed in [lines[:-1], lines+[lines[0]]]:
                path.write_text('\n'.join(changed)+'\n')
                with self.assertRaises(ValueError):
                    catalogue(path)


if __name__ == '__main__':
    unittest.main()
