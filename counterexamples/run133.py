"""Bounded geng/search/certificate-verifier pipeline for PLAN_133_C4FREE.md."""
import hashlib
import json
from pathlib import Path
import platform
import re
import shutil
import subprocess
import time

from check133 import encode, analyse, catalogue


def digest(path):
    h = hashlib.sha256()
    with path.open('rb') as source:
        for chunk in iter(lambda: source.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def run(output, max_order=12):
    output.mkdir(parents=True, exist_ok=False)
    raw = Path('counterexamples/runs')/(output.name+'-certificates')
    raw.mkdir(exist_ok=False)
    geng = '.scratch/nauty2_9_3/geng'
    flags = ['-O3', '-std=c++20', '-Wall', '-Wextra', '-Wpedantic', '-Werror']
    commands = [['g++', *flags, f'counterexamples/{name}.cpp', '-o', f'counterexamples/runs/{name}']
                for name in ['search133', 'verify133']]
    for command in commands:
        subprocess.run(command, check=True)
    manifest = dict(target=133, orders=list(range(2, max_order+1)), workers=1, seed=None,
        upstream_revision='cd7eb4d653bce6ebc93280bd447895372ae17fc3',
        python=platform.python_version(), compiler=subprocess.check_output(['g++', '--version'], text=True).splitlines()[0],
        compile_commands=commands,
        source_sha256={name: digest(Path('counterexamples')/name)
                       for name in ['search133.cpp', 'verify133.cpp', 'check133.py', 'run133.py']},
        generator=dict(version='nauty 2.9.3', url='https://pallini.di.uniroma1.it/nauty2_9_3.tar.gz',
                       archive_sha256=digest(Path('.scratch/nauty2_9_3.tar.gz')),
                       executable_sha256=digest(Path(geng)),
                       build_commands=['./configure', 'make -j1 geng']), cases=[])

    def save():
        (output/'manifest.json').write_text(json.dumps(manifest, indent=2)+'\n')

    def case(n, cap, verify_cap, source=None):
        name = f'n{n}' if source is None else 'equality'
        cert = raw/(name+'.cert')
        candidate = output/(name+'-candidate.json')
        record = dict(name=name, search_cap=cap, verification_cap=verify_cap,
                      search_command=['counterexamples/runs/search133', str(candidate)],
                      verification_command=['counterexamples/runs/verify133'])
        started = time.monotonic()
        generator = None
        with cert.open('w') as out, (output/(name+'-search.stderr')).open('w') as err:
            if source is None:
                record['generator_command'] = [geng, '-cf', str(n)]
                with (output/(name+'-generator.stderr')).open('w') as generator_err:
                    generator = subprocess.Popen(record['generator_command'], stdout=subprocess.PIPE, stderr=generator_err)
                    search = subprocess.Popen(record['search_command'], stdin=generator.stdout, stdout=out, stderr=err)
                    generator.stdout.close()
                    try:
                        record['search_exit_code'] = search.wait(timeout=cap)
                        if record['search_exit_code']:
                            if generator.poll() is None:
                                generator.terminate()
                        record['generator_exit_code'] = generator.wait(timeout=max(.01, cap-(time.monotonic()-started)))
                        record['status'] = 'exited'
                    except subprocess.TimeoutExpired:
                        for process in [search, generator]:
                            if process.poll() is None:
                                process.kill()
                        record.update(status='timeout', search_exit_code=search.wait(), generator_exit_code=generator.wait())
            else:
                with source.open() as inp:
                    search = subprocess.Popen(record['search_command'], stdin=inp, stdout=out, stderr=err)
                    try:
                        record.update(search_exit_code=search.wait(timeout=cap), status='exited')
                    except subprocess.TimeoutExpired:
                        search.kill()
                        record.update(search_exit_code=search.wait(), status='timeout')
        record['search_seconds'] = round(time.monotonic()-started, 4)
        manifest['cases'].append(record)
        save()
        if record['search_exit_code'] == 3:
            data = json.loads(candidate.read_text())
            checked = analyse(data['n'], data['edges'])
            (output/(name+'-candidate-check.json')).write_text(json.dumps(checked, indent=2)+'\n')
            return False
        if record['status'] != 'exited' or record['search_exit_code'] or record.get('generator_exit_code', 0):
            return False
        summary = json.loads((output/(name+'-search.stderr')).read_text().splitlines()[-1])
        count = summary['graphs']
        if source is None:
            message = (output/(name+'-generator.stderr')).read_text()
            match = re.search(r'>Z\s+(\d+)\s+graphs generated', message)
            if match is None or int(match.group(1)) != count:
                raise ValueError('generator/search count mismatch')
        started = time.monotonic()
        with cert.open() as inp, (output/(name+'-verification.json')).open('w') as out, \
             (output/(name+'-verification.stderr')).open('w') as err:
            process = subprocess.Popen(record['verification_command'], stdin=inp, stdout=out, stderr=err)
            try:
                record['verification_exit_code'] = process.wait(timeout=verify_cap)
            except subprocess.TimeoutExpired:
                process.kill()
                record.update(status='verification_timeout', verification_exit_code=process.wait())
        record['verification_seconds'] = round(time.monotonic()-started, 4)
        record['certificate_sha256'] = digest(cert)
        record['certificate_bytes'] = cert.stat().st_size
        if record['verification_exit_code'] == 0:
            verified = json.loads((output/(name+'-verification.json')).read_text())
            expected_orders = {str(n): count} if source is None else {'5': 1, '10': 1}
            if verified != dict(verified=count, orders=expected_orders) or summary['status'] != 'complete':
                raise ValueError('verification count mismatch')
            record.update(status='complete', graphs=count)
        save()
        print(name, record['status'], record.get('graphs'), record['search_seconds'],
              record['verification_seconds'], flush=True)
        if record['status'] == 'complete' and (source is not None or n == 6):
            shutil.copyfile(cert, output/(name+'.cert'))
        return record['status'] == 'complete'

    petersen = json.loads(Path('counterexamples/petersen.json').read_text())
    examples = raw/'equality.g6'
    examples.write_text(encode(5, [(v, (v+1) % 5) for v in range(5)])+'\n'+
                        encode(petersen['n'], petersen['edges'])+'\n')
    if not case(None, 20, 20, examples):
        return manifest
    for n in range(2, max_order+1):
        cap = 20 if n <= 10 else 120
        if not case(n, cap, cap):
            return manifest
        if n == 6:
            manifest['small_catalogue'] = catalogue(output/'n6.cert')
            save()
    return manifest


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    parser.add_argument('--max-order', type=int, choices=[12, 13, 14], default=12)
    args = parser.parse_args()
    run(args.output, args.max_order)
