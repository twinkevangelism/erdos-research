"""Count first-member cases for follow-up work. Does not search a single clique."""
from check_short import check

for n, expected, zeros, non_aps in [(15, (49, 30, 15, 12), 235, 30820),
                                     (16, (56, 35, 18, 14), 269, 61427)]:
    check(n, expected, zeros, non_aps)
    sevens = [sum(1 << (i+j*d) for j in range(7))
              for d in range(1, n) for i in range(n-6*d)]
    masks = {a for a in range(1, 1 << n) if any(a & q == q for q in sevens)}
    if len(masks) + zeros + non_aps != (1 << n)-1:
        raise ValueError('inconsistent partition')
    fixed = sum(m == int(f'{m:0{n}b}'[::-1], 2) for m in masks)
    print(f'n={n} anchors={len(masks)} fixed={fixed} '
          f'representatives={(len(masks)+fixed)//2} searched=0')
