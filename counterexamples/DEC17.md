# December 17 bounded continuation

**Later update.** The [SAT certificate](SAT.md) and
[32-profile batch](SAT_BATCH.md) advance connectivity three to 91273
and connectivity four to 88725. The table below preserves the recovered
search checkpoint; use [CURRENT.md](../CURRENT.md) for resume points.

Resume [issue 19](https://github.com/twinkevangelism/erdos-research/issues/19)
with the unchanged search from cf7e9d7. The
[plan](PLAN_DEC17.md) allows at most 300 seconds of wall time per case,
one process each, using GCC 14.2.0 and the existing C++20 flags.
The quick graph controls and all 550,048 cached-path witness checks
passed before the runs. There is no new mathematical restriction
or search implementation in this checkpoint.

The source file SHA-256 is
`75efca60d62c859af2b92f291c9ebdc0e0f61c5f01f84ebddcc7a07561caf559`.
The upstream WOWII 199 declaration remained marked research open at
Formal Conjectures revision
`3a6005d74abb1d3a8ec76a1a302c782f7d92b0c9`.

All runs use order 14 and the options `--row-symmetry`,
`--all-path-starts`, `--guided-paths`, `--prefix-connectivity`,
`--possible-connectivity` and `--learn-paths`. There is no random seed.

The initial target was profile 100000. Neither case reached it within
the planned budget. The server restart interrupted the drivers before
they could save their ledgers. The underlying searches continued under
their existing 299-second timeout wrappers, and their progress logs
survived. The final exit codes are unavailable and are recorded as null.
The stdout logs were empty, with no candidate or completion line.

The [recovered manifests](evidence/dec17/) therefore certify only
the completed prefixes in the final saved heartbeats. They do not
assert successful completion of either requested range. Profiles
started after those positions remain unresolved.

| Connectivity | Prior resume point | New resume point | Additional completed profiles | Full domain |
| ---: | ---: | ---: | ---: | --- |
| 3 | 60,025 | **91,256** | 31,231 | [0,929244) |
| 4 | 67,000 | **88,709** | 21,709 | [0,718573) |

Thus 52,940 additional incidence profiles have recorded exclusions
under the existing coverage argument. No counterexample was recorded.
The entire order-14 cases remain open.

The range lengths and progress identities were checked independently
against [the matrix counts](burnside.py). This continues the earlier
computational evidence under its written coverage argument. It does
not resolve the unrestricted conjecture.


To resume, follow the build and option instructions in
[ORDER14.md](ORDER14.md#unfinished-pilots), adding the optional
cache flag. For connectivity three use the arguments
`14 3 --profile-range 91256 929244`.
For connectivity four use
`14 4 --profile-range 88709 718573`.
Keep the same canonical profile ordering and capture the process
exit status as well as the progress log. No searches remain running.
