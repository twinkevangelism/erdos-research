# Prior work and scope • 12 December 2026

The original order-13 question has prior answers, including for families
with empty total intersection. This project tests the stronger threshold at
14. No claim of priority. Repository dates need not be first publication dates.
External proofs below were inspected for scope, not rebuilt as dependencies.

## Statements and controls

- [Problem 272](https://www.erdosproblems.com/272) and its
  [seven-comment discussion](https://www.erdosproblems.com/forum/thread/272)
  refer to Erdős and Graham (1980), p. 20. The intersections are required
  only for distinct sets. In August 2025 Stijn Cambie reported unrestricted
  values through 9 and singleton-conditioned calculations through 14. A
  singleton forces a common point. Conversely a family with a common point
  can always add its singleton.
- The [pinned source](https://github.com/google-deepmind/formal-conjectures/blob/f606af160664c5a10952e9a957b100a1cd45bbeb/FormalConjectures/ErdosProblems/272.lean)
  defines `Erdos272.IsArithInterSet` and `Erdos272.maxArithInterCard`. It
  asks for the whole function. The open answer and statements in the
  dependency remain unchanged. The variant statuses on this pin predate
  some of the work below.
- [Szabó (1999)](https://page.mi.fu-berlin.de/szabo/PDF/aps.pdf), §5,
  constructs $B(n)=1+\binom n2+\lfloor(n-1)/4\rfloor$. Theorem 2.1 gives
  the leading asymptotic. Section 6 asks about linear error and a common point.
- [Zhanfu Yang, arXiv:2607.23004v1](https://arxiv.org/abs/2607.23004),
  25 July 2026, [Theorems 1.1–1.4 and §6](https://arxiv.org/pdf/2607.23004).
  Unrestricted values through 12 are 4, 7, 12, 17, 23, 30, 39, 48, 58, 69
  starting at 3. Theorem 1.4 matches $B(n)$ among families with a common
  element. Section 2 attributes the witness to Szabó. Section 6 includes 13
  only for starred computations. [STAR.md](STAR.md) gives a self-contained
  argument following Yang. We do not assume the theorem or its computation.
- [Conjectures.io](https://conjectures.io/problems/erdos272-erdos-272-variants-szabo-strong)
  records JenW1N's linear error result on 11 September. This is asymptotic.
  [Li](https://github.com/lixiang90/Erdos272/blob/fcd7fd7fda2deba4cfdb61918e449be2836d4dd9/README.md),
  [Wu](https://github.com/killtoki123456/Erdos-Problem-272-An-Independent-Proof-with-an-Explicit-Threshold/blob/be0a009ff20e049576a257dbc91ee983d6fd6b60/README.md)
  and [Nistal and Codex](https://github.com/n1stal/conjecture-lab/blob/671d13d3546fe1f8abde018ade81b74f11adc7cd/research/erdos272-eventual/STATEMENTS.md)
  report results for sufficiently large orders, including eventual equality.
  Those thresholds do not settle order 14.

## Specific finite results

- [Cameron-Lyons](https://github.com/Cameron-Lyons/formal-math-lab/blob/38106d72c9812c4edcfb8de714539c71d40d2506/erdos/272-ap-intersections/README.md)
  reports unrestricted [13](https://github.com/Cameron-Lyons/formal-math-lab/commit/8ee20196230fe6fc2be13eb0a38688adaf478fe2),
  [14](https://github.com/Cameron-Lyons/formal-math-lab/commit/90160aa816e0ae27a5177aff3450d52c9ae2b89e)
  and [15](https://github.com/Cameron-Lyons/formal-math-lab/commit/c23f70441202191018bb8c31732ab4011955f6c1)
  at 82, 95, 109, with commits dated 26–27 November.
  [The general rank argument](https://github.com/Cameron-Lyons/formal-math-lab/blob/90160aa816e0ae27a5177aff3450d52c9ae2b89e/erdos-272-fourteen/rank.md)
  and [score proof](https://github.com/Cameron-Lyons/formal-math-lab/blob/90160aa816e0ae27a5177aff3450d52c9ae2b89e/erdos-272-fourteen/score.md)
  already give the reduction without a covered seven-term AP, allowing pairs.
  The unrestricted 14-point search targets 96. Our nonstarred decision targets 93.
- [Alp Albayrak, 3 December, v1](https://zenodo.org/records/24780738),
  [Theorem 1.3 and Table 2](https://zenodo.org/records/24780738/files/Albayrak_2026_Erdos272_t13_v1_0.pdf)
  give $t_{\rm ns}(n)=\binom n2+1$ for $3\le n\le13$ by computation.
  Proposition 2.1 gives the complement construction used below. Question 1.5
  asks for every order. The paper describes two runs without replayable
  certificates. [OEIS A401861](https://oeis.org/A401861) now lists 82.
  [Albayrak, 6 December](https://zenodo.org/records/24894954) reports
  unrestricted values through 15. [His starred analysis, v3](https://zenodo.org/records/24899950),
  Lemma 4.1 and Corollary 4.2, includes the nearest-point argument and
  necessary conditions for equality, including full squares of radii
  2, 4 and 6. [His 12 December manuscript](https://zenodo.org/records/25113895),
  Theorem 5.2(1), gives the three one-witness shapes and part (2) bounds nonstarred families for intersections of length at
  most five. We found no unrestricted-length nonstarred value at 14 there.
- [Joshua Bie, 5 December](https://zenodo.org/records/24877040) reports
  unrestricted 13 and 14. His [formalization record](https://github.com/notesbyjoshua/Lean-Proofs/blob/ffbfbb4b67d934671d5ccecf81ada2680f1c769f/Erdos%20272/N13N14/FORMALIZATION_PROGRESS.md)
  uses native evaluation for the finite archive. None of its declarations
  is imported. [His subsequent work](https://github.com/notesbyjoshua/Lean-Proofs/blob/ffbfbb4b67d934671d5ccecf81ada2680f1c769f/Erdos%20272/Nonstarred/STATUS.md)
  lists 92 as the separate target at 14. The short-row proof, private-pair
  counts, and seven-term progression reduction have close precedents there.
  We directly search all supersets of a seven-term progression as possible
  first members. This avoids assumptions about compression or the graph of
  two-point transversals.

The search covered arXiv, the problem forum, OEIS, Zenodo, GitHub source
and branch histories. These checks can miss unpublished or unindexed work.
The first unrestricted value still unclear to us is 16. The present task
takes the alternative direction of a sharp obstruction without a common point.

For the equality classification in [CLASSIFICATION.md](CLASSIFICATION.md),
Szabó already describes alternative configurations in §5. Cambie's count of
five at 13 is explicit in the forum. The above Nistal status note mentions
exploration of equality classifications. The search did not identify a
complete published enumeration by doubling chains. This negative search
result does not establish priority.
