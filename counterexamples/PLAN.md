# Independent-set search plan · issue 19

Primary target [WOWII 199](https://github.com/google-deepmind/formal-conjectures/blob/8d74a57aadafa82413b97f04af34c2b363427eef/FormalConjectures/WrittenOnTheWallII/GraphConjecture199.lean).
A connected graph with connectivity k and no Hamiltonian path must have an
independent set of size k+2 by the Chvátal–Erdős theorem applied after adding
a universal vertex. Mark such a set I. Its complement has at least k vertices
since each column of the cross-incidence matrix has at least k neighbors.
At order 12 this leaves k ≤ 5. Test k = 3, 4, 5. For k ≤ 2 the hypothesis
forces largest induced tree order ≤ 4, covered by the [prior report](https://github.com/google-deepmind/formal-conjectures/issues/8744).

Generate all rows of neighbors in I in decreasing mask order with repetition.
A row covering I gives a forbidden star. Reject columns that cannot reach
degree k. Use permutations of I to retain lexicographically maximal sorted
row sequences. For pairs of rows the symmetric difference gives independent
leaves at their ends. An edge between the rows permits at most k such leaves.
A nonedge with a common neighbor permits at most k−1 using that neighbor as
an intermediate vertex. Enumerate every admissible internal edge choice.
Reject induced trees on k+3 vertices as soon as all their vertices have
been introduced. Use exact vertex cuts and a Hamiltonian path test on survivors.
Save any candidate before further processing and check with screen.py.

Use a one-thread C++20 bitset search and no random seed. Benchmark k=5 first,
then k=4 and k=3 with a five-minute timeout each. Validate symmetry on small
domains against direct generation, include examples on both sides of the
tree threshold, and separate previous coverage from any new computational
result. Only claim completed parameters with successful exit and matching logs.

Optimization after the first timing run: before filling the remaining
internal edges, look for an explicit spanning path in the current graph
with every cross edge present. A found path survives all completions.
Exhausting this shortcut's visit budget does not remove any graph.
Check against the version without the shortcut on small orders. For an
independent completeness test, count the admissible incidence matrix
orbits by Burnside's lemma, without using the recursive prefix test.

Include k=1 and k=2 as controls against the reported prior computation.
Apply the same method to all five connectivities. Require integer orbit
counts from an independent Burnside calculation in each case.
