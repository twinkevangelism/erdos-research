# Marked-K₄ checkpoint after 37b26b3

The target is Erdős #151 at order 41, with no ambient free ten-set.
This pass concerns the 23 uncertified marked-K₄ incidence profiles.
The clique-number-three lane remains assigned separately on issue #3.

## Experiment plan

Work with the integer multiset of zero-trace neighborhood rows from
the existing projection. First strengthen the necessary restrictions
on support sets of zero-trace vertices at saturated anchors. Count
each restriction over every subset of the six support slots, grouped
by trace composition. Test all 32 inputs to the row solver, retaining
its existing control models, and replay any feasible models after
the extra inequalities. Then revisit the nine integer edge counts
that lack arithmetic certificates. Exhaust each listed edge count
within its existing degree intervals and report solver timeouts
separately from checked exclusions.

Use Python and the installed Z3 shared library, one solver thread,
no random sampling, up to two seconds per profile and a 90-second
cap on each batch. The certificate search uses the same finite row
domains and a separate budget. This pass does not enumerate exterior
graphs.

## Support subsets at a saturated anchor

Fix a degree-nine anchor i of the marked clique Q. Its open
neighborhood S is free and consists of the other three anchors
and the six exterior support slots B_i. Let Z be the zero-trace
fibre and P(z) = N(z) ∩ B_i for z in Z. Every P(z) is nonempty
by saturation.

Fix H ⊆ B_i of size k. If a class of zeros has P(z) ⊆ H and
shares some slot a ∈ H, it is simultaneously free because it is
inside N(a). It is disjoint from and anticomplete to S − H.
Adjoining it to S − H shows that the class has size at most k.
This gives both of the following necessary bounds.

- For a fixed H, at most k zeros have P(z) = H.
- For a fixed pair (H,a) with a ∈ H, at most k zeros satisfy
  a ∈ P(z) ⊆ H.

Write n_m for the sizes of the trace classes in B_i, x_m
for a zero's counts into those classes and h_m for the trace
composition of H. The first bound gives a budget of
k ∏_m choose(n_m,h_m) on the sum of rows with x = h.
For the second bound, fix the trace j of a. A row with
x ≤ h has coefficient x_j ∏_m choose(n_m−x_m,h_m−x_m);
a row with x not contained componentwise in h has coefficient
zero. The budget is k h_j ∏_m choose(n_m,h_m).
This sums the bound over all labelled choices of (H,a) of
that trace composition. The code applies both constraints for
k = 2 through 5. The k = 1 bound is already the sole-attachment
injection, and the k = 6 per-slot bound is the existing
individual degree cap into Z.

Lean verifies `Erdos151.common_neighbor_attachment_card_le`,
which gives the underlying bound for any saturated free set
and any set of exterior vertices sharing a neighbor. The
trace-composition count is a written argument, with coefficients
computed exactly by the row enumerator.

## Replayable exclusion certificates

The strengthened row model has 15 UNSAT and 17 feasible
profiles among its 32 inputs. The five formerly solver-only
profiles had nine edge counts still awaiting certificates.
The newly rejected profile is `[3,5,1,5,1,0,0,5,1,0,0,0,0,0]`
and has five surviving arithmetic edge counts, 25 through 29.
It has three doubleton traces forming a star at a degree-nine
anchor. Its old saved model had four zeros using the exact
same two distinguished support slots of that anchor, against
the new cap of two.

Use the nonnegative weighted budget certificate from the
preceding pass with the support-subset inequalities and the
linear lone-edge cuts. CLP searches for weights in floating
point. The replay checker accepts positive integer weights only
and verifies the strict inequality on every allowed row using
integer arithmetic. It loads neither CLP nor Z3.

Thirteen of the 14 edge counts admit a single weighted
certificate. At e = 26 of the new profile, split on the
number u of occupied slots at the central anchor. Each branch
adds u as an equality and the conditional bound
w ≤ 30 − 5u + floor(u²/4) on two-attachment zeros.
This follows from the earlier lone-edge bound. The u = 4
and u = 5 branches split once more on a second saturated
anchor. The checker verifies all seven values at every split
and all 32 leaves across the 14 edge counts. These 14, together
with the 27 previously replayed edge counts, cover all 15
profiles rejected at the row stage.

## Status for the next session

The independently replayed total is **75 exclusions of 92**.
The support-subset projection has checked models for all
**17 remaining profiles**, with zero fibres of order 13, 14,
15 and 16 in counts 1, 2, 8 and 6. The remaining deficit
classes D = 0, 1, 2 and 3 have sizes 9, 4, 3 and 1.

Every surviving profile has at most three doubleton traces.
The two with three are the path of length three and the
double edge with a disjoint single edge, when a doubleton
trace is viewed as an edge of a multigraph on the anchors.
Only two single-tripleton profiles survive. Both have all
four anchor degrees equal to nine. The next graph-realization
experiment can start with those two profiles, or with the
unique order-13 zero fibre. The current row models do not
certify adjacency compatibility or the existence of an order-41
counterexample. Clique number three remains open separately.

## Commands and evidence

Python 3.13.5, Z3 4.13.3.0, and CLP 1.17.10 were used, with one
thread and no random sampling. A retry of the old exact-rational
dual search stopped at the 45-second cap. The new row batch took
9.15 seconds and resolved all 32 inputs at a two-second cap per
profile. Generating the weighted certificate and checking it
took 8.25 seconds with CLP. The committed model checkpoint and
the old and new exclusion certificates replay without either
solver. The complement of the replayed exclusions agrees with
the 17 model identifiers. A separate label-by-label enumeration
of the six slots at each anchor checked all 51,000 new coefficients
for the star profile against the binomial formulas. No graph-level
exhaustive search was run.

```sh
mkdir -p .scratch
timeout 30s python3 problem151/profile_screen.py --json > .scratch/k4-census.json
cmp .scratch/k4-census.json problem151/profile_census.json
timeout 30s python3 problem151/residual_count.py --arithmetic-only --json problem151/profile_census.json > .scratch/k4-arithmetic.json
timeout 30s python3 problem151/profile_projection.py --support-subsets --replay-models problem151/profile_support_rows.jsonl .scratch/k4-arithmetic.json
timeout 30s python3 problem151/profile_support_certificates.py problem151/profile_support_certificate.jsonl
timeout 90s python3 problem151/profile_projection.py --support-subsets --milliseconds 2000 .scratch/k4-arithmetic.json > .scratch/k4-support-rows.jsonl
timeout 45s python3 problem151/profile_support_certificates.py --generate .scratch/k4-support-rows.jsonl > .scratch/k4-support-certificate.jsonl
lake build
lake env lean Verify.lean
```

The two Lean commands passed under the committed toolchain and
manifest. The new declaration depends only on `propext`,
`Classical.choice`, and `Quot.sound`. Lake reported a local
change confined to `AGENTS.md` in the cached Formal Conjectures
dependency. [CLP C interface](https://raw.githubusercontent.com/coin-or/Clp/master/src/Clp_C_Interface.h)
