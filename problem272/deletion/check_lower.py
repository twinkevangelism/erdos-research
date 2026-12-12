"""Verify the standalone Lean check against a prepared erdos-research checkout."""
from pathlib import Path
import os
import re
import subprocess
import sys
import tempfile

here = Path(__file__).resolve().parent
repo = Path(sys.argv[1]).resolve() if len(sys.argv)>1 else here.parents[1]
pin = 'f606af160664c5a10952e9a957b100a1cd45bbeb'
formal = repo/'.lake/packages/formal_conjectures'
if not formal.is_dir():
    sys.exit('Pass the path to a prepared erdos-research checkout with Lake dependencies.')
if subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=formal, text=True).strip() != pin:
    sys.exit('Unexpected Formal Conjectures revision')

def predicate(p):
    t = p.read_text(encoding='utf-8')
    return t[t.index('def IsArithInterSet'):].split('\n\n')[0]

if predicate(here/'Lower.lean') != predicate(formal/'FormalConjectures/ErdosProblems/272.lean'):
    sys.exit('The two predicate definitions do not agree')
print('Pinned predicate matches', flush=True)
with tempfile.TemporaryDirectory() as tmp:
    env = os.environ.copy()
    env['LEAN_PATH'] = tmp + (os.pathsep + env['LEAN_PATH'] if env.get('LEAN_PATH') else '')
    cmd = ['lake','env','lean','-j1','-DautoImplicit=false','-DrelaxedAutoImplicit=false','-R',str(here)]
    subprocess.run(cmd+['-o',str(Path(tmp)/'Lower.olean'),str(here/'Lower.lean')],
                   env=env,cwd=repo,check=True)
    s = subprocess.check_output(cmd+[str(here/'AuditLower.lean')],env=env,cwd=repo,
                                encoding='utf-8',errors='replace')
    print(s)
    names = { 'Erdos272.Deletion.' + x for x in
              ['IsArithInterSet','isAP_of_card_le_two','exists_complement_family','many_defective_traces'] }
    results = re.findall(r"'([^'\n]+)' depends on axioms:\s*\[([^\]]*)\]", s)
    if {r[0] for r in results} != names or len(results)!=4:
        sys.exit('Incomplete declaration audit')
    for decl, dependencies in results:
        if set(map(str.strip, dependencies.split(','))) - {'propext','Quot.sound','Classical.choice'}:
            sys.exit('Unexpected axiom in '+decl)
    print('All four declarations passed the axiom audit.')
