"""Check a bundled SAT range using only the independent standard-library checker."""
import hashlib
import json
from pathlib import Path
import sys

from check_sat_profile import verify


def require(ok, message):
    if not ok:
        raise ValueError(message)


def check_range(directory, manifest):
    n, k, begin, end = (manifest[x] for x in ['n', 'k', 'begin', 'requested_end'])
    require(n == 14 and k in (3, 4) and
            type(begin) is int and type(end) is int and
            0 <= begin < end < 2**64 and end-begin <= 4096, 'invalid range')
    require(set(manifest['source_sha256']) ==
            {'sat_stream.py', 'check_sat_stream.py', 'query_profiles.cpp',
             'independent.cpp', 'sat_profile.py', 'check_sat_profile.py'}, 'source list mismatch')
    for name, expected in manifest['source_sha256'].items():
        actual = hashlib.sha256((Path('counterexamples')/name).read_bytes()).hexdigest()
        require(actual == expected, f'source changed: {name}')
    proofs_path = directory/'proofs.jsonl'
    proofs = [json.loads(line) for line in proofs_path.read_text().splitlines()] if proofs_path.exists() else []
    records = manifest['records']
    require(len(proofs) == len(records) <= end-begin, 'proof count mismatch')
    if manifest.get('query_exit_code') == 0:
        profiles = [json.loads(line) for line in (directory/'profiles.jsonl').read_text().splitlines()]
        require(len(profiles) == end-begin, 'incomplete matrix range')
        for i, profile in enumerate(profiles):
            require((profile['n'], profile['k'], profile['ordinal']) == (n, k, begin+i),
                    'matrix gap or reordering')
    else:
        require(not proofs, 'certified range without successful query')
        profiles = []
    totals = dict(events=0, clauses=0, proof_nodes=0)
    for i, (proof, record) in enumerate(zip(proofs, records)):
        require(record['ordinal'] == begin+i, 'certificate gap or reordering')
        require(proof['profile'] == profiles[i], 'certificate uses another matrix')
        checked = verify(proof)
        require(checked == record['checked'], 'verification count mismatch')
        for key in totals:
            totals[key] += checked[key]
    next_ordinal = begin+len(proofs)
    require(manifest['next'] == next_ordinal, 'incorrect resume point')
    require((manifest['status'] == 'complete') == (next_ordinal == end),
            'incorrect completion claim')
    if manifest['status'] == 'complete':
        require(manifest['worker_exit_code'] == 0, 'worker did not exit cleanly')
    return dict(k=k, begin=begin, end=next_ordinal, **totals)


if __name__ == '__main__':
    directory = Path(sys.argv[1])
    print('Verified', check_range(directory, json.loads((directory/'manifest.json').read_text())))
