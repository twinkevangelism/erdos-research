# Research collaboration

**Start with [CURRENT.md](CURRENT.md) and [issue #19](https://github.com/twinkevangelism/erdos-research/issues/19).** The active maintainer project is finding finite graph counterexamples. **Refresh the shortlist next:** 133 is computationally checked through order 14, and 189/199 have bounded negative checkpoints. Preserve these results; code and evidence live in [counterexamples/](counterexamples/).

The maintainer’s [Erdős campaign](HANDOFF.md) is paused. Existing collaborator work on [draft #17](https://github.com/twinkevangelism/erdos-research/pull/17) remains independent.

See [archived research status](RESEARCH.md), [Windows onboarding](WINDOWS.md) and
the [proof and search standards](AGENTS.md). Use the Git remote named
`private-research` for collaboration. On the original Linux checkout, `origin`
is the existing #137 archive remote. **The shared repository is public.**
The name `private-research` is a historical Git alias. Check the destination
before pushing and keep unpublished research in an appropriately private checkout.

## One issue and branch per task

1. Record the problem number, exact statement, scope, task owner and intended
   output in an issue in the shared repository. Claim a distinct task before
   launching Codex. Two people can work on the same problem by agreeing on
   separate changes, such as a search implementation and an independent checker.
2. Start from the current shared `main` and name the branch after the task.

   ```bash
   git fetch private-research
   git switch --no-track -c research/963-audit-yourname private-research/main
   codex
   ```

   Give Codex the issue number, assigned files, intended evidence, and compute
   budget. Ask it to read `AGENTS.md`, work on the assigned branch, verify its
   work, and stop for local review before publishing. Start it from the root so
   it picks up the shared instructions. Use separate clones or a separate worktree
   per branch whenever multiple sessions run on the same machine. [Codex project instructions](https://learn.chatgpt.com/docs/agent-configuration/agents-md)

3. Commit explicitly selected files. Push your task branch to `private-research`
   after reviewing its diff, then open a draft pull request against `main` in the
   shared repository. In the commands below replace `OWNER/REPO` with the
   approved destination.

   ```bash
   git status --short
   git diff --stat private-research/main...HEAD
   git push -u private-research HEAD
   gh pr create --repo OWNER/REPO --base main --head "$(git branch --show-current)" --draft
   ```

4. Put discoveries in versioned notes and link them from the issue or PR.
   Use a handoff with the exact claim, evidence status, relevant definition or
   declaration, files and commit, reproduction commands, bounds and results,
   independent checks, and the next unresolved step. Push a checkpoint if the
   other researcher needs your code or notes before review.
5. The other researcher fetches the branch, reproduces the result and records
   any discrepancies in the PR. Merge after review, including the Lean build and
   axiom report for proof changes and the coverage and audit evidence for search
   claims. Bring other branches forward from the shared `main` by merging
   `private-research/main` after fetching. Coordinate edits to common files or
   dependency pins in the issue.

## Publication checks

Check the staged files and reachable history for credentials, private identifiers
beyond the intended Git author metadata, and unrelated files before publication.
Review the diff for subsequent task branches as well. Use personal authentication
on each machine and keep tokens and Codex session data outside the repository.
