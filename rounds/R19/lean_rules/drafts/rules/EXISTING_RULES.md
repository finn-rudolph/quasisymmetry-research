# Proposed additions to the existing rules

Drafts for the user, who edits `rules/`. The Lean rules (`rules/lean/`) say themselves which parts of `LANE.md` and
`REFEREE.md` they replace; what follows is what the existing files would need.

## `rules/ORCH.md`: a new section after "A lane's life"

```markdown
## Lean lanes

Rules: `rules/lean/`; the project's conventions and its check: `lean/README.md`; commands: `HOWTO.md`, Lean.

- **The register** `lean/STATEMENTS.md` is yours: rows for planned and written files, the user's marks, freezes.
- **Review tiers.** Careful for (N) and every definition it uses; for any other statement only when the user marks
  it: write the mark into the register with the date. Ask the user whether to mark a statement that will stay an
  assumption of the final theorem, and one that a light review finds hard to read.
- **Writers and provers.** Every statement in `lean/QS/Statements/` is written by a statement lane and proved by a
  different lane. A step whose form must not change becomes a statement of its own, written by a statement lane.
- **Order.** The definitions of (N) and (N) itself first, by one lane; lanes that build on them start once they are
  frozen.
- **Briefs** from `rules/templates/LEAN_BRIEF.md`, without a brief writer.
- **Referees.** A careful review by the other model family than the writer. A light review takes a batch. The proof
  referee may be skipped (`rules/lean/PROOF_REFEREE.md`, last paragraph).
- **Freezing.** On FAITHFUL (for (N), also on the user's go after reading `N_for_the_user.md`): the file's sha256
  into the register, commit. A frozen file changes only by reopening its row, with the user's go if it is careful.
- **Merging.** Merge a Lean lane's worktree or branch only when `lean/check.sh` passes on it and the diff touches no
  frozen file.
- **Where.** On the workstation, Lean runs through `swarm/sw lean` within a memory share (the measured needs:
  `HOWTO.md`, Lean); two Lean lanes side by side only if their shares fit. A cluster lane runs inside a 12 h job on
  `mit_normal` (`HOWTO.md`); submit it early, the queue can take days. The 5 h time limit holds unless the user
  extends it; the job's 12 h is the ceiling.
```

## `rules/COMMON.md`, "Running code on the workstation"

After "Every computation runs through `swarm/sw run` ...": "Lean runs through `swarm/sw lean <ID> <command>`, with the
same caps (`lean/README.md`)."

## `rules/CLUSTER.md`, "Partitions and limits"

After the `mit_normal` line: "Lean cluster lanes run there: the agent inside one 12 h job, which pushes its branch to
GitHub, so that it needs no Duo session (`HOWTO.md`, Lean)."

## `rules/BRIEF_REPO.md`

Nothing: Lean lanes get their brief from `rules/templates/LEAN_BRIEF.md`, without a brief writer.

## `rules/COMMON.md`, "Evidence levels"

After "proved": "A Lean proof is checked by the kernel; it proves a graph fact as far as the review of its
statement reaches (`rules/lean/PROOF_REFEREE.md`)."
