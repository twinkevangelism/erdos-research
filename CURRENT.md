# Active project · Graph counterexamples

**If you are resuming this repo, start here.** The maintainer is looking for
one independently checkable graph refuting a conjecture in [Written on the
Wall II](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/).
The repository retains its historical name. The maintainer's Erdős searches
are paused. Existing [collaborator work on #272](https://github.com/twinkevangelism/erdos-research/pull/17)
remains independent and should not be overwritten.

**Tracking** · [Issue #19](https://github.com/twinkevangelism/erdos-research/issues/19)
· [Definitions and search strategy](counterexamples/README.md)
· [Order-13 evidence](counterexamples/ORDER13.md)
· [SAT prototype and certificate](counterexamples/SAT.md)
· [Checked SAT batch](counterexamples/SAT_BATCH.md)
· [Streamed certificates and frontier](counterexamples/SAT_STREAM.md)
· [December 17 search](counterexamples/DEC17.md)
· [Order-14 frontier](counterexamples/ORDER14.md)
· [Erdős handoff](HANDOFF.md)

## Work queue

| Priority | Target | Next useful step |
| --- | --- | --- |
| 1 | **WOWII 189**. A graph without a Hamiltonian path satisfying the even-distance bound. | Next search after the negative 199 pilots: use the same path checker on new 12-vertex families, with a written bounded plan first. Order 12 remains open here for this target. The induced-tree pruning for 199 is invalid for 189. |
| 2 | **WOWII 199**. A graph without a Hamiltonian path whose largest induced tree has at most connectivity plus two vertices. | Checkpoint: order-14 connectivities 1, 2 and 5 completed with no candidate. Connectivity three resumes at **91529** and connectivity four at **88981**, after [512 independently checked exclusions](counterexamples/SAT_STREAM.md). The streamed runner removed the measured batching bottleneck; no new mathematical lead emerged. Both full cases remain incomplete. Preserve these resume points while trying 189. |
| 3 | **WOWII 133**. A four-cycle-free graph violating the induced-path bound. | Explore small-radius graphs. Use the independent path controls first. |

## Resume in one minute

From the repository root, run the quick checks or the complete deterministic
replay. Python 3.11+ and a C++20 compiler named `g++` are sufficient.

```bash
python3 -BOO counterexamples/test_screen.py
python3 -B counterexamples/screen.py counterexamples/k5_7.json
python3 -BOO counterexamples/verify_order14.py
```

The example is a near miss for 189 and 199. An empty candidate list is
expected. The [two-vertex pilot](counterexamples/PILOT.md) already
covered five fixed cores. Repeating it is useful for validation only.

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
