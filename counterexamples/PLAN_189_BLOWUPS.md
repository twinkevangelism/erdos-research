# WOWII 189: mixed twin-class blow-ups

Issue 19. Continue the ranked queue: 189 first, checkpointed 199 second,
133 third. The exact target is a connected simple 12-vertex graph without
a Hamiltonian path, for which every even-distance set (including its
source) has size at most one plus the second-smallest degree, with
multiplicity. The [checked upstream statement](https://github.com/google-deepmind/formal-conjectures/blob/bf1c2a2837816e9ce21058a6ff0b849346152483/FormalConjectures/WrittenOnTheWallII/GraphConjecture189.lean)
still marks the main question open.

[Easwar–Johari, Theorem B](https://arxiv.org/html/2609.11719v1) proves
traceability under the hypothesis if diameter is at most two, the graph
has a cut vertex, or the order is at most twice the second-smallest
degree plus three (combining its cases). Thus a 12-vertex counterexample
must be 2-connected, have diameter at least three and second-smallest
degree at most four. Use this as guidance, not as a computational prune.

## Complete finite domain

Generate all connected six-vertex quotient graphs up to permutation.
Construct their orbits directly from all 2^15 labelled edge masks and
all 720 vertex permutations; no external graph catalogue is needed.
Independently verify that their disjoint orbits cover every connected
labelled quotient.

For each quotient, enumerate all six positive class sizes summing to 12
(462 compositions), and every choice of clique or independent interior
for each class (64 masks). Put all cross edges between adjacent quotient
classes and none otherwise. Include duplicate descriptions when a class
is a singleton; count assignments, not distinct expanded graphs.
The expected quotient count is 112, hence 3,311,616 assignments.

This includes every connected 12-vertex graph that admits a partition
into at most six twin classes. A class is a clique or independent set
whose vertices have identical external neighborhoods. Split classes if
necessary to obtain exactly six positive classes. This family is not all
12-vertex graphs and is not claimed disjoint from earlier experiments.

Compute degrees and even-distance counts exactly on the weighted
quotient. On assignments passing the hypothesis, test Hamiltonian paths
using a mixed-radix endpoint DP recording the number of vertices used
from each class and the class of the last vertex. Cross-class transitions
follow quotient edges; repeated-class transitions require a clique.
Every feasible class sequence lifts to distinct vertices, and every
expanded Hamiltonian path projects to such a sequence. At most 729 states
are needed. Do not apply the induced-tree pruning for 199.

## Controls, budget and artifacts

Before the full run, compare these formulas and the compressed path DP
against explicit expanded-graph BFS and endpoint DP on all 21,280
assignments from connected labelled four-vertex quotients, positive
class sizes totaling eight and all 16 interior masks. Check K(5,7) as
a nontraceable negative control and K(6,6) as a positive control.
Independently check sampled 12-vertex assignments with Python BFS and
the existing definition-level endpoint DP, including both sides of the
hypothesis. Archive the complete quotient list and deterministic samples.

Use one C++20 worker, no random seed, the existing warning/error flags,
and a four-quotient benchmark capped at 20 seconds. Scale to the full
domain only if the benchmark fits; cap that run at 120 seconds.
Save exact commands, compiler, source hashes, timings, exit codes and
completed-quotient counters. A timeout is partial, not an exclusion.
Save any potential witness immediately and prioritize independent
definition-level validation before making a disproof claim.

The expected artifact is a reusable search, reproducible finite-family
ledger, independent orbit-coverage check and bounded sample validation.
These checks do not constitute an independent replay of every searched
assignment or a Lean proof. Preserve prior evidence and collaborator work.
