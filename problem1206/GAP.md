# The first gap at start 12

Let $a(m)$ be the largest size of a subset of $[m]=\{1,\ldots,m\}$
whose unordered pairs, with repetition, have distinct sums of cubes.
Write $B(N)=\min_{12\le m\le N}a(m)/m$. Every admissible set restricts
to an admissible set, so $D(12,N)\le B(N)$. Here is a small certificate
for the first strict inequality.

## The collision list through 51

For each row $(a,b,c,d)$, the sum is $a^3+d^3=b^3+c^3$.
A feasible set must omit some root from each row.

| Row | Roots | Sum |
| ---: | --- | ---: |
| 1 | 1, 9, 10, 12 | 1729 |
| 2 | 2, 9, 15, 16 | 4104 |
| 3 | 2, 18, 20, 24 | 13832 |
| 4 | 10, 19, 24, 27 | 20683 |
| 5 | 4, 18, 30, 32 | 32832 |
| 6 | 2, 15, 33, 34 | 39312 |
| 7 | 9, 16, 33, 34 | 40033 |
| 8 | 3, 27, 30, 36 | 46683 |
| 9 | 17, 26, 36, 39 | 64232 |
| 10 | 12, 31, 33, 40 | 65728 |
| 11 | 4, 36, 40, 48 | 110656 |
| 12 | 6, 27, 45, 48 | 110808 |
| 13 | 12, 38, 43, 51 | 134379 |

Only the displayed equalities are needed for the upper bounds. The
complete enumeration of $51\cdot52/2=1326$ pairs and direct checks of
the witnesses are in `Controls.test_short_gap_argument` in
[test_checker.py](test_checker.py). The test includes $a=b$ in the
enumeration. No theorem about arithmetic progressions of cubes is used.

## Why no earlier gap occurs

The table gives one set at each right endpoint, specified by its omitted
roots. Restrict it for any shorter endpoint in the row.

| $N$ | Omitted at the right endpoint | $D(12,N)=B(N)$ |
| --- | --- | ---: |
| 12–31 | 9, 24 | $11/12$ |
| 32–33 | 9, 24, 32 | $29/32$ |
| 34–38 | 9, 24, 30, 34 | $15/17$ |
| 39–50 | 9, 24, 30, 33, 39, 48 | $34/39$ |

For the lower bounds, check the rows whose largest entry is in range.
The minimum ratio occurs at 12 or at an omission, since appending a
present root cannot lower a prefix ratio. For the matching upper bounds
on $B$, it suffices to check 12, 32, 34 and 39 separately.

* At 12 use $1^3+12^3=9^3+10^3=1729$.
* At 32 the first five rows each need an omission, and each root lies in
  at most two of them. At least three omissions are needed.
* At 34 rows 2, 6, 7 have empty common intersection. They need at least
  two omissions in $T=\{2,9,15,16,33,34\}$. Rows 4 and 5 are disjoint
  from $T$ and each other, so at least four omissions are needed.
* At 39 row 9 is disjoint from those three groups, requiring a fifth.

## At 51 just two cutoffs already conflict

At 51 the separate problem permits deleting $9,18,27,33,36,51$.
Thus $a(51)/51\ge45/51>34/39$ and $B(51)=34/39$.
The simultaneous problem can delete $9,24,30,33,39,48,51$, giving
a minimum of $44/51$.

Suppose a set beats $44/51$ at **both 36 and 51**. It must omit at most
four roots by 36 and at most six by 51. The argument at 34 forces
exactly two omissions in $T$ and one each in rows 4 and 5. All four
are spent. In particular $1,6,12,17,20,26,31,36$ are present.

Row 9 now forces the omission of 39. Row 13 requires one of $38,43,51$.
No omissions remain outside those six. Therefore $40,45,48$ are present.
Rows 10, 11 and 12 respectively force the omissions of $33,4,27$.
This leaves $18,24$ present and row 3 forces 2. Now the two omissions
in $T$ are $2,33$, and $10$ is present because row 4 spent its omission
on 27. All of row 1 is present, a contradiction.

In particular even if we drop every test except 36 and 51, the optimum
is still $44/51$. The first gap is $34/39-44/51=2/221$. The gap vanishes
again at 60. See [the alternative weighted argument](runs/solver-notes.md)
and [the full table](results.csv).
