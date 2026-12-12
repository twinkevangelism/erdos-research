# Reproducing the order-41 proof package

Run from a fresh checkout of the private review branch, using
the revision under review. The checkout already includes proof
certificates and the small graph catalogues. The archive builds
no counterexample search and requires no LP or SAT search runs.

## System prerequisites

The recorded Linux setup used GCC 14.2.0, Python 3.13.5,
PySAT 1.9.dev25, nauty 2.8.9 and Lean 4.33.1. Use a C++20
compiler available as `g++`, GNU `timeout`, `realpath`,
`git`, and the normal Unix utilities. Use Elan on PATH and keep
the checked-in `lean-toolchain` and `lake-manifest.json`. The
Lean dependency cache takes several gigabytes.

Install nauty using your package manager, or build geng from
[the nauty distribution](https://pallini.di.uniroma1.it/).
The executable is typically called `nauty-geng` or `geng`.
Supply its executable path to the verifier.

Set up Python and the Lean cache from the repository root.

```bash
mkdir -p .scratch
python3 -m venv .scratch/review-venv
. .scratch/review-venv/bin/activate
python -m pip install python-sat==1.9.dev25
lake exe cache get
```

Prepare the RUP checker and the exact external proof source.
These clones stay in the review workspace.

```bash
git clone https://github.com/marijnheule/drat-trim.git .scratch/drat-trim-review
git -C .scratch/drat-trim-review checkout --detach 2e3b2dc0ecf938addbd779d42877b6ed69d9a985
gcc -D_GNU_SOURCE -std=c99 -O2 .scratch/drat-trim-review/drat-trim.c \
    -o .scratch/drat-trim-review/drat-trim

git clone https://github.com/SanskarX10/palomar-erdos151.git .scratch/palomar-review
git -C .scratch/palomar-review checkout --detach 71e8ad9a24d8239e4a28acc28155cf387be6a9dd
```

## Run

For a nauty installation using `nauty-geng`, the commands are:

```bash
geng="$(command -v nauty-geng)"
drat=.scratch/drat-trim-review/drat-trim
palomar=.scratch/palomar-review
bash problem151/verify_order41.sh --check "$geng" "$drat" "$palomar"
set -o pipefail
bash problem151/verify_order41.sh "$geng" "$drat" "$palomar" |& tee .scratch/order41-review.log
```

Preflight checks the input paths, Python version and package,
external revision, and whether Lean is available. Full replay
regenerates the sparse catalogue and the canonical profile
list, replays the exact weighted and RUP certificates, confirms
zero open profiles, runs the Lean build and axiom audits, and
checks the clique-five catalogue input. The Palomar sources are
copied from the pinned Git tree into a disposable directory.
The external checkout is only read, and any existing local
Lean build products there are irrelevant to this replay.

Expect three main checks.

- The clique-four stage reports `92 → 90 → 17 → 13 → 12 → 10 → 8 → 4 → 0`
  and audits all 89 named #151 Lean reductions, including 18 nested
  names, plus the three #137 and #963 results in the same log. Keep
  `problem151/root_axioms.txt` in sync with reviewed source declarations.
  Run `python3 problem151/test_check_axioms.py` to check the inventory
  and exercise rejection of malformed reports.
- The clique-five attachment check reports zero pair-compatible
  triples for the degree-three order-17 extension.
- The external theorem and order-41 adapter report only
  `propext`, `Classical.choice` and `Quot.sound` and pass
  the axiom audit.

The unified script exits on a failed stage. On a slower host,
a wall timeout indicates incomplete replay. Use the exact
stage in the log to distinguish a time cap from a proof
rejection. Earlier recorded runs took roughly ten minutes for
the clique-four verifier while sharing resources with a Lean
build, and longer for the complete external Lean rebuild.

## Build the manuscript

From this directory, use `tectonic order41.tex` or run
`pdflatex -halt-on-error order41.tex` twice. The source
includes its bibliography and uses standard LaTeX packages.
The generated PDF is a review artifact.

## Consolidation checks

The two preflight paths, including rejection of an incorrect
external revision, and the finite profile and clique-five
certificate stages were tested on a tracked-file snapshot
without a local build directory. The tested host supplied its
existing pinned tool installations. The full clique-four run
and local rebuild of the external Lean theorem and adapter
are recorded in the preceding audit checkpoint. The new
combined entry point was checked at preflight and its finite
stages were rechecked. The full combined run was not repeated
during this consolidation pass.

## What the replay establishes

The programs check finite evidence against regenerated inputs.
The written arguments in [the audit](../../problem151/AUDIT.md)
justify why those inputs cover all cases. Published Ramsey
theorems and catalogue counts remain dependencies. The final
Lean declaration takes the written higher-clique exclusion
and the published Ramsey upper bounds as explicit hypotheses.
See [the reviewer brief](REVIEW.md) for the exact division of
work and the questions left for human review.
