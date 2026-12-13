# Parity-Split Reduction and Exact Finite Bound for Erdős Problem 963

The maximum size of a subset of $[1,B]$ containing no dissociated
six-set is **24 for every $27\le B\le72$**. The same 24-set works
throughout. Two exhaustive C++20 computations exclude size 25 at 72.
The [direct witness check](check_witness.py) covers the lower bound.
Lean verifies the parity reduction. The unrestricted
[Erdős problem #963](https://www.erdosproblems.com/963) remains open
in this project.

## Completed 72-window extension

| Evidence | Result |
| --- | --- |
| [Search and replay](WINDOW72.md) | All 3,301 even candidates tested across three necessary parity splits. [Full log](parity72.log). |
| [Independent audit](AUDIT72.md) | Same even candidate counts using different enumeration and pruning. No valid completion among the 171 candidates passing the odd-pair test. [Full log](audit72.log). |
| [Witness and boundary tests](test_witness.py) | Five deterministic tests cover both sides of the 64-bit boundary, sign changes and pruning controls. |

For [issue 2](https://github.com/twinkevangelism/erdos-research/issues/2),
both initial pilots were interrupted. The completed reruns at 64 and 72
supersede them. To reproduce the extension use the commands in **both**
[the search](WINDOW72.md#reproduction-from-the-repository-root) and
[the audit](AUDIT72.md#independent-enumeration-and-result). The original
64-window checks below remain available for regression testing.

## Mathematical Criterion & Parity Reduction

A finite set $S$ is **dissociated** (`AddDissociated` in Mathlib) if all $2^{|S|}$ subset sums of $S$ are distinct (equivalently, $\sum_{x \in S} \varepsilon_x x = 0$ with $\varepsilon_x \in \{-1, 0, 1\}$ implies $\varepsilon_x = 0$ for all $x$).

1. **Normalization by $2$-adic valuation:** For any nonempty set $A \subseteq \mathbb{N}^+$, dividing every element by the largest common power of $2$ preserves all linear relations among subset sums and ensures $A$ contains at least one odd element $u$.
2. **Parity-Split Lemma:** If $A \subseteq \mathbb{N}$ contains an odd element $u$ and avoids dissociated $(k+1)$-subsets, then its even elements $A_{\text{even}} = \{x \in A : 2 \mid x\}$ cannot contain a dissociated $k$-subset $D$. If $D \subseteq A_{\text{even}}$ were dissociated, then $\sum_{d \in D} \varepsilon_d d \pm u$ could never equal $0$ (since every sum of even integers is even while $u$ is odd), making $D \cup \{u\}$ a dissociated $(k+1)$-subset of $A$.
3. **Signed-Span Pair Constraints:** In both $[1,64]$ and $[1,72]$, individual parity sweeps exclude $14$ even values without a dissociated $5$-set and $15$ odd values without a dissociated $6$-set, restricting any candidate $25$-set to $11$, $12$, or $13$ even elements. For every dissociated $4$-set $D \subseteq A_{\text{even}}$, any two odd elements $x, y \in A_{\text{odd}}$ must satisfy $x + y \in \text{Span}_{\{-1,0,1\}}(D)$ or $|x - y| \in \text{Span}_{\{-1,0,1\}}(D)$, otherwise $D \cup \{x, y\}$ forms a dissociated $6$-set.

## Lean 4 Formalization

[Parity.lean](Parity.lean) proves `Erdos963.addDissociated_insert_odd` and
`Erdos963.no_dissociated_subset_filter_even`. The [root audit](../Verify.lean)
checks both declarations. They depend only on permitted standard axioms.
The archived open statements retain their upstream placeholders.
Run `bash verify.sh` from the repository root for the combined checks.

## Original 64-window experiments

| Computation | Method | Verdict |
| :--- | :--- | :--- |
| `search.cpp` (12-minute sweep) | Multi-threaded heuristic & local search ($\approx 2.8\text{M}$ iterations) | Best found $24$ $\{1, \dots, 21, 24, 25, 27\}$ |
| `parity.cpp` (exact branch-and-bound) | Even-part enumeration + signed-span conflict graph coloring + subset-sum oracle | $0$ valid $25$-sets in $[1, 64]$ |
| `audit.cpp` (independent enumeration) | Cross-check enumeration of $[1, 64]$ parity splits | Confirms exact upper bound $24 < 32$ |

## Reproduce the original 64-window result

Run from the repository root with Python 3 and a C++20 compiler.

```bash
python3 -BOO problem963/check_witness.py
python3 -BOO problem963/test_worker_status.py --full
```

The first command enumerates all 64 subset sums of each of the 134,596
six-subsets of $\{1,\dots,21,24,25,27\}$. The second compiles both exact
searches in a temporary directory, tests worker failure handling and compares
the completed runs with [parity-tight.log](parity-tight.log) and [audit.log](audit.log).
An interrupted run provides no exclusion.

## Optional exploratory sweep

```bash
cd problem963
g++ -std=c++20 -O3 -march=native -pthread search.cpp -o search
./search 720
```

See [the plan](PLAN.md) and [original sweep](sweep.log) for the separate
heuristic results and interrupted windows.
