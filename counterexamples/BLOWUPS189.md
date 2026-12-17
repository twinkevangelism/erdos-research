# WOWII 189: a complete twin-class family

**Completed finite-family computation: no counterexample.** The
[planned search](PLAN_189_BLOWUPS.md) covered 3,311,616 descriptions of
connected 12-vertex graphs. Exactly 613,338 descriptions satisfied the
even-distance hypothesis; all had a Hamiltonian path. Descriptions can
represent the same graph. This does not settle order 12 or the conjecture.

The family contains every connected 12-vertex graph admitting a partition
into at most six twin classes, as defined below. Thus any order-12
counterexample outside this computational exclusion needs at least seven
such classes. The full claim depends on the C++ search and written coverage
argument. It has no Lean proof or independent human review; no novelty
or priority claim is made.

## Exact family and coverage

A class is either a clique or an independent set, and every vertex in it
has the same neighbors outside the class. Each pair of classes has either
all cross edges or none. Search all connected six-vertex quotient graphs,
all positive class sizes totaling 12, and both interior types per class.

| Parameter | Complete domain |
| --- | --- |
| Quotients up to permutation | 112 |
| Connected labelled quotients covered | 26,704 of the 32,768 possible edge masks |
| Positive size vectors | 462 |
| Interior-type masks | 64, including duplicate descriptions for singleton classes |
| Descriptions tested | 112 × 462 × 64 = **3,311,616** |
| Satisfy the hypothesis | **613,338**, all traceable |

The quotient generator forms complete permutation orbits directly, without
an external catalogue. Permuting a quotient simply permutes sizes and
interior types, all of which are enumerated. If a graph has fewer than six
classes, split a class of size at least two until there are six; there
are 12 vertices, so this is always possible. Splitting preserves the
required uniform adjacencies. A connected expanded graph has a connected
quotient. These observations establish coverage of the stated family.

## Exact compressed tests

Write s_i for a class size. A vertex in class i has degree
Σ_{j adjacent to i} s_j, plus s_i−1 when its class is a clique.
Distances between different classes equal their quotient distances.
The even-distance count is therefore

1 + Σ_{j ≠ i, quotient distance even} s_j

plus s_i−1 for an independent class. An independent class has a neighbor
because the quotient is connected, so its other vertices are at distance
two. A clique's other vertices are at odd distance one. Degree ranking
uses vertex multiplicity, including singleton classes.

For Hamiltonian paths, a state records how many vertices have been used
from each class and the last class. A transition either follows a quotient
edge or remains inside a clique class. Every expanded path projects to
such a sequence, and any accepted sequence lifts to distinct vertices.
The endpoint DP has at most 3^6 = 729 states for these size vectors.
No theorem from the literature, nor any induced-tree restriction from 199,
was used to discard assignments.

## Reproduce and assess the evidence

Python 3.11+ and a C++20 compiler are sufficient; no SAT package is needed.

```bash
python3 -B counterexamples/run_blowups189.py counterexamples/runs/blowups189-replay
python3 -BOO counterexamples/check_blowups189.py counterexamples/runs/blowups189-replay/full.jsonl
python3 -BOO counterexamples/test_blowups189.py
```

Use a fresh output directory. The runner records exact compiler flags,
versions, hashes, commands, budgets, times and exit codes in its
[manifest](evidence/blowups189/manifest.json). The four-quotient benchmark
and full search have separate 20- and 120-second caps. The saved
[full log](evidence/blowups189/full.jsonl) has every quotient, completed
quotient counter, 128 deterministic samples and the final summary.
The final recorded run took 0.1642 seconds for controls, 0.0644 seconds
for the benchmark and 3.0212 seconds for the full domain, excluding build
and subsequent Python checks. Every process exited zero.

The C++ controls compare the compressed formulas and DP with explicit
eight-vertex graphs on all 21,280 descriptions from connected labelled
four-vertex quotients, plus K(5,7) and K(6,6). The separate Python checker
verifies that the quotient orbits are disjoint and cover **every** connected
labelled six-vertex graph. It checks 128 expanded 12-vertex samples using
Floyd–Warshall distances and the existing full-vertex endpoint DP: nine
samples satisfy the hypothesis and 48 are nontraceable near misses.
Mutation tests reject an incomplete ledger, an overlapping quotient orbit
and an altered path decision; provenance checks compare source hashes.

These independent checks cover the entire quotient catalogue and selected
expanded graphs. They do **not** independently replay all 3,311,616 path
decisions or provide a proof certificate for every assignment.

## Literature and next target

The [pinned upstream statement](https://github.com/google-deepmind/formal-conjectures/blob/bf1c2a2837816e9ce21058a6ff0b849346152483/FormalConjectures/WrittenOnTheWallII/GraphConjecture189.lean)
still marks the main question open. The source includes the vertex itself
in even-distance counts and uses the second-smallest degree with
multiplicity. [Easwar–Johari, Theorem B](https://arxiv.org/html/2609.11719v1)
and the upstream solved variants supply useful restrictions; this search
does not claim to extend those general theorems.

The bounded 189 and 199 searches found no counterexample or new mechanism.
At this checkpoint the next target was WOWII 133; its
[completed check through order 14](C4FREE133.md) now calls for a shortlist
refresh. Preserve the earlier checkpoints and follow [CURRENT.md](../CURRENT.md).
Expanding this blow-up family is optional future work.
