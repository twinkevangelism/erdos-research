# One-profile SAT experiment

Issue 19. Query the first unresolved order-14 connectivity-three matrix
at ordinal 91256. Add an explicit query mode that outputs a matrix,
without any claim that its graph completions were searched.

Use Boolean variables only for edges among the rows. The cross graph
and independent columns are fixed. Encode minimum degree and the
established pair restrictions. Inspect each satisfying model directly.
A forbidden induced tree learns a clause changing its internal edges.
A disconnected vertex cut learns a clause demanding a crossing edge.
A spanning path learns a clause removing at least one row edge it uses.

Allow 120 seconds and at most 1000 refinement steps. A candidate must
pass the independent definition-level checker. An UNSAT answer alone
is recorded as unverified. If it is fast, construct a separate DPLL
proof over the generated clauses with a 60-second cap. Check every
learned clause from its graph witness and every proof step independently.
Use small CNF and graph controls before relying on the result. Keep
the existing search defaults and archived counts unchanged.
