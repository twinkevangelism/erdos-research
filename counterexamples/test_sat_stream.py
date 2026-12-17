"""Check range export identities and the streamed proof coverage ledger."""
from copy import deepcopy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from burnside import count_profiles
from check_sat_stream import check_range


class QueryControls(unittest.TestCase):
    def test_complete_small_domains(self):
        for n, k in [(6, 1), (8, 2)]:
            count = count_profiles(n, k)
            result = subprocess.run(['counterexamples/runs/query_profiles', str(n), str(k),
                                     '0', str(count)], capture_output=True, text=True, check=True)
            profiles = [json.loads(line) for line in result.stdout.splitlines()]
            self.assertEqual(len(profiles), count)
            for ordinal, profile in enumerate(profiles):
                old = subprocess.check_output(['counterexamples/runs/independent', str(n), str(k),
                                               '--query-profile', str(ordinal)], text=True)
                self.assertEqual(profile, json.loads(old))

    def test_archived_profiles(self):
        for k, begin in [(3, 91257), (4, 88709)]:
            result = subprocess.check_output(['counterexamples/runs/query_profiles', '14', str(k),
                                              str(begin), str(begin+16)], text=True)
            for i, line in enumerate(result.splitlines()):
                archived = Path(f'counterexamples/evidence/sat-batch-dec17/n14-k{k}-{begin+i}.json')
                self.assertEqual(json.loads(line), json.loads(archived.read_text()))
            self.assertEqual(len(result.splitlines()), 16)

    def test_bad_ranges(self):
        for args in [('6', '1', '0', '0'), ('6', '1', '0', '11'),
                     ('6', '2', '0', '1'), ('6', '1', '-1', '2'),
                     ('6', '1', '0', str(2**64))]:
            result = subprocess.run(['counterexamples/runs/query_profiles', *args],
                                    capture_output=True, text=True)
            self.assertEqual(result.returncode, 2)


class BundleControls(unittest.TestCase):
    def test_query_timeout_preserves_frontier(self):
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)/'output'
            subprocess.run([sys.executable, '-B', 'counterexamples/sat_stream.py', str(directory),
                            '3', '91273', '91274', '--seconds', '0.001'],
                           check=True, capture_output=True, text=True, timeout=10)
            manifest = json.loads((directory/'manifest.json').read_text())
            self.assertEqual(manifest['status'], 'query_timeout')
            self.assertEqual(check_range(directory, manifest)['end'], 91273)

    def test_worker_error_preserves_frontier(self):
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)/'output'
            binary = Path(tmp)/'bad_query'
            binary.write_text('#!/usr/bin/env python3\n'
                              'print(\'{"n":14,"k":3,"ordinal":0,"rows":[]}\')\n')
            binary.chmod(0o700)
            subprocess.run([sys.executable, '-B', 'counterexamples/sat_stream.py', str(directory),
                            '3', '0', '1', '--binary', str(binary)],
                           check=True, capture_output=True, text=True, timeout=10)
            manifest = json.loads((directory/'manifest.json').read_text())
            self.assertEqual(manifest['status'], 'worker_error')
            self.assertEqual(check_range(directory, manifest)['end'], 0)

    def test_archived_benchmarks(self):
        for k, begin in [(3, 91257), (4, 88709)]:
            directory = Path(f'counterexamples/evidence/stream-bench-k{k}')
            manifest = json.loads((directory/'manifest.json').read_text())
            result = check_range(directory, manifest)
            self.assertEqual((result['k'], result['begin'], result['end']), (k, begin, begin+16))
            for mutation in ['next', 'ordinal', 'checked', 'query', 'worker', 'hash']:
                altered = deepcopy(manifest)
                if mutation == 'next':
                    altered['next'] += 1
                elif mutation == 'ordinal':
                    altered['records'][0]['ordinal'] += 1
                elif mutation == 'checked':
                    altered['records'][0]['checked']['events'] += 1
                elif mutation == 'query':
                    altered['query_exit_code'] = 2
                elif mutation == 'worker':
                    altered['worker_exit_code'] = 1
                else:
                    altered['source_sha256']['query_profiles.cpp'] = '0'*64
                with self.subTest(k=k, mutation=mutation), self.assertRaises(ValueError):
                    check_range(directory, altered)

    def test_missing_proof_and_partial_prefix(self):
        source = Path('counterexamples/evidence/stream-bench-k3')
        manifest = json.loads((source/'manifest.json').read_text())
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            (directory/'profiles.jsonl').write_text((source/'profiles.jsonl').read_text())
            proofs = (source/'proofs.jsonl').read_text().splitlines()
            (directory/'proofs.jsonl').write_text('\n'.join(proofs[1:])+'\n')
            with self.assertRaises(ValueError):
                check_range(directory, manifest)
            (directory/'proofs.jsonl').write_text('')
            manifest.update(records=[], next=manifest['begin'], status='budget_exhausted')
            self.assertEqual(check_range(directory, manifest)['end'], manifest['begin'])
            manifest['status'] = 'complete'
            with self.assertRaises(ValueError):
                check_range(directory, manifest)


if __name__ == '__main__':
    unittest.main()
