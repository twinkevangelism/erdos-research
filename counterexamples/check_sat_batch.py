"""Replay a SAT batch and independently recompute its contiguous prefixes."""
import hashlib
import json
from pathlib import Path
import sys

from check_sat_profile import verify


def require(ok, message):
    if not ok:
        raise ValueError(message)


def check_batch(directory, manifest):
    require(manifest['n'] == 14 and len(manifest['cases']) == 2, 'wrong domain')
    require(set(manifest['source_sha256']) ==
            {'sat_batch.py', 'sat_profile.py', 'check_sat_profile.py', 'independent.cpp'},
            'source list mismatch')
    for name, expected in manifest['source_sha256'].items():
        actual = hashlib.sha256((Path('counterexamples')/name).read_bytes()).hexdigest()
        require(actual == expected, f'source changed: {name}')
    summary = []
    for case, (k, begin) in zip(manifest['cases'], [(3, 91257), (4, 88709)]):
        require((case['k'], case['begin'], case['requested_end']) ==
                (k, begin, begin+16), 'case identity mismatch')
        require(len(case['records']) <= 16, 'too many profiles')
        next_ordinal = begin
        totals = dict(events=0, clauses=0, proof_nodes=0)
        for i, record in enumerate(case['records']):
            ordinal = begin+i
            require(record['ordinal'] == ordinal, 'profile gap or reordering')
            if 'checked' not in record:
                require(i == len(case['records'])-1, 'skipped unverified profile')
                require('certificate' not in record, 'unchecked certificate')
                break
            profile_name = f'n14-k{k}-{ordinal}.json'
            certificate_name = f'n14-k{k}-{ordinal}-proof.json'
            require(record['certificate'] == certificate_name, 'certificate identity mismatch')
            require(record['query']['exit_code'] == record['solver']['exit_code'] == 0,
                    'unsuccessful producer')
            require(record['solver_status'] == 'proof_produced', 'unverified solver result')
            profile = json.loads((directory/profile_name).read_text())
            require((profile['n'], profile['k'], profile['ordinal']) == (14, k, ordinal),
                    'matrix identity mismatch')
            require(json.loads(record['query']['stdout']) == profile, 'query output mismatch')
            proof = json.loads((directory/certificate_name).read_text())
            require(proof['profile'] == profile, 'proof uses another matrix')
            checked = verify(proof)
            require(checked == record['checked'], 'verification counts mismatch')
            for key in totals:
                totals[key] += checked[key]
            next_ordinal += 1
        require(case['next'] == next_ordinal, 'incorrect resume point')
        require((case['status'] == 'complete') == (next_ordinal == begin+16),
                'incorrect completion claim')
        summary.append(dict(k=k, begin=begin, end=next_ordinal, **totals))
    return summary


if __name__ == '__main__':
    directory = Path(sys.argv[1])
    print('Verified', check_batch(directory, json.loads((directory/'manifest.json').read_text())))
