# Evidence, attribution and reproduction

The convention in [Erdős 1988 §3](https://combinatorica.hu/~p_erdos/1988-27.pdf#page=2) is clear from his description of the four-clique-free case. The [1992 Erdős–Gallai–Tuza paper](https://www.sciencedirect.com/science/article/pii/0012365X92906815), [problem page](https://www.erdosproblems.com/latex/151) and [pinned Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/f606af160664c5a10952e9a957b100a1cd45bbeb/FormalConjectures/ErdosProblems/151.lean) give the problem and context. The Lean target ranges over every natural order and every simple graph on Fin n. The external definitions match the pinned maximality, size, minimum and supremum conventions.

* [McKay–Zhang](https://doi.org/10.1002/jgt.3190160111) supply R(3,8)=28. [Goedgebeur–Radziszowski](https://arxiv.org/abs/1210.5826) supply R(3,11) ≤ 50 and summarize the small Ramsey values and edge minima in Tables 3–4, including [Radziszowski–Kreher](https://repository.rit.edu/article/640/). [Angeltveit](https://doi.org/10.37236/12936) supplies R(3,10) ≤ 41. These are published inputs. We checked the stated bounds and their direction, relying on the authors' underlying computations.
* [SanskarX10 and contributors](https://github.com/SanskarX10/palomar-erdos151/tree/71e8ad9a24d8239e4a28acc28155cf387be6a9dd) supply the partial theorem, including the contributions credited to Ply, Gemini and Codex in formalization.yaml. Its premises are four-clique-freeness, H(n) ≤ 12, n ≠ 53 and 8 ≤ H(28). The pinned proofs include the 35-, 39-, 46- and 52-vertex lower constructions. The 46-vertex graph is credited there to Exoo. The two larger arrays are our witness source. The local replay used Lean 4.33.1 and a separate adapter, alongside the [upstream Comparator record](https://github.com/SanskarX10/palomar-erdos151/actions/runs/46200173890/job/141150363579).
* Earlier [small-order work through 39](https://erdosproblemaday.com/day/151-reasoning-run-and-the-n39-claim) credits Veljjanoski and a prior reduction. [Yi's indexed checkpoint](https://ithub.global.ssl.fastly.net/edisonymy/erdos-lean-research/blob/main/research/erdos151/ALLOCATION_CHECKPOINT.md) reports restricted investigations including order 50. See the [prior attribution audit](../../papers/151/REVIEW.md) for unavailable material. [Independent work by econman-aristotle](https://gist.github.com/econman-aristotle/5ac553b14df92b204a530980b90396a3) treats link transversals, overlap, safe descent and an obstruction to arbitrary spanning deletion. The degree argument in DENSITY.md uses [Bikov, Theorem 8.2](https://arxiv.org/abs/1604.03716). The [Seymour triangle-hypergraph argument](https://erdosproblemaday.com/day/151-k10-the-core-is-locally-wagner) concerns a minimal non-bicolorable family. Our trace argument avoids assuming such a count for an arbitrary host. The literature check located no earlier complete proof of the order-50 claim. Priority is undetermined.

## Reproduce from the branch root

Use the pinned cache as in [the review setup](../../papers/151/REPRODUCE.md). Supply a separate checkout for the external build.

```sh
lake build
lake env lean Verify.lean
timeout 60s python3 problem151/order50/controls.py --pilot
timeout 60s python3 problem151/order50/controls.py
timeout 60s python3 problem151/order50/census.py --pilot
timeout 60s python3 problem151/order50/census.py
git clone https://github.com/SanskarX10/palomar-erdos151.git .scratch/palomar
git -C .scratch/palomar checkout --detach 71e8ad9a24d8239e4a28acc28155cf387be6a9dd
bash problem151/order50/replay_external.sh .scratch/palomar
```

The direct graph tests took 0.20 s for the pilot and 7.83 s for all 33,867 labelled graphs through six vertices on Python 3.13.5. Counts of safe graph-edge choices by order were 0, 0, 3, 84, 2840, 150720. The census has its own [coverage ledger](CENSUS.md). These controls test the derivation. The proof in PROOF.md is independent of their output.

The witness checker reads bit rows directly, checks simplicity, symmetry and triangle-freeness, then maximizes independence by branching on a vertex in or out. Including it removes its neighbors. Direct subsets check the first 12 vertices. The 0.93 s replay found edge counts 175, 184, 192, 202, 212, 221 and independence 10 at orders 41–46. Orders 50–52 gave 261, 272, 283 edges and independence 11. The initial external build completed Solution, then the adapter path required an explicit Lean root. Replaying the final two commands with that fix passed. All seven reports in VerifyExternal.lean use only propext, Classical.choice and Quot.sound. H50_eq_eleven assumes the Ramsey upper bound. The adapter and root project are separate builds.

This private work used AI assistance. The graph-theoretic composition awaits independent human review. No experimental graph model or solver verdict is required for the conclusion.
