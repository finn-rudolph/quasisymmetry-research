# Lean statement lane X325 · the statements of X313's shorter ending

**Rules:** `rules/lean/STATEMENT_LANE.md`, with the paths of `lean-pressure/README.md`: write in `lean-pressure/` and
`swarm/X325/`; `statements/X.md` there means `lean-pressure/statements/X.md`.

**Statements** (all careful). The list, names and order are those of the
[plan](../../rounds/R25/X313_ending/plan.md) §3. The sources are X313's drafts
([ProjectedPressureRows](../X313/statements/ProjectedPressureRows.md),
[DefiniteReduction](../X313/statements/DefiniteReduction.md), [ClockAndCubicP5](../X313/statements/ClockAndCubicP5.md)),
its [result](../X313/result.md), [route](../X313/route.md) and [REVIEW](../X313/REVIEW.md).
1. **Now:** D1 (the conic of type 1, 2 or 4/3, with its link to the frozen `HasConicOn`), D2 (the allowed lower
   wave), and 26C.
2. **When NL1a lands:** D3 (slots), D4 (Π), 19π, 23F, 23H and 29′. NL1a is the statement-level deliverable of lane X324.
3. **When NL2a lands:** 25E, 25C and 26′. NL2a is the statement-level deliverable of lane M329.

Until NL1a and NL2a land, you may draft items 2 and 3 from X313's drafts. The orchestrator writes to your
`INBOX.md` when either lands.

Further sources:
- the frozen 19, 23, 25, 26, 29 and 30 and the frozen Defs: the [register](../../lean-pressure/STATEMENTS.md) and
  `lean-pressure/statements/`;
- M279's `REVIEW.md`, Important 1, on branch `M279`.

**Decisions already taken** (the user, 21 Dec):
- X313's shorter ending is formalized now. Proof writers start as soon as statements freeze. Take the time the
  statements need: there is no deadline.
- 19π's statement must not depend on how it is proved: route (b) is planned, with route (a) as the fallback.
- 23F, 23H and 19π assume `CompatibleOn` (b₀₃ = 0), as 29 does.
- 19 stays as it is. 30's statement is unchanged. Every frozen row stays unchanged: where a frozen statement looks
  wrong, report it; do not work around it.
- 23, 25, 26 and 29 are retired only at the end, after the new route passes the integrated check.
- **Witnesses:** in English, in the statement pages, for now. Lean witnesses come later, before anything old is
  retired.
- A fresh **Fable xhigh** careful reviewer reviews the statements, and the orchestrator freezes them on FAITHFUL.
  Commit D1, D2 and 26C as a first batch and say so in your status line: their review starts while you continue.
- No local clean build: build only your own targets from the cache.

**Small proofs:** the lemma linking D1 to `HasConicOn`.

**Setup:** cores 8-9, memory 4 GB, worktree `~/Code/mhd_wt/X325`, time limit 5 h from the start in
`rounds/R25/LANES.md`.
