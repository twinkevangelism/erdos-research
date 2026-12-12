# Windows onboarding

Use Ubuntu on WSL 2 for the full workflow. The search scripts use GCC, Bash,
Python and GNU `factor`. If you already have native Windows Git, Codex and Lean,
you can use them for Lean work and run the computational reproductions in WSL.

## Set up Ubuntu on WSL

If WSL is missing, open PowerShell as administrator, run the following, and
restart if prompted. Open Ubuntu and create your Linux user. If WSL is already
installed, check the distribution with `wsl -l -v`. [Microsoft WSL installation guide](https://learn.microsoft.com/en-us/windows/wsl/install)

```powershell
wsl --install -d Ubuntu
```

Run the remaining WSL commands in Ubuntu. Keep the working copy in your Linux
home directory, for example `~/projects`. Linux Git, Lean, and Codex run in that
environment using their own configuration. [Codex on WSL](https://learn.chatgpt.com/docs/windows/wsl)

```bash
sudo apt update
sudo apt install git gh curl ca-certificates build-essential python3 coreutils
```

Install Elan inside Ubuntu if needed, then install Codex CLI there using the
official Linux instructions. [Lean manual installation](https://lean-lang.org/install/manual/), [Codex CLI installation](https://github.com/openai/codex#quickstart)

```bash
curl -fsSL https://elan.lean-lang.org/elan-init.sh | sh
source ~/.elan/env
elan --version
git --version
gh --version
codex --version
g++ --version
python3 --version
factor 60
```

## Sign in and clone

Cloning this public repository requires no sign-in. For contributions, use your own GitHub account.
Run `gh auth login --hostname github.com --git-protocol https --web` and
complete the browser prompt. Then run `gh auth setup-git` and
`gh auth status`. Sign in to Codex with your own account when it prompts.
Set a Git author name and email if they are missing. A GitHub-provided
noreply address is fine. [GitHub CLI sign-in](https://cli.github.com/manual/gh_auth_login)

Run the clone and Lean commands in the environment you
selected for Lean work.

```bash
mkdir -p ~/projects
cd ~/projects
git clone --origin private-research https://github.com/twinkevangelism/erdos-research.git erdos-research
cd erdos-research
git config user.name "Your Name"
git config user.email "your-address"
lean --version
```

## Build and verify

Elan selects the checked-in Lean version from `lean-toolchain` when you run
`lean` or `lake` inside the clone. Keep the checked-in dependency revisions.
The first build downloads dependencies and can take substantial time and disk
space. Use Mathlib's cache to speed it up.

```bash
lake exe cache get
lake build
lake env lean Verify.lean
```

The last command reports axioms for the verified declarations. Each must
use only `propext`, `Classical.choice` and `Quot.sound`. Lean may warn about
the inherited open conjectures. If you use native Windows, the same three
`lake` commands run from PowerShell in the native clone with Elan on PATH.
The Ubuntu shell instructions below apply to reproducing the searches.

On Ubuntu, `bash verify.sh` runs the combined Lean and verifier checks. See [the integration guide](INTEGRATION.md) for the separate certificate replays.

For a #137 computational smoke check, build the generator beside the Python
checker in the repository root. The generator executable is ignored by Git.

```bash
g++ -std=c++20 -O3 -pthread erdos137_triples.cpp -o erdos137_triples
python3 check_erdos137_triples.py
```

Expect 199,998 triples checked through endpoint 200,000. For the full #137 run,
use the commands in the [#137 report](problem137/README.md) from the root of your clone.
For #963, run the following from the root. See the [#963 report](problem963/README.md)
for the expected output and the longer heuristic sweep.

```bash
cd problem963
g++ -std=c++20 -O3 -pthread parity.cpp -o parity
g++ -std=c++20 -O3 -pthread audit.cpp -o audit
./parity
./audit
cd ..
```

Start `codex` from the repository root on the task branch. Give it the issue
number and assigned scope from the [collaboration workflow](COLLABORATION.md).
