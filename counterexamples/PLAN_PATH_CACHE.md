# Bounded path-cache experiment

Issue 19. Keep all existing defaults. Add optional learning from the
explicit spanning paths found by the bounded shortcut. Store the set
of internal row edges used by each path, clearing the cache for each
new incidence matrix. Cross edges stay fixed within that matrix.
Any graph containing the stored row-edge set already has that path.
Keep at most 256 certificates and remove dominated supersets.

Test the witnesses against an independent endpoint DP on small graphs,
including cache reuse and reset. Run the existing default controls.
Benchmark the order-14 connectivity-four prefix [0,2000) with all current
pruning options, once without and once with learning. Cap each at
120 seconds, one process per run, no seed. Preserve a failed speed
experiment honestly. No wider search is planned in this pass.

The initial prefix is too fast to measure reliably and does not change
branch counts. Also compare [66000,67000), near the latest stalled
connectivity-four checkpoint, with the same 120-second cap per run.
Measure milliseconds and keep this as the final benchmark of this pass.
