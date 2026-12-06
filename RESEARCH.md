# Erdős research inventory and status

| Problem | Completed work | Open work |
| --- | --- | --- |
| #137 | Lean proves the powerful-product criterion for exactly three consecutive positive integers in `Erdos137.powerful_triple_iff`. The archived C++20 enumeration found zero powerful triples with largest member at most $2^{64}-1$. Independent trial division checked all 199,998 triples through endpoint 200,000, and a separate calculation checked the full generation count. | The wider existential question over all lengths $k \ge 3$, triples above the tested bound, and the stated variants are unresolved in this project. |
| #963 | Lean proves `Erdos963.addDissociated_insert_odd` and `Erdos963.no_dissociated_subset_filter_even`. The archived exact search and independent audit exclude every 25-element six-free set in $[1,64]$. The witness $\{1,\ldots,21,24,25,27\}$ attains 24, so this window contains no size-32 witness of the targeted form. | The general problem and larger search windows remain open in this project. The time-limited heuristic sweep has interrupted subcases, recorded in `problem963/sweep.log`. |
| #151 | Lean checks `Erdos151.order41_cliqueFree_six` and `Erdos151.six_supporting_neighbors`. The [clique-five proof](problem151/CLIQUE5.md) excludes that case on the documented Ramsey and audit inputs. The [shared-residual checkpoint](problem151/SHARED_RESIDUALS.md) and the [14-edge deficit argument](problem151/FOURTEEN.md) close the unique 13-zero profile. The [full-support wedge bounds and minimum residual checks](problem151/WEDGES.md) bring the total to 84 of 92 marked-K₄ incidence profiles. Lean verifies sole-attachment injectivity and the common-neighbor attachment bound. | Clique number three remains open in this project. Eight marked-K₄ profiles remain, all with shared traces. The [occupied-slot wedge argument](problem151/EIGHTEEN.md) excludes 17–18 internal zero edges, and the [minimum-residual catalogue check](problem151/SIXTEEN.md) excludes 15–16. At 14 edges, the minimum residual catalogue and insertion budget exclude the triangle-free zero graphs, and the attachment certificates cover the 31 graphs with triangles. |

Lean checks the reduction lemmas. The numerical bounds come from the
documented searches, arithmetic certificates, and stated published inputs.
The open statements in the two Lean files are inherited from Formal Conjectures.
See the [#137 report](problem137/README.md), [#963 report](problem963/README.md),
the [#151 research page](problem151/README.md),
and [#963 search plan](problem963/PLAN.md) for the arguments, run outputs and
reproduction commands.

## Reproduction during collaboration setup

- Both Lean modules built with Lean 4.33.1. The three declarations examined by
  `Verify.lean` each depended on `propext`, `Classical.choice` and `Quot.sound`.
- For #137, the independent trial-division checks and full generation-count
  audit reproduced the archived results. The full endpoint exclusion is backed
  by the original run log.
- For #963, fresh builds of `parity.cpp` and `audit.cpp` reproduced the upper
  bound of 24. A direct Python subset-sum check independently confirmed the
  witness across all 134,596 six-element subsets.

## Sources and local archives

| Existing directory under `~/projects/` | Contents and role |
| --- | --- |
| `erdos137-verified` | Shared base. The original #137 paper trail comprises `137.lean`, the report, three C++ files, the independent Python checker and the recorded full run. The archive baseline is commit `83bd42993437150d7aac9258faecb5f7895c0cef`. |
| `erdos963-verified` | Standalone #963 archive at `e332d8dc668f97c5f754430cc8059fe021c79b32`. The research record includes the report, plan, three C++ sources and four recorded logs, shared under `problem963/`. The archive also holds three compiled Linux executables. Its `963.lean` snapshot matches the upstream base and predates the parity lemmas. |
| `erdos137_artifact` | Earlier #137 work directory. Contains `TripleScratch.lean`, `TripleTest.lean`, `TripleAxioms.lean`, three Linux executables and byte-identical copies of the #137 search sources, checker and full-run log. |
| `formal-conjectures` | Full Lean 4 development checkout and upstream integration point. Its local `AGENTS.md` records the original planning, search and Lean verification workflow. The problem branches carry the #137 proof at `4679d6b9` and the #963 parity proof at `8fbf5239d98ac6a3be6b8ffbc1447b868fdc3bd8`. Both have locally recorded remote-tracking refs. |

`137.lean` and `problem963/Parity.lean` retain the Formal Conjectures copyright
headers. The #963 file is the exact source from the parity proof branch. The
[Apache 2.0 license](licenses/Apache-2.0.txt) accompanies those files. The Lean
dependency pins the [upstream Formal Conjectures base](https://github.com/google-deepmind/formal-conjectures/commit/f606af160664c5a10952e9a957b100a1cd45bbeb).
