"""Bounded SAT range search, with one enumeration and one persistent worker."""
import argparse
import hashlib
import json
import multiprocessing as mp
from pathlib import Path
import platform
import subprocess
import time


SOURCES = ['sat_stream.py', 'check_sat_stream.py', 'query_profiles.cpp',
           'independent.cpp', 'sat_profile.py', 'check_sat_profile.py']


def worker(connection):
    from sat_profile import solve
    from check_sat_profile import verify
    try:
        while True:
            request = connection.recv()
            if request is None:
                return
            profile, seconds = request
            result = solve(profile, seconds, 1000)
            checked = verify(result) if result['status'] == 'proof_produced' else None
            connection.send(dict(result=result, checked=checked))
    except EOFError:
        pass
    except Exception as error:
        connection.send(dict(error=type(error).__name__+': '+str(error)))
    finally:
        connection.close()


def run(output, binary, k, begin, end, seconds):
    output.mkdir(parents=True, exist_ok=False)
    started = time.monotonic()
    deadline = started+seconds
    command = [str(binary), '14', str(k), str(begin), str(end)]
    manifest = dict(n=14, k=k, begin=begin, requested_end=end, next=begin,
                    status='query_incomplete', workers=1, seed=None,
                    wall_budget=seconds, refinement_seconds=8,
                    refinement_steps=1000, profile_cap=20,
                    python=platform.python_version(), query_command=command,
                    source_sha256={name: hashlib.sha256((Path('counterexamples')/name).read_bytes()).hexdigest()
                                   for name in SOURCES},
                    binary_sha256=hashlib.sha256(binary.read_bytes()).hexdigest(),
                    compiler=subprocess.check_output(['g++', '--version'], text=True).splitlines()[0],
                    compile_command=['g++', '-O3', '-std=c++20', '-Wall', '-Wextra',
                                     '-Wpedantic', '-Werror', 'counterexamples/query_profiles.cpp',
                                     '-o', str(binary)], records=[])

    def save():
        manifest['seconds'] = round(time.monotonic()-started, 4)
        (output/'manifest.json').write_text(json.dumps(manifest, indent=2)+'\n')

    save()
    try:
        query = subprocess.run(command, text=True, capture_output=True,
                               timeout=max(0.001, min(12, deadline-time.monotonic())))
    except subprocess.TimeoutExpired:
        manifest.update(status='query_timeout', query_exit_code=None)
        save()
        return manifest
    manifest.update(query_exit_code=query.returncode, query_stderr=query.stderr,
                    query_seconds=round(time.monotonic()-started, 4))
    (output/'profiles.jsonl').write_text(query.stdout)
    if query.returncode:
        save()
        return manifest
    profiles = [json.loads(line) for line in query.stdout.splitlines()]
    if len(profiles) != end-begin or any(
            (p['n'], p['k'], p['ordinal']) != (14, k, begin+i)
            for i, p in enumerate(profiles)):
        raise ValueError('query range identity mismatch')
    context = mp.get_context('spawn')
    parent, child = context.Pipe()
    process = context.Process(target=worker, args=(child,))
    process.start()
    child.close()
    try:
        with (output/'proofs.jsonl').open('w') as proofs:
            for profile in profiles:
                remaining = deadline-time.monotonic()
                manifest['status'] = 'budget_exhausted'
                if remaining <= 0:
                    break
                tick = time.monotonic()
                parent.send((profile, min(8, remaining)))
                if not parent.poll(min(20, remaining)):
                    manifest['status'] = 'profile_timeout'
                    break
                try:
                    reply = parent.recv()
                except EOFError:
                    manifest['status'] = 'worker_failed'
                    break
                if 'error' in reply:
                    manifest.update(status='worker_error', error=reply['error'])
                    break
                result = reply['result']
                if result['profile'] != profile:
                    raise ValueError('worker used another matrix')
                manifest['status'] = result['status']
                if result['status'] != 'proof_produced':
                    (output/'stopped_result.json').write_text(json.dumps(result)+'\n')
                    break
                proofs.write(json.dumps(result, separators=(',', ':'))+'\n')
                proofs.flush()
                manifest['records'].append(dict(ordinal=profile['ordinal'],
                    checked=reply['checked'], seconds=round(time.monotonic()-tick, 4)))
                manifest['next'] += 1
                manifest['status'] = 'verified_prefix'
                save()
                print(k, profile['ordinal'], 'verified', flush=True)
            if manifest['next'] == end:
                manifest['status'] = 'complete'
    finally:
        try:
            parent.send(None)
        except (BrokenPipeError, EOFError, OSError):
            pass
        parent.close()
        process.join(0.1)
        if process.is_alive():
            process.terminate()
            process.join()
        manifest['worker_exit_code'] = process.exitcode
        save()
    return manifest


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    parser.add_argument('k', type=int, choices=[3, 4])
    parser.add_argument('begin', type=int)
    parser.add_argument('end', type=int)
    parser.add_argument('--seconds', type=float, default=60)
    parser.add_argument('--binary', type=Path, default=Path('counterexamples/runs/query_profiles'))
    args = parser.parse_args()
    if not (0 <= args.begin < args.end < 2**64 and args.end-args.begin <= 4096
            and 0 < args.seconds <= 120):
        parser.error('invalid range or budget')
    run(args.output, args.binary, args.k, args.begin, args.end, args.seconds)
