"""Run the controls, benchmark and bounded pilot in PLAN_189_BLOWUPS.md."""
import hashlib
import json
from pathlib import Path
import platform
import subprocess
import time


def run(output):
    output.mkdir(parents=True, exist_ok=False)
    binary = 'counterexamples/runs/blowups189'
    flags = ['-O3', '-std=c++20', '-Wall', '-Wextra', '-Wpedantic', '-Werror']
    command = ['g++', *flags, 'counterexamples/blowups189.cpp', '-o', binary]
    subprocess.run(command, check=True)
    manifest = dict(target=189, n=12, quotient_order=6,
        upstream_revision='bf1c2a2837816e9ce21058a6ff0b849346152483',
        python=platform.python_version(), workers=1, seed=None,
        compiler=subprocess.check_output(['g++', '--version'], text=True).splitlines()[0],
        compile_command=command,
        source_sha256={name: hashlib.sha256((Path('counterexamples')/name).read_bytes()).hexdigest()
                       for name in ['blowups189.cpp', 'run_blowups189.py', 'check_blowups189.py']},
        binary_sha256=hashlib.sha256(Path(binary).read_bytes()).hexdigest(), cases=[])
    for name, extra, cap in [('controls', ['--selftest'], 20),
                             ('benchmark', ['--limit', '4'], 20), ('full', [], 120)]:
        record = dict(name=name, command=[binary, *extra], cap_seconds=cap)
        started = time.monotonic()
        with (output/f'{name}.jsonl').open('w') as out, (output/f'{name}.stderr').open('w') as err:
            process = subprocess.Popen(record['command'], stdout=out, stderr=err)
            try:
                record['exit_code'] = process.wait(timeout=cap)
                record['status'] = 'exited'
            except subprocess.TimeoutExpired:
                process.kill()
                record.update(exit_code=process.wait(), status='timeout')
        record['seconds'] = round(time.monotonic()-started, 4)
        manifest['cases'].append(record)
        (output/'manifest.json').write_text(json.dumps(manifest, indent=2)+'\n')
        print(name, record['status'], record['exit_code'], record['seconds'], flush=True)
        if record['exit_code'] not in (0, 3):
            return manifest  # Preserve even a truncated final JSON line after a timeout.
        lines = [json.loads(x) for x in (output/f'{name}.jsonl').read_text().splitlines()]
        if record['exit_code'] == 3:
            from check_blowups189 import expand
            from screen import screen
            candidate = next(x for x in lines if x['kind'] == 'candidate')
            data = expand(candidate)
            (output/'candidate.json').write_text(json.dumps(data)+'\n')
            (output/'candidate-check.json').write_text(json.dumps(screen(**data), indent=2)+'\n')
            return manifest
        if name == 'controls' and lines != [dict(kind='controls', assignments=21280, bipartite_controls=2)]:
            raise ValueError('controls did not complete')
        if name == 'benchmark' and (not lines or lines[-1]['kind'] != 'summary' or
                                     lines[-1]['completed_quotients'] != 4):
            raise ValueError('benchmark did not complete')
    return manifest


if __name__ == '__main__':
    import sys
    run(Path(sys.argv[1]))
