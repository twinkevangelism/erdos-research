"""Audit a dedicated Lean 4.33.1 stdout log against an independent inventory."""

import argparse
from collections import Counter
import re
from pathlib import Path

ALLOWED = {"propext", "Classical.choice", "Quot.sound"}
EXTERNAL = {
    "solution": {"Erdos151.cliqueTransversal_partial"},
    "adapter": {
        "Erdos151Order41Audit.H41_eq_ten",
        "Erdos151Order41Audit.order41_cliqueFreeFour",
        "Erdos151Order41Audit.order41_from_high_clique_exclusions",
    },
}

# Consume complete records, including wrapped lists. No searching past
# unrecognized messages, partial matches, or trailing text on the same line.
REPORT = re.compile(
    r"'(?P<name>[^'\n]+)' (?:does not depend on any axioms|"
    r"depends on axioms:[ \t\n]*\[(?P<deps>[^\[\]]*)\])[ \t]*(?:\n|\Z)"
)


def inventory(scope):
    if scope in EXTERNAL:
        return EXTERNAL[scope]
    # The independent manifest covers every problem imported by Verify.lean.
    # Do not let removal of a #print command silently shrink the audit.
    path = Path(__file__).with_name("root_axioms.txt")
    names = path.read_text(encoding="utf-8").splitlines()
    counts = Counter(name.partition(".")[0] for name in names)
    expected = {"Erdos137": 1, "Erdos151": 89, "Erdos272": 19,
                "Erdos864": 20, "Erdos963": 2, "Erdos1206": 23}
    if counts != expected or len(set(names)) != len(names):
        raise ValueError(f"invalid root inventory: {counts}, expected unique entries {expected}")
    return set(names)


def audit(log, expected):
    seen = set()
    pos = 0
    while pos < len(log):
        if log[pos] in " \t\n":
            pos += 1
            continue
        match = REPORT.match(log, pos)
        if not match:
            line = log.count("\n", 0, pos) + 1
            raise ValueError(f"malformed report at line {line}")
        name, deps = match.groups()
        if name not in expected:
            raise ValueError(f"unexpected report for {name}")
        if name in seen:
            raise ValueError(f"duplicate report for {name}")
        seen.add(name)
        if deps is not None:
            values = [value.strip(" \t\n") for value in deps.split(",")]
            if "" in values or len(set(values)) != len(values):
                raise ValueError(f"malformed axiom list for {name}")
            forbidden = set(values) - ALLOWED
            if forbidden:
                raise ValueError(f"forbidden axioms for {name}: {sorted(forbidden)}")
        pos = match.end()
    missing = sorted(expected - seen)
    if missing:
        raise ValueError(f"missing reports ({len(missing)}), first missing: {missing[0]}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scope", choices=("root", *EXTERNAL))
    parser.add_argument("log", type=Path)
    args = parser.parse_args()
    try:
        expected = inventory(args.scope)
        audit(args.log.read_text(encoding="utf-8"), expected)
    except (OSError, ValueError) as error:
        parser.exit(1, f"{args.scope} axiom audit failed: {error}\n")
    if args.scope == "root":
        count = sum(name.startswith("Erdos151.") for name in expected)
        print(f"Audited {len(expected)} root declarations, including {count} for #151")
    else:
        print(f"Palomar {args.scope} axiom reports checked: {len(expected)}")


if __name__ == "__main__":
    main()
