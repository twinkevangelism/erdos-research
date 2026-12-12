# Excluding clique number four at order 41

The [subsequent proof audit](AUDIT.md) checks the proof
chain and identifies the public theorem supplying the
remaining K₄-free case at order 41.

An order-41 graph with no free ten-set and clique number
four would have a marked maximal K₄. The trace enumeration
and triple-cover bound put its marked clique in one of
92 incidence profiles. The reductions below exclude
every profile. This proves the clique-number-four
exclusion using written reductions, published Ramsey
results, and finite certificate replay.

| Stage | Profiles still open | Evidence |
| --- | ---: | --- |
| Triple-cover bound and canonical trace census | 92 | [Marked-clique census](REDUCTIONS.md#incidence-consequences) |
| Anchor links, density bounds and weighted row cuts | 17 | [Profile checkpoint](PROFILE_CHECKPOINT.md) |
| Full-support residual bounds | 13 | [Shared residuals](SHARED_RESIDUALS.md) |
| Unique 13-zero profile | 12 | [Sparse cases](REALIZABILITY.md) · [14 edges](FOURTEEN.md) · [15–16 edges](SIXTEEN.md) · [17–18 edges](EIGHTEEN.md) |
| Wedges and pure minimum-residual cases | 8 | [Wedges](WEDGES.md) |
| Deficits at exclusive saturated supports | 4 | [Exclusive-anchor proof](EXCLUSIVE.md#exclusive-anchor-deficit-inequality) |
| Deficits charged to distinct slots across shared supports | 0 | [Shared-slot proof](EXCLUSIVE.md#shared-slot-deficit-inequality) |

The coverage script checks that the exact profile identities
and edge counts passed between stages agree. Each stage has
a separate checker. The following commands replay the census,
profile certificates and minimum-residual cuts from the root.

```sh
set -e
mkdir -p .scratch
timeout 30s python3 problem151/profile_screen.py --json > .scratch/audit92-census.json
cmp .scratch/audit92-census.json problem151/profile_census.json
timeout 30s python3 problem151/profile_support_certificates.py problem151/profile_support_certificate.jsonl
timeout 30s python3 problem151/shared_residuals.py --replay problem151/shared_residual_certificates.jsonl
timeout 30s python3 problem151/fourteen.py
timeout 30s python3 problem151/sixteen.py --replay problem151/sixteen_certificate.json
timeout 30s python3 problem151/eighteen_theta.py --replay problem151/eighteen_theta_certificate.json
timeout 30s python3 problem151/profile_wedges.py --replay problem151/profile_wedge_certificates.jsonl
timeout 30s python3 problem151/pure_catalogues.py
timeout 30s python3 problem151/profile_exclusive.py --replay problem151/profile_exclusive_certificates.jsonl
timeout 30s python3 problem151/profile_shared_slots.py --replay problem151/profile_shared_slot_certificates.jsonl
python3 problem151/clique4_coverage.py
lake build
lake env lean Verify.lean
```

The [sparse catalogue and its 16 RUP replays](REALIZABILITY.md#reproduction)
were regenerated and checked against the saved CNF hashes.
The 14-edge proof uses no graph-level SAT results. The
previous 86 RUP certificates at that edge count remain archived.
As a data cross-check, all eleven transcribed order-19 graphs
matched the House of Graphs records by exact isomorphism.
The unique minimum order-22 record matched the only
60-edge graph in McKay's 191-record catalogue.
Regenerating the earlier order-22 cut table from the full
McKay catalogue reproduced the archived table.
[House of Graphs minimum catalogues](https://houseofgraphs.org/meta-directory/minimal-ramsey) · [McKay's catalogue](https://users.cecs.anu.edu.au/~bdm/data/r37_22.g6)

Both Lean commands passed under the pinned toolchain and
manifest. The three new declarations
`Erdos151.card_add_le_of_single_trace_insertions`,
`Erdos151.card_add_le_of_distinct_sole_insertions`, and
`Erdos151.fourteen_attachment_budget` depend only on
`propext`, `Classical.choice`, and `Quot.sound`.
The full profile exclusion is the written and computational
argument above.

## Remaining order-41 case

The Lean K₆-free reduction and the written
[clique-number-five exclusion](CLIQUE5.md) leave clique
number at most three. Triangle-free graphs at order 41
have an independent ten-set by the documented Ramsey
bound, so the remaining case has clique number exactly
three. That case remains assigned to raysqrd on issue #3.
There is no order-41 counterexample or full
order-41 verdict in this checkpoint.

The most direct transfer to the remaining lane is the
[distinct-sole-slot insertion lemma](EXCLUSIVE.md#shared-slot-deficit-inequality).
For a marked triangle it controls any two chosen anchors
by the actual degree deficit. In all three anchors the
only possible excess is a deficit-two zero vertex with
three distinct admissible slots. Since the triangle
lane has its own research plan, that transfer is recorded
as a review target and no triangle-lane search was run.

Priorities for independent review are the clique-four
coverage chain, the active-owner bound across shared
slots, and the order-20 equality refinement. The proofs
and certificates in this research log were developed with
AI assistance. Catalogue completeness and the full
order-41 inference are external to the Lean checks.
