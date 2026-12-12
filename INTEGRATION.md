# Review of drafts 9–15

This checkout combines the #151 branch at [31501d1](https://github.com/twinkevangelism/erdos-research/commit/31501d1) with seven drafts by [pollendreams](https://github.com/pollendreams). The revisions below identify the inputs even if the draft branches move.

| Draft | Head | What to review |
| --- | --- | --- |
| [9](https://github.com/twinkevangelism/erdos-research/pull/9) | `ad7d4c9` | Coverage checks, the first #137 endpoint and interrupted #963 workers. |
| [10](https://github.com/twinkevangelism/erdos-research/pull/10) | `aa4b4c0` | [Projection certificates](problem151/projection_certificates.py) require positive integer weights and strict separation. A tie must fail. |
| [11](https://github.com/twinkevangelism/erdos-research/pull/11) | `0710563` | [Swap correction](problem151/order50/NEIGHBOR.md) and nested declaration audit. Neighbors attached only to the omitted anchor also contribute to the remainder. It bounds the old zero-fibre degree from above. |
| [12](https://github.com/twinkevangelism/erdos-research/pull/12) | `5c191b8` | [#864](problem864/README.md) formalizes the known weighted inequality. The stronger stability threshold needs additional hypotheses. |
| [13](https://github.com/twinkevangelism/erdos-research/pull/13) | `3f32007` | [#272](problem272/README.md) establishes common-point thresholds of 80 and 93 on 13 and 14 points by finite certificates. |
| [14](https://github.com/twinkevangelism/erdos-research/pull/14) | `c2759cf` | [#1206(ii)](problem1206/README.md) separates the Lean criterion and upper bound from the finite witness and the first-gap computation. |
| [15](https://github.com/twinkevangelism/erdos-research/pull/15) | `0e8014d` | [#272 follow-up](problem272/FRONTIER.md) builds on draft 13. A 107-member example without a common point on 15 points would need every member to have size at most nine and no member containing a nine-term progression. |

## Lean coverage

Run `bash verify.sh` from a prepared checkout. Each invocation writes a fresh directory under `.scratch/`. Check the exit status before using logs. A truncated run provides no certificate.

| Namespace | Named reports | Example |
| --- | ---: | --- |
| Erdos137 | 1 | `powerful_triple_iff` |
| Erdos151 | 89 | `CoversTriangles.neighborhood_gain` |
| Erdos272 | 19 | `maxArithInterCard_eq_cliqueNum` |
| Erdos864 | 20 | `weighted_interval_explicit` |
| Erdos963 | 2 | `addDissociated_insert_odd` |
| Erdos1206 | 23 | `part_ii_iff_uniform_D` |
| **Total** | **154** | [Exact names](problem151/root_axioms.txt) |

[Verify.lean](Verify.lean) prints one report per name. The [parser](problem151/check_axioms.py) rejects missing, repeated, malformed or unknown reports and dependencies outside the three standard axioms. When extending coverage, review the declarations against their sources, update the independent inventory and per-namespace counts, and rerun the regression tests. Never derive the expected inventory from a run being tested.

The [#1206 traversal](problem1206/AuditModules.lean) also checks 67 constants, including generated and private names. These overlap the named reports. The [standalone #272 audit](problem272/deletion/DELETION.md#lean-check-and-its-scope) checks four declarations separately. Its upper-bound hypothesis remains explicit. The external Palomar checks have [their own pinned checkout](problem151/VERIFICATION.md).

## Replay

The following commands are separate from the Lean and verifier regression suite. They can take several minutes. Run from the root with assertions enabled for the #151 filters.

```sh
set -e
python3 -B problem151/projection_certificates.py --replay problem151/profile_weighted_certificate.json
python3 -B problem151/order50/compatible.py 54 53
python3 -B problem151/order50/pair_budget.py
bash problem864/replay.sh
bash problem1206/reproduce.sh
sha256sum -c problem272/evidence/SHA256SUMS
JOBS=2 bash problem272/verify.sh
(cd problem272 && python3 -B order15/verify.py && python3 -OB residual/verify.py --regenerate)
python3 -OB problem272/check_score.py
```

Expect 260 profiles at 53 and three at 54 after the pair budget. The #272 runs check the 13- and 14-point certificates and two restricted exclusions at 15. The [deletion calculations](problem272/deletion/DELETION.md) and [further controls](problem272/FRONTIER.md#reproduction-and-status) have separate replay instructions. Passing these checks leaves the unrestricted problems and independent review of written arguments open.

## Integration results

On 2026-12-12, the pinned Lean 4.33.1 build completed 9,008 jobs. Two runs of the importing audit produced identical stdout. All 154 named reports passed, as did the focused 46 + 21 module checks, four standalone checks, 35 regression tests and 17 worker scenarios. Lake reported the seven inherited open-statement warnings and a pre-existing local edit to the dependency's `AGENTS.md`. The toolchain and manifest are unchanged.

The #151 controls reproduced 300 graphs, 889 cliques, 1,810 caps and the profile counts above. The #864 and #1206 replay scripts passed. The original #272 exclusions were replayed at the reviewed draft heads. At the updated draft 15 head, the second 15-point search reproduced all 4,086,160 decompressed certificate bytes in 4,045,768 calls (GCC 14.2.0, `-std=c++20 -O3 -march=native`, one thread, deterministic reverse ordering, no cutoff, 469.912 seconds). The independent Python score check covered 4,106,771 sets in place of the PowerShell test. The JavaScript rank check is sampled. No new external Palomar build or human review is claimed here.

The final review added checks for duplicate projection profiles, incomplete
archive coverage and invalid free-set witnesses. The [calibration replay](problem151/RESULTS.md#calibration)
recomputed all 1,099 free numbers by direct subset enumeration. Z3 agreed on
all 5,405 threshold decisions. The [#963 checks](problem963/README.md#reproduce-the-exact-result)
verified all 134,596 six-subsets of the size-24 witness and reproduced both
archived exclusions at size 25. Use `--full` for those two searches.
