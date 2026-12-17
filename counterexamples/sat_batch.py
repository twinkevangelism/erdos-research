"""Run the fixed, bounded SAT pilot in PLAN_SAT_BATCH.md; never skip a gap."""
import argparse
import hashlib
import json
from pathlib import Path
import platform
import subprocess
import sys
import time

from check_sat_profile import verify


def run(output, binary, seconds):
    output.mkdir(parents=True, exist_ok=False)
    sources = ['sat_batch.py', 'sat_profile.py', 'check_sat_profile.py',
               'independent.cpp']
    manifest = dict(
        n=14, python=platform.python_version(), workers=1, seed=None,
        wall_budget=seconds, refinement_seconds=8, refinement_steps=1000,
        query_cap=12, solver_process_cap=20,
        compiler=subprocess.check_output(['g++', '--version'], text=True).splitlines()[0],
        compile_command=['g++', '-O3', '-std=c++20', '-Wall', '-Wextra',
                         '-Wpedantic', '-Werror', 'counterexamples/independent.cpp',
                         '-o', str(binary)],
        source_sha256={name: hashlib.sha256((Path('counterexamples')/name).read_bytes()).hexdigest()
                       for name in sources},
        binary_sha256=hashlib.sha256(binary.read_bytes()).hexdigest(),
        cases=[dict(k=k, begin=start, requested_end=start+16, next=start,
                    status='pending', records=[])
               for k, start in [(3, 91257), (4, 88709)]])
    started = time.monotonic()
    deadline = started+seconds

    def save():
        manifest['seconds'] = round(time.monotonic()-started, 4)
        (output/'manifest.json').write_text(json.dumps(manifest, indent=2)+'\n')

    def execute(command, cap):
        remaining = deadline-time.monotonic()
        if remaining <= 0:
            return dict(command=command, exit_code=None, status='budget_exhausted')
        try:
            result = subprocess.run(command, text=True, capture_output=True,
                                    timeout=min(cap, remaining))
            return dict(command=command, exit_code=result.returncode,
                        stdout=result.stdout, stderr=result.stderr)
        except subprocess.TimeoutExpired:
            return dict(command=command, exit_code=None, status='timeout')

    for _ in range(16):
        for case in manifest['cases']:
            if case['status'] not in ('pending', 'verified'):
                continue
            ordinal, k = case['next'], case['k']
            record = dict(ordinal=ordinal)
            case['records'].append(record)
            tick = time.monotonic()
            profile_path = output/f'n14-k{k}-{ordinal}.json'
            proof_path = output/f'n14-k{k}-{ordinal}-proof.json'
            query = execute([str(binary), '14', str(k), '--query-profile', str(ordinal)], 12)
            record['query'] = query
            case['status'] = 'query_incomplete'
            if query.get('exit_code') == 0:
                profile = json.loads(query['stdout'])
                if (profile['n'], profile['k'], profile['ordinal']) != (14, k, ordinal):
                    raise ValueError('query identity mismatch')
                profile_path.write_text(json.dumps(profile, separators=(',', ':'))+'\n')
                command = [sys.executable, '-B', 'counterexamples/sat_profile.py',
                           str(profile_path), str(proof_path), '--seconds', '8', '--steps', '1000']
                solved = execute(command, 20)
                record['solver'] = solved
                case['status'] = 'solver_incomplete'
                if solved.get('exit_code') == 0:
                    proof = json.loads(proof_path.read_text())
                    if proof['profile'] != profile:
                        raise ValueError('certificate profile mismatch')
                    record['solver_status'] = proof['status']
                    case['status'] = proof['status']
                    if proof['status'] == 'proof_produced':
                        record['checked'] = verify(proof)
                        record['certificate'] = proof_path.name
                        case['next'] += 1
                        case['status'] = 'verified'
            record['seconds'] = round(time.monotonic()-tick, 4)
            print(k, ordinal, case['status'], record['seconds'], flush=True)
            save()
            if case['status'] == 'candidate':
                return manifest
    for case in manifest['cases']:
        if case['next'] == case['requested_end']:
            case['status'] = 'complete'
    save()
    return manifest


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    parser.add_argument('--binary', type=Path, default=Path('counterexamples/runs/independent'))
    parser.add_argument('--seconds', type=float, default=120)
    args = parser.parse_args()
    if not 0 < args.seconds <= 120:
        parser.error('total budget must be in (0,120] seconds')
    run(args.output, args.binary, args.seconds)
