# Lean scope and verification

The [combined audit](../INTEGRATION.md#lean-coverage) checks 154 named
declarations across six problems. The 19 for #272 come from
[Graph.lean](Graph.lean) and [Structural.lean](Structural.lean).
`bash verify.sh` also runs the [four standalone checks](deletion/DELETION.md#lean-check-and-its-scope)
for the complement construction and conditional counting argument.

## Original draft verification

The base commit is `099e6a40bb820ece1d9f9a7479789a630da315cb`.
The committed toolchain and manifest are unchanged.

| Input | Pin |
| --- | --- |
| Lean | 4.33.1 release, x86_64 Linux, `819816b2e0a3bf405af45ae5c7af2491d8f5bee6` |
| Lake | 5.0.0-src+819816b |
| Formal Conjectures | `f606af160664c5a10952e9a957b100a1cd45bbeb` |
| Mathlib | `0df444a360eaa60ab8c11dca51a86af692955474` |
| Pinned 272.lean SHA-256 | `0cb0ce577a44238bf48789de396bba72ce5ffedef6a3572a4a233561a3596418` |

The [full repository build](evidence/build.log) completed successfully
with both modules (8,996 jobs). The log includes the resolved startup
diagnostics and the successful build, so the first few lines contain
earlier errors.

The final `lake env lean Verify.lean` command exited successfully.
The [full importing-module log](evidence/verify.log) reports exactly
`propext`, `Classical.choice` and `Quot.sound` for **each of the 19**
new declarations. The namespace and axiom-manifest audit passed.
No inherited placeholder or additional axiom occurs in these reports.

A separate review on 12 December 2026 repeated the 8,996-job build after
an initial timeout. The importing run returned 41 axiom reports across
the repository, including the same 19 reports for this problem.
The linked logs above document the original run.

## What is formalized

The full names below are in namespace `Erdos272`. The two definitions
and seventeen theorems use the pinned pairwise condition. Each has a
separate `#print axioms` command in the root [Verify.lean](../Verify.lean).

[Graph.lean](Graph.lean) supplies the following declarations.

- `vertices`, `card_vertices`, `arithGraph`
- `IsArithInterSet.eq_singleton_of_empty_mem`
- `IsArithInterSet.empty_notMem_of_one_lt_card`
- `isClique_iff_isArithInterSet`
- `IsArithInterSet.exists_clique_of_empty_notMem`
- `exists_family_iff_exists_isNClique`
- `maxArithInterCard_eq_cliqueNum`
- `maxArithInterCard_lt_iff_cliqueFree`

[Structural.lean](Structural.lean) supplies the following declarations.

- `isAP_of_card_le_two`
- `IsArithInterSet.inter_nonempty`
- `IsArithInterSet.pair_hits`
- `IsArithInterSet.common_of_singleton_mem`
- `IsArithInterSet.insert_pair_iff`
- `IsArithInterSet.pair_mem_iff_of_max`
- `IsArithInterSet.two_le_card_of_no_common`
- `IsArithInterSet.pair_or_min_three`
- `IsArithInterSet.exists_subfamily_no_common`

The last theorem preserves a specified member and empty total intersection
at any target size from $N+1$ to the original size. The graph equivalence
requires $N\ge1$. The converse from a transversal to actual membership
requires a maximum family. The finite masks, implementations of AP testing,
incidence proof, starred argument, numerical results and equality
classification are outside the kernel proof.

## Reproduction

Run in the repository root with the pinned toolchain available. We used
a checkout-local toolchain, project dependencies and a local cache.

```sh
set -euo pipefail
mkdir -p runs
export LEAN_NUM_THREADS=3
lake exe cache get
lake build
lake env lean Verify.lean 2>&1 | tee runs/verify.log
python3 -OB problem272/audit_lean.py runs/verify.log
```

[audit_lean.py](audit_lean.py) checks this source layout's namespace stack,
including dotted names and declarations written inside nested namespaces.
It requires an exact match between these declarations, the commands in
the importing file and the printed dependency reports. It rejects any
axiom outside `propext`, `Classical.choice` and `Quot.sound`.
This parser is an additional manifest check. The importing Lean run is
the proof dependency check.

The inherited answer and theorem placeholders in the upstream 272 file
remain byte-for-byte unchanged. No new declaration imports their conclusions
as a hypothesis. The pre-existing 137 and 963 files contain placeholders
and generate build warnings. Neither file was edited.

## Diagnostics

An initial fetch and build ran out of disk space. After relocating the local
toolchain and dependency caches and rebuilding incomplete artifacts, the
cache retry decompressed all 8,690 entries. An early attempt to import
Verify before dependencies finished failed on the missing 137 module.
The subsequent 8,995-job build included Graph. A fresh build with both new
roots was then required for the final audit.

There is also a reduced-import replay, `bash problem272/check_compact.sh`.
It verifies the exact upstream file hash and extracts the definition block
before the inherited placeholders. It imports the pinned AP definition and
a small Mathlib subset, concatenates the two local proof files after removing
only their respective import lines, and imports that result from a separate
file. All 19 declarations passed that [secondary audit](evidence/compact.log).
This run is independent of the upstream open answers.

For negative tests run `python3 -OB problem272/test_audit_lean.py -v`.
This requires rejection of a repeated record, a dropped nested name,
a placeholder dependency, an extra axiom, a Lean error and an empty log.
