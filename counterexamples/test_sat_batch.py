"""Ensure a batch ledger cannot advance past an unverified or wrong profile."""
from copy import deepcopy
import json
from pathlib import Path
import unittest

from check_sat_batch import check_batch


class BatchTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.directory = Path('counterexamples/evidence/sat-batch-dec17')
        cls.manifest = json.loads((cls.directory/'manifest.json').read_text())

    def test_replay(self):
        result = check_batch(self.directory, self.manifest)
        self.assertEqual([(x['k'], x['begin'], x['end']) for x in result],
                         [(3, 91257, 91273), (4, 88709, 88725)])

    def test_cpp_crosscheck(self):
        records = json.loads((self.directory/'baseline.json').read_text())
        self.assertEqual(len(records), 2)
        for record, (k, begin, end) in zip(records, [(3, 91257, 91273), (4, 88709, 88725)]):
            self.assertEqual(record['exit_code'], 0)
            tokens = record['stdout'].split()
            fields = dict(zip(tokens[::2], tokens[1::2]))
            self.assertEqual({key: int(fields[key]) for key in
                              ['n', 'k', 'profiles', 'range_begin', 'range_end', 'candidates']},
                             dict(n=14, k=k, profiles=16, range_begin=begin,
                                  range_end=end, candidates=0))

    def test_bad_ledgers(self):
        def wrong_resume(m):
            m['cases'][0]['next'] += 1

        def missing_profile(m):
            del m['cases'][0]['records'][1]

        def reordered_profile(m):
            m['cases'][0]['records'][0]['ordinal'] += 1

        def unchecked_gap(m):
            del m['cases'][0]['records'][0]['checked']

        def swapped_certificate(m):
            m['cases'][0]['records'][0]['certificate'] = 'n14-k4-88709-proof.json'

        def forged_count(m):
            m['cases'][0]['records'][0]['checked']['events'] += 1

        def failed_producer(m):
            m['cases'][0]['records'][0]['solver']['exit_code'] = 1

        def changed_query(m):
            m['cases'][0]['records'][0]['query']['stdout'] = '{}'

        def wrong_source(m):
            m['source_sha256']['independent.cpp'] = '0'*64

        for mutate in [wrong_resume, missing_profile, reordered_profile, unchecked_gap,
                       swapped_certificate, forged_count, failed_producer, changed_query,
                       wrong_source]:
            with self.subTest(mutation=mutate.__name__):
                manifest = deepcopy(self.manifest)
                mutate(manifest)
                with self.assertRaises(ValueError):
                    check_batch(self.directory, manifest)

    def test_incomplete_case_preserves_gap(self):
        manifest = deepcopy(self.manifest)
        case = manifest['cases'][0]
        case['records'] = [dict(ordinal=case['begin'])]
        case['status'] = 'solver_incomplete'
        case['next'] = case['begin']
        result = check_batch(self.directory, manifest)
        self.assertEqual(result[0]['end'], case['begin'])
        case['status'] = 'complete'
        with self.assertRaises(ValueError):
            check_batch(self.directory, manifest)


if __name__ == '__main__':
    unittest.main()
