"""Cross-check this branch's explicitly named declarations against an importing Lean log.

This is a manifest check for the two files' simple namespace/command layout.
The proof check itself is Lean's. Run only on a successful Lean invocation.
"""
import argparse
from collections import Counter
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
ALLOWED = {'propext', 'Classical.choice', 'Quot.sound'}


def names():
    declarations = []
    for stem in ('Graph', 'Structural'):
        stack = []
        source = (HERE / (stem + '.lean')).read_text()
        if re.search(r'\b(sorry|admit|axiom|unsafe|opaque|native_decide)\b', source):
            raise ValueError(f'forbidden dependency or placeholder in {stem}')
        for line in source.splitlines():
            tokens = line.strip().split()
            if not tokens:
                continue
            if tokens[0] == 'namespace':
                stack.append(tokens[1])
            elif tokens[0] == 'end':
                if stack.pop() != tokens[1]:
                    raise ValueError(f'unbalanced namespace in {stem}')
            elif tokens[0] in ('def', 'theorem', 'lemma', 'abbrev'):
                declarations.append('.'.join([*stack, tokens[1]]))
        if stack:
            raise ValueError(f'unclosed namespace in {stem}')
    commands = re.findall(r'^#print axioms (Erdos272\.\S+)$',
                          (HERE.parent / 'Verify.lean').read_text(), re.M)
    if not declarations or len(set(declarations)) != len(declarations):
        raise ValueError('empty or repeated declaration')
    if Counter(commands) != Counter(declarations):
        raise ValueError(f'Verify.lean and declarations differ: {commands} vs {declarations}')
    return declarations


def audit(log):
    expected = names()
    if 'error:' in log:
        raise ValueError('Lean reported an error')
    seen = []
    for name, body in re.findall(
            r"^'(Erdos272\.[^']+)' (?:depends on axioms:\s*\[([^\]]*)\]|does not depend on any axioms)\s*$",
            log, re.M):
        dependencies = {item.strip() for item in body.split(',')} if body else set()
        if dependencies - ALLOWED:
            raise ValueError((name, dependencies - ALLOWED))
        seen.append(name)
    if Counter(expected) != Counter(seen):
        raise ValueError(f'axiom log and declarations differ: {seen} vs {expected}')
    print(f'Checked all {len(seen)} named declarations, including nested names.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('log', type=Path)
    audit(parser.parse_args().log.read_text())
