"""Check that the separately replayed evidence covers every marked-K4 profile."""

from collections import defaultdict
import json
from pathlib import Path

from profile_screen import parameters
from residual_count import arithmetic


ROOT = Path(__file__).resolve().parent


def records(name):
    result = {}
    for line in (ROOT / name).read_text().splitlines():
        record = json.loads(line)
        key = tuple(record["profile"])
        assert key not in result
        result[key] = record["cases"]
    return result


def advance(remaining, cases, excluded):
    assert remaining.keys() == cases.keys()
    next_scope = {}
    for profile, counts in remaining.items():
        assert counts == [case["edges"] for case in cases[profile]]
        pending = [case["edges"] for case in cases[profile] if not excluded(case)]
        if pending:
            next_scope[profile] = pending
    return next_scope


def main():
    census = json.loads((ROOT / "profile_census.json").read_text())
    all_profiles = {tuple(p) for p in census["profiles"]}
    screened = {tuple(p) for p in census["anchor_screen_survivors"]}
    assert len(all_profiles) == 92 and len(screened) == 90 and screened <= all_profiles
    early = defaultdict(set)
    for row in json.loads((ROOT / "profile_weighted_certificate.json").read_text()):
        early[tuple(row["profile"])].update(item["edges"] for item in row["proved"])
    for line in (ROOT / "profile_support_certificate.jsonl").read_text().splitlines():
        row = json.loads(line)
        early[tuple(row["profile"])].add(row["edges"])
    remaining = {}
    for profile in screened:
        pending = sorted(set(arithmetic(profile)[1]) - early[profile])
        if pending:
            remaining[profile] = pending
    assert len(remaining) == 17
    remaining = advance(remaining, records("shared_residual_certificates.jsonl"),
                        lambda c: c["proof"] is not None)
    assert len(remaining) == 13
    pure13 = (6, 6, 0, 6, 0, 0, 0, 6, 0, 0, 0, 0, 0, 0)
    assert remaining.pop(pure13) == list(range(8, 19))
    remaining = advance(remaining, records("profile_wedge_certificates.jsonl"),
                        lambda c: c["weights"] is not None or c["pure_budgets"] == [])
    assert len(remaining) == 10
    catalogue_cases = {p: e for p, e in remaining.items() if not any(parameters(p)[3:])}
    assert catalogue_cases == {
        (5, 6, 0, 6, 0, 0, 0, 6, 0, 0, 0, 0, 0, 0): [21],
        (5, 5, 0, 5, 0, 0, 0, 6, 0, 0, 0, 0, 0, 0): [33, 34],
    }
    for profile in catalogue_cases:
        del remaining[profile]
    remaining = advance(remaining, records("profile_exclusive_certificates.jsonl"),
                        lambda c: c["weights"] is not None)
    assert len(remaining) == 4
    remaining = advance(remaining, records("profile_shared_slot_certificates.jsonl"),
                        lambda c: c["weights"] is not None)
    assert not remaining
    print("Coverage chain: 92 → 90 → 17 → 13 → 12 → 10 → 8 → 4 → 0")


if __name__ == "__main__":
    main()
