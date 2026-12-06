# Private reviewer brief

**Result.** Among simple graphs on 41 vertices, the maximum
clique transversal number is 31. A transversal meets every
inclusion-maximal clique of size at least two. The sharp
example is a 41-vertex induced subgraph of Exoo's 45-vertex
triangle-free circulant. The unrestricted conjecture remains
open. Independent human review of the combined order-41 proof
is pending.

The [LaTeX manuscript](order41.tex) gives the theorem, structural
arguments and certificate contract. The [proof audit](../../problem151/AUDIT.md)
gives the exact evidence map, and the [reproduction guide](REPRODUCE.md)
starts from a provisioned checkout.

## Proof dependencies

| Scope | Argument and provenance | Evidence |
| --- | --- | --- |
| Sharpness and exact target | Angeltveit gives $R(3,10)\le41$. Exoo's circulant has independence number ten, so an induced 41-vertex subgraph attains 31. | Published Ramsey work and independent witness check |
| Clique number at most three | SanskarX10 and contributors prove the public Palomar $K_4$-free theorem, with $H(n)\le12$, $n\ne53$ and $8\le H(28)$. The last premise is supplied by McKay–Zhang. | Pinned external source rebuilt locally, matching public Comparator. The specialization is Lean-checked. |
| Clique number four | Marked trace census, density and wedge restrictions, and distinct-slot deficits. | Written graph-to-constraint arguments, exact certificate replay for all 92 profiles, Lean reductions |
| Clique number five | The three marked-$K_5$ profiles use the order-17 degree bound and attachment counts. | Written reconstruction of a case Yi previously reported, using the order-13 catalogue and exact attachment replay |
| Clique number at least six | Five vertices of a six-clique extend by a free five-set in their anticomplete exterior. | Lean reduction |

[Angeltveit](https://arxiv.org/abs/2401.00392) · [Exoo](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v20i1p68) · [McKay–Zhang](https://doi.org/10.1002/jgt.3190160111) · [Palomar source and contributor record](https://github.com/SanskarX10/palomar-erdos151/tree/71e8ad9a24d8239e4a28acc28155cf387be6a9dd) · [Public Comparator](https://github.com/SanskarX10/palomar-erdos151/actions/runs/46200173890/job/141150363579)

## Prior work and priority boundary

The indexed August 2026 Yi dossier describes an order-41
$K_4$-free result and an order-41 clique-five proof using the
small Ramsey catalogue. These are earlier reports at those
scopes. The directly reachable source did not provide those
proofs during this review. The indexed allocation checkpoint
records two bounded global clique-four runs with no candidate
and no terminal SAT/UNSAT result. Its later exact-cover and
certificate results concern other restricted domains, including
order 50. They do not supply the marked-$K_4$ coverage
used here. The present clique-four evidence and the
clique-five reconstruction do not import Yi's proof artifacts.
[Edison Yi's indexed dossier](https://ithub.global.ssl.fastly.net/edisonymy/erdos-lean-research/blob/main/research/campaign-dossier.md) · [Indexed allocation checkpoint](https://ithub.global.ssl.fastly.net/edisonymy/erdos-lean-research/blob/main/research/erdos151/ALLOCATION_CHECKPOINT.md)

The public Palomar theorem is a separate verified dependency.
Its authors and contributors are credited as listed in their
source. The present work supplies the marked-$K_4$ certificate
chain, the separate clique-five reconstruction, and the
order-41 composition. Codex assisted the local research and
drafting. The private issue records the separate research roles;
no manuscript author list has been inferred from it.

In the 6 December 2026 review, searches combining the exact order, bound,
clique-transversal terminology, Erdős #151, and the known
campaign names found the component results above and no
accessible earlier proof of the entire order-41 statement.
The scoped databases and the indexed snapshots cannot settle
priority, especially where the original repository is
unavailable. The manuscript makes no first-proof claim.
[Problem index](https://openproofnetwork.org/problems/erdos-151/) · [Original Lean target](https://lefttosolve.com/p/Erdos151.erdos_151) · [Related bounded-order research](https://erdosproblemaday.com/day/151-k10-the-shape-of-a-counterexample)

## Highest-value review targets

1. **Shared-slot deficit.** Verify the move from individual
   insertion to distinct representatives, the proper-subset
   condition, and the all-anchor exception (g=q, b=q-1).
   The same-trace repetition count needs the actual sole
   slot, not merely a shared trace label.
2. **Wedge charging.** Check that each occupied double pair
   forces a lone owner edge and one crossing cannot pay for
   two wedges. These yield useful bounds even when supports
   overlap. Their novelty remains to be established.
3. **Projection soundness.** A genuine zero vertex must
   generate an allowed row. Check the lower residual
   thresholds, the upper support degrees, and the alignment
   of each archived weight vector with its regenerated
   inequalities. Integer arithmetic verifies the strict
   weighted contradiction for all allowed rows.
4. **Finite-domain coverage.** Check the 979 labelled trace
   profiles, the complete 92-orbit coverage, the small
   catalogue counts, and the fixed-zero SAT layout. The
   complete run replays the 16 required RUP proofs against
   hash-bound CNFs. The 86 historical order-14 RUP proofs
   are unnecessary for this proof.
5. **Assembly.** Recheck the $K_5$ doubleton equality and
   the Palomar specialization. The Lean integration has an
   explicit higher-clique hypothesis, whose proof is the
   written and computational argument.

These are review obligations for the paper and archive.
The successful replays certify the stated finite domains.
They do not replace expert review of the domain reductions.
