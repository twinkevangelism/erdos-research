"""Independent exhaustive check of test-score.cs on the same 22 points.

Bits surviving k-1 intersections with shifted copies are precisely the
starts of k-term progressions of that step. Count every length, including
non-maximal progressions. This checks the finite domain only.
"""

N = 22


def scores(mask):
    m = mask.bit_count()
    counts = [0] * 10
    for step in range(1, (N - 1) // 2 + 1):
        starts = mask & (mask >> step)
        for k in range(3, 10):
            starts &= mask >> ((k - 1) * step)
            if not starts:
                break
            if k == 9:
                return None
            counts[k] += starts.bit_count()
    ap = m <= 2 or (m <= 8 and counts[m] == 1)
    q = (m - 1) * (m - 2) // 2 - counts[3] - counts[4] - counts[6]
    run, q8 = q + counts[8], q + counts[7] - counts[8]
    valid = (run == -(m == 7) and q8 == 0) if ap else min(run, q8) > 0
    if not valid:
        raise ValueError((mask, counts, run, q8))
    return ap, counts[8] > 0, counts[7] > 0 and counts[8] == 0


def main():
    total = aps = eights = sevens = 0
    for mask in range(1, 1 << N):
        result = scores(mask)
        if result is None:
            continue
        ap, eight, seven = result
        total += 1
        aps += ap
        eights += eight
        sevens += seven
    print(f"n={N} no9={total} with8={eights} with7no8={sevens} AP={aps}")
    if total != 4_106_771:
        raise ValueError("unexpected coverage")


if __name__ == "__main__":
    main()
