# Brief template: Lean lane

The orchestrator fills in the brackets and writes the result to `swarm/<ID>/BRIEF.md`; no brief writer is needed.

---

# Lean <statement | proof> lane <ID>: <short name>

**Rules:** `rules/lean/<STATEMENT_LANE | PROOF_LANE>.md`.

**Files:** <rows of `lean/STATEMENTS.md`: Lean name, file, natural-language source (file, section, graph id),
review tier with the user's mark>.
<Proof lane: the natural-language proof (blueprint section or files).>

**Decisions already taken:** <the user's choices that bear on these statements, with dates>.

**Small proofs:** <none | witnesses | as listed>. <Statement lanes never prove the statements they write.>

**Setup:** model <model>, cores <a-b>, <workstation, memory share <n> GB | cluster job on mit_normal>, worktree or
branch <name>, time limit <hours> from <start>.
