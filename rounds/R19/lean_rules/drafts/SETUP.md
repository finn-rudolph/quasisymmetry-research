# Setup for the Lean lanes (orchestrator)

What has to exist before the first Lean lane, and before the first cluster lane. Done items move into
`swarm/ORCH/HOWTO.md`, Lean; then this file is obsolete. Done already: `lean/` (the user, 8 Dec, commit 4e8e4b7).

## Before the first lane

1. **Lakefile.** `[leanOptions]` with `autoImplicit = false` and `relaxedAutoImplicit = false`. A submodule glob, so
   that `lake build` builds every file under `QS/`: test it with a file that `QS.lean` does not import. Add
   `scratch/` to `lean/.gitignore`. Create the directories of `lean/README.md`, Layout.
2. **`swarm/sw lean <ID> <command>`.** The same as `sw run` (a scope in `swarm.slice`, `SW_MEM_GB`, `SW_TIMEOUT`,
   `taskset` on the ID's cores, the "killed for memory" message), but it runs `lake`, `lean`, `lean-beam` or
   `lean/check.sh` with `$HOME/.elan/bin` on the path, from the `lean/` directory of the checkout it is called in
   (a worktree's own). Test it from a Codex agent as well: careful reviews of Claude's statements are Codex's.
3. **Memory.** Through `sw lean`, compile a file with the imports the definitions of (N) will need (for instance
   `Mathlib.Analysis.InnerProductSpace.PiL2`, `...Calculus.FDeriv.Basic`, `...Calculus.ContDiff.Basic`,
   `...Calculus.Gradient.Basic`, `...Calculus.VectorField`, `...InnerProductSpace.Harmonic.Basic`,
   `Mathlib.LinearAlgebra.CrossProduct`). Record the peak resident memory and the time; then whether it finishes
   under caps of 2 and 3 GB, and `import Mathlib` under 3 and 4 GB. Lean maps `.olean` files into memory, and the
   kernel can drop such pages under a cap, so a cap below the peak may work, only slower. With the desktop taking
   about 11 GB, this decides whether a Lean lane can run on the workstation at all. Write the numbers into
   `HOWTO.md`, Lean.
4. **Worktrees.** A fresh worktree gets `lean/.lake/packages` as a reflink copy, as `lean/` did, then `lake exe
   cache get`. Test that it builds without network, and put the command into `HOWTO.md`.
5. **`lean/check.sh`**, from `lean/README.md`, The check. Test it on planted errors: a `sorry` in `QS/Defs/`, an
   `axiom`, `native_decide`, `#exit`, an edited frozen file, a file without a register row. Each must fail; a clean
   toy file must pass. Test the blind packet. Test `lake comparator` on a toy challenge: `bwrap` runs here (a
   trivial test, 8 Dec), the comparator is untested.
6. **`lean/STATEMENTS.md`** with its header, and the first rows: the definitions of (N), (N) and its witnesses,
   all `careful (N)`.
7. **The first brief**, from `rules/templates/LEAN_BRIEF.md`: one statement lane for the definitions of (N), (N)
   and the witnesses, with small proofs allowed for the witnesses (the user, 8 Dec).

## Before the first cluster lane

1. **Toolchain.** elan and Lean v4.36.0 in the cluster home (or pool, if the quota is tight); a checkout with
   `lean/`; `lake exe cache get` on the login node, since compute nodes may have no internet.
2. **Agent.** Claude Code (or Codex) in the cluster home. Which credentials go to the cluster is the user's call
   (the API key of the monthly credits, or a login); a file only the user can read, never in the repository.
3. **Network.** A test job of a few minutes: do compute nodes reach the model's API and GitHub?
4. **Push.** A credential on the cluster that can push to this repository only (a deploy key with write access):
   the user's go. Without it the lane's branch comes back over ssh, which needs a Duo session.
5. **Job script** `swarm/ORCH/cluster/lean_lane.sbatch <ID> <model> <hours>`, on `mit_normal` with 8 cores and 32
   GB (ample: `import Mathlib` needs 6.6 GB). It makes a worktree on scratch from `origin/swarm` on branch
   `lean/<ID>`, gives it Mathlib's files, and starts the agent headless with the usual lane prompt, plus "you run on
   the cluster". A loop pushes the branch every 15 minutes and at the end, and refuses a commit that contains the
   cluster user name or a cluster home path (the patterns of `rules/CLUSTER.md`). Like `independent_lane.sh`, it
   stops the agent at its time limit with one final turn, and ends well before 12 h.
6. **Watching.** The watcher and `sw status` read a cluster lane's status line from `origin/lean/<ID>` after a
   `git fetch`, with no Duo session needed. Messages go into `swarm/<ID>/INBOX.md` on `swarm`, pushed.
7. **Rights.** The agent runs with the user's cluster rights, so it could delete files or submit jobs. Its rules
   forbid both; also turn on Claude Code's own sandbox if it works on the nodes.
8. **`bwrap`** on the cluster: test it. Without it the comparator runs on the workstation, or on the cluster with
   `--inadvisably-no-sandbox`. That is acceptable at milestones (our agents can be careless, not malicious), but
   not for the final check of (N).
9. **A 20-minute toy lane** through the whole chain before a real one.

## Decisions for the user

- Open: which version of (N); the eight-row (T*) or the four-row (T*_4). The first lane needs only the first.
- To confirm: the user reads (N) (with `N_for_the_user.md`) before it is frozen; the credentials and the push key
  on the cluster.
- Decided (8 Dec): small proofs in R19, for the witnesses; `lean/` at the repository root.
