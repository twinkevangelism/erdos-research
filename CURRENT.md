# Active project · Graph counterexamples

**If you are resuming this repo, start here.** The maintainer is looking for
one independently checkable graph refuting a conjecture in [Written on the
Wall II](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/).
The repository retains its historical name. The maintainer's Erdős searches
are paused. Existing [collaborator work on #272](https://github.com/twinkevangelism/erdos-research/pull/17)
remains independent and should not be overwritten.

**Next task: refresh the finite-counterexample shortlist.** All three
initial targets have negative checkpoints, including [133 through order 14](counterexamples/C4FREE133.md).
Preserve them below; do not repeat completed searches.

**Tracking** · [Issue #19](https://github.com/twinkevangelism/erdos-research/issues/19)
· [Definitions and search strategy](counterexamples/README.md)
· [Order-13 evidence](counterexamples/ORDER13.md)
· [SAT prototype and certificate](counterexamples/SAT.md)
· [Checked SAT batch](counterexamples/SAT_BATCH.md)
· [Streamed certificates and frontier](counterexamples/SAT_STREAM.md)
· [WOWII 189 twin-class search](counterexamples/BLOWUPS189.md)
· [WOWII 133 through order 14](counterexamples/C4FREE133.md)
· [December 17 search](counterexamples/DEC17.md)
· [Order-14 frontier](counterexamples/ORDER14.md)
· [Erdős handoff](HANDOFF.md)

## Work queue

| Priority | Target | Next useful step |
| --- | --- | --- |
| 1 | **Refresh the shortlist** | Read current exact statements and primary references; shortlist at most ten open finite-counterexample questions and rank three. Prefer a new mechanism or tractable witness size. Write a bounded plan before implementing another search. |
| 2 | **WOWII 133 checkpoint** | [Computationally checked through order 14](counterexamples/C4FREE133.md): 9,672,232 connected C4-free representatives, every path certificate independently verified. Enumeration completeness relies on nauty. The full conjecture remains open; do not start order 15 without a new plan. |
| 3 | **WOWII 189 checkpoint** | [Completed twin-class family](counterexamples/BLOWUPS189.md): 3,311,616 order-12 descriptions, no candidate. This covers partitions into at most six twin classes. Full order 12 remains open; any return should target a new family. The induced-tree pruning for 199 is invalid for 189. |
| 4 | **WOWII 199 checkpoint** | Order-14 connectivities 1, 2 and 5 completed with no candidate. Connectivity three resumes at **91529** and connectivity four at **88981**, after [512 independently checked exclusions](counterexamples/SAT_STREAM.md). Both full cases remain incomplete. Preserve these resume points during the shortlist refresh. |

## Resume in one minute

From the repository root, run the archived-ledger and small-control audit.
Python 3.11+ and a C++20 compiler named `g++` are sufficient; these quick
checks do not require nauty or regenerate the large witness streams.

```bash
mkdir -p counterexamples/runs
g++ -O3 -std=c++20 -Wall -Wextra -Wpedantic -Werror counterexamples/search133.cpp -o counterexamples/runs/search133
g++ -O3 -std=c++20 -Wall -Wextra -Wpedantic -Werror counterexamples/verify133.cpp -o counterexamples/runs/verify133
python3 -BOO counterexamples/check133.py --replay counterexamples/evidence/c4free133
python3 -BOO counterexamples/test133.py
python3 -BOO counterexamples/test_screen.py
```

For full witness regeneration use [C4FREE133.md](counterexamples/C4FREE133.md).
The earlier [two-vertex pilot](counterexamples/PILOT.md) already covered
five fixed cores; repeating it is useful for validation only.

## Handoff protocol

- Work in `counterexamples/`. Fetch the shared main branch and check issue
  #19 for independent assignments before starting. Keep generated files in
  `counterexamples/runs/` and small replay records in `counterexamples/evidence/`.
- Record the finite domain, controls and CPU budget before a new run. Use
  one worker for pilots. Preserve incomplete or interrupted results as such.
- Save a potential witness immediately, with its exact edge list, graph
  order, generator, parameters and seed. Verify by an independent algorithm
  against the linked Lean statement before claiming a disproof.
- Update this page and issue #19 when the frontier changes. Do not treat
  old Erdős plans as current tasks. Do not edit a collaborator's branch.
