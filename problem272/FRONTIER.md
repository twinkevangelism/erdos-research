# Further work on Erdős #272

**The unrestricted formula is still open in this work.** This is a set of
proofs and computations for review. No priority claim is intended. See
[the overview](FOLLOWUP.md) and [prior work](SOURCES.md) for the earlier
results, including independent reports of unrestricted values through
15 and equality for sufficiently large orders.

Throughout, two **different** members must intersect in a nonempty
arithmetic progression (AP). Singletons and pairs count as APs.
Nonstarred means the total intersection is empty. The two targets are

$$
H(n)=1+\binom n2,\qquad
B(n)=H(n)+\left\lfloor\frac{n-1}{4}\right\rfloor.
$$

The first is the proposed nonstarred maximum for $n\ge3$. The second
is the proposed unrestricted maximum and the [known starred maximum](STAR.md).
A result for a restricted family does not give the general upper bound.

## Where to start

| Result for review | Exact scope |
| --- | --- |
| [Sharp pair bound](pair-degree.md) | For any two fixed points on an integer support of size $n$, at most $n-2$ non-AP members contain both. A matching assigns each one a distinct additional point in it. The ordered-transversal corollary gives a sufficient condition for $H(n)$. |
| [Straddling progressions](STRADDLING.md) | For every $n\ge3$, a nonstarred family has size at most $H(n)$ if every member avoiding some $c$ is an AP crossing $c$. The members containing $c$ may be arbitrary. |
| [Bounded intersections](codegree-quadratic.md) | For integer $L\ge8$ and $n\ge8L^2$, the maximum with intersections of length at most $L$ is $B(n)$. Nonstarred families satisfy the stronger upper bound $H(n)$. The [companion proof](codegree-cubic.md) supplies the fixed-pair argument and single-avoider case. |
| [Large non-AP members](large-nonap.md) | Without an intersection cap, the proportion of members of size at least $R$ that are non-APs, measured against $n^2$, tends to zero as $R$ grows and $n$ tends to infinity. The note gives an explicit bound. |
| [Second 15-point exclusion](residual/README.md) | A nonstarred family on 15 points of size at least 107 must avoid nine-term AP members if all members have size at most nine. The [first exclusion](order15/README.md) already rules out a member of size at least ten. |

In particular a remaining counterexample to **the stronger 15-point
bound** can have nine-element members, but none can be an AP. No member
can even contain a nine-term AP. The second note gives the additional
requirement of a seven-term AP with witnesses for both endpoint trims.
The search targets 107. It says nothing against the known common-point
construction of size 109.

## Other approaches and their limits

* [Common lattice step](LATTICE.md) extends the [interval argument](INTERVAL.md)
  when the avoiders have a common point and their nonsingleton pairwise
  intersections all have one step. [Large avoiders](NEAR.md) suffice
  when each misses at most a third of the ground set.
  [Omission inequalities](OMISSIONS.md) give necessary conditions at
  every centre of a counterexample to $H(n)$.
* [Two-point transversals](TWO_ROOTS.md) treat two exclusive layers
  that become linear after bounded deletions. The theorem does not
  apply to every transversal of size two.
* [Long intervals](LONG.md), [sparse traces](LAYERS.md) and
  [covering pairs](COVER.md) record three different reductions. The
  covering-pair statement assumes a least counterexample.
* The [score inequality](score-extension.md) and
  [nine-term extension](score-nine.md) develop the incidence-matrix
  argument. The remaining unmatched columns matter.
  [A circuit obstruction](circuit-obstruction.md) shows why simply
  counting missing pairs cannot finish that argument.

## Reproduction and status

From this directory, run the following in addition to the commands in
[the original overview](FOLLOWUP.md). The C++ arithmetic check needs
GCC with 128-bit integer intermediates. The second certificate needs
Python 3.10+ and a C++20 compiler. See its README for a quick check.

~~~sh
g++ -std=c++20 -Wall -Wextra -D_GLIBCXX_ASSERTIONS -O2 straddling.cpp -o straddling
./straddling
python3 -OB check_pair_degree.py
python3 -OB check_lattice.py
python3 -OB check_omissions.py
python3 -OB check_cover.py
python3 -OB residual/verify.py --regenerate
node check-rank.cjs
python3 -OB check_score.py
~~~

[The independent Python test](check_score.py) counts progression starts by intersecting shifted bit masks. It checks all 4,106,771 eligible sets at order 22. The original finite score test runs in a fresh PowerShell 7 session
with a modern .NET runtime.

~~~powershell
Add-Type -Path (Resolve-Path ./test-score.cs)
[TestScore]::Check(22)
~~~

The matching test checked all 313,353 nonempty families of non-AP
sets with a marked common pair on the intervals of orders 3 through 9. The arithmetic checks passed, including 279,541 explicit shortest-avoider
cases, 91,518 lattice cases, 25,439 omission rectangles and 89,393
covering-pair cases. The new search replayed 4,045,768 nodes. Regeneration
matched the entire decompressed stream. The C# score test checked
4,106,771 sets on 22 points without a nine-term AP. The JavaScript test
uses samples and serves as a regression check only.

The proofs here have not been formalized in Lean. The [existing Lean
check](deletion/DELETION.md#lean-check-and-its-scope) covers the earlier
construction and a conditional counting statement. These research notes
and finite computations require mathematical review.
