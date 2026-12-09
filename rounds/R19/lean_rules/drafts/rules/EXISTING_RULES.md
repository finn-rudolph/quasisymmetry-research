# Proposed additions to the existing rules

Drafts for the user, who edits `rules/`: what the existing files would need for the Lean lanes.

## `rules/ORCH.md`: a new section after "A lane's life"

```markdown
## Lean lanes

Rules: `rules/lean/`; conventions and the check: `lean/README.md`; commands: `HOWTO.md`, Lean.

- Briefs from `rules/templates/LEAN_BRIEF.md`, without a brief writer. A statement and its proof come from different
  lanes.
- Careful reviews (Opus) for (N), its definitions and the statements the user marks; ask the user about a statement
  that will stay an assumption of the final theorem. Light reviews, in batches, for the rest. Skip the proof referee
  when the check passes, no new `sorry` lemma is left and the lane reports no GAP.
- The register `lean/STATEMENTS.md` is yours. On FAITHFUL, write the file's sha256 into its row; for (N) only with
  the user's go. A frozen careful row is reopened only with the user's go.
- Merge a Lean lane's worktree only when `lean/check.sh` passes and no frozen file changed.
```

## `rules/COMMON.md`, "Running code on the workstation": done (8 Dec)

## `rules/CLUSTER.md`, "Partitions and limits"

After the `mit_normal` line: "Lean cluster lanes run there: the agent inside one 12 h job, which pushes its branch to
GitHub, so that it needs no Duo session (`HOWTO.md`, Lean)."

## `rules/BRIEF_REPO.md`

Nothing: Lean lanes get their brief from `rules/templates/LEAN_BRIEF.md`, without a brief writer.

## `rules/COMMON.md`, "Evidence levels"

After "proved": "A Lean proof is checked by the kernel; it proves a graph fact as far as the review of its
statement reaches (its tier in `lean/STATEMENTS.md`)."
