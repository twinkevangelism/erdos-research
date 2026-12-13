# Erdős campaign handoff · 13 December 2026

**Start with [CURRENT.md](CURRENT.md) and [issue #19](https://github.com/twinkevangelism/erdos-research/issues/19).** The active maintainer project is finding finite graph counterexamples to **WOWII 199 and 189**, with **133** as fallback. Code and evidence live in [counterexamples/](counterexamples/).

**The maintainer has paused new Erdős searches and is moving to finite counterexample problems in [counterexamples/](counterexamples/).** The six unrestricted problems remain open in this project. Closing a tracking issue records completion of its assigned work.

## For collaborators and their agents

1. Fetch the shared default branch. Compare your branch with it before replaying a search or editing common files. The original integration is [PR #16](https://github.com/twinkevangelism/erdos-research/pull/16).
2. Earlier plans and “next steps” remain as research records. They do not assign more work. Start a new run only under a current assignment, with its own issue and bounded plan. If resuming, identify the first new case and the evidence you expect to produce.
3. **Existing collaborator work stays independent.** The pause applies to the maintainer's queue. It does not cancel or transfer anyone else's work. In particular, coordinate with pollendreams on [draft #17](https://github.com/twinkevangelism/erdos-research/pull/17) before starting any #272 work. Keep their branches and attribution intact.
4. Use [RESEARCH.md](RESEARCH.md) for the evidence categories and [INTEGRATION.md](INTEGRATION.md) for the exact Lean audit boundary. A finite replay, an argument awaiting review and an audited Lean theorem are separate claims.

## Last checkpoints

| Project | Evidence available | Where a future review should begin |
| --- | --- | --- |
| [#137](problem137/FOUR.md) · [task 1](https://github.com/twinkevangelism/erdos-research/issues/1) | No powerful product for exactly four consecutive positive integers ending at most $2^{64}-1$. All lengths at least four were separately checked through 100,000. | [Independent audit](problem137/FOUR_AUDIT.md). Lengths five and above beyond the smaller window remain outside this calculation. |
| [#151](problem151/README.md) · [task 3](https://github.com/twinkevangelism/erdos-research/issues/3) and [task 7](https://github.com/twinkevangelism/erdos-research/issues/7) | The [order-41 review](papers/151/REVIEW.md) and [order-50 proof](problem151/order50/PROOF.md) remain available. The [order-54 proof candidate](problem151/order50/ORDER54.md) does not evaluate $H(54)$. At 53 the projection takes 260 marked profiles to 11. The [proposed link argument](problem151/order50/MIXED53.md) leaves three. | Review the [mixed residual lemma](problem151/order50/MIXED_COST.md) and [simultaneous deletion](problem151/order50/PRISM.md) independently. Order 53 also needs the four-clique-free case. Orders 61–65 remain open here. No surviving profile is a graph witness. |
| [#963](problem963/WINDOW72.md) · [task 2](https://github.com/twinkevangelism/erdos-research/issues/2) | Two searches exclude size 25 on 1–72. A 24-set ending at 27 proves the exact maximum 24 throughout endpoints 27–72. | [Independent enumeration](problem963/AUDIT72.md). Both solvers cover all 3,301 candidate even parts. This only addresses the finite integer window. |
| [#272](problem272/README.md) | See the separate collaborator review below. | Keep the published 13–15 baseline separate from the new branches. |
| [#864](problem864/README.md) | Weighted bound and conditional stability estimate. | Retain the extra hypotheses in [the argument](problem864/DIFFERENCES.md). |
| [#1206(ii)](problem1206/README.md) | Uniform density criterion and first prefix gap at 51. | The finite gap does not establish positive lower density for an infinite set. |

## Separate #272 review

At [`1566d69`](https://github.com/twinkevangelism/erdos-research/tree/1566d692bf943cdb4288483f967197eba51d2fdc/problem272)
the 124-member witness passed all 7,626 intersection checks. The search
for 125 reproduced all 8,017 profiles, 8,611 job records and 22,966,782
nodes with the reference digest. The separate eleven-member prerequisite
excluded 2,184 roots in 2,793,371 nodes. The standalone Lean audit
covers the predicate and two minimality lemmas. This replay uses the
same search engine. Follow [the draft replay instructions](https://github.com/twinkevangelism/erdos-research/blob/1566d692bf943cdb4288483f967197eba51d2fdc/problem272/TRACE_SEARCH.md#reproduce-the-exact-result)
and require successful exit and the completion line as well as the reference digest.
Review the mathematical reductions before accepting the claimed $t(16)=124$.

The later [bridge work](https://github.com/twinkevangelism/erdos-research/tree/05c4179bdcb9c2255aee875543bee9136f7d9511/problem272/campaign/bridge)
is a descendant of the draft head. At `05c4179` all seven arithmetic
checks passed. At 100 this covers 10 of 27 groups in one branch. At
800–805 the argument assumes that the small non-AP members have no
common point. The 300–805 calculation covers one fixed configuration
$(21,16)$. These overlapping ranges do not establish an unrestricted
cutoff. The draft and bridge work are outside this integration.

## Replay the maintainer's additions

Run from the repository root in a prepared checkout. The full #137
regeneration is optional for routine verification.

```bash
set -e
bash verify.sh
python3 -BOO problem137/verify_four.py
python3 -BOO problem151/order50/check_order54.py
for stage in jump swaps compatible mixed53; do
  python3 -B "problem151/order50/$stage.py" 53
done
python3 -BOO problem151/order50/check_pairs53.py
python3 -BOO -m unittest problem963.test_witness
```

Use [the full #137 instructions](problem137/FOUR.md) for the 64-bit
replay and both [production](problem963/WINDOW72.md) and
[independent](problem963/AUDIT72.md) build instructions for #963.
The previous bounded or interrupted logs are preserved separately.
