# Lean statement lane X99: checkers for series at a place and weighted leading forms (kinds 10 and 11)

**Rules:** `rules/lean/STATEMENT_LANE.md` (with `rules/COMMON.md`, `lean/README.md`).

**Sources:** S5's inventory `rounds/R19/formalization_plan/certificates.md`, kinds 10 and 11 and "Requirements";
`plan.md` there, track C, item 4 (C4). The Python format and checker: `swarm/M152/FORMAT.md` (Charts; Steps, among
them `expect`; What the checker does not check; Negative controls), `swarm/M152/check.py`, `swarm/M152/controls.py`;
M155's extension `swarm/M155/FORMAT_M155.md` (§1, §2 twisted jets, §4, §5), `swarm/M155/check.py`. The clauses these
charts rest on: `swarm/M152/lemma.md` and `swarm/M155/lemma_addendum.md`, now frozen as K2's place-lemma statements
(`lean/statements/PlaceLemma.md`; `QS/Defs/Places.lean`, `QS.PlaceStatic`, `QS.PlaceLeading`, `QS.PlaceRegular`,
`QS.PlaceTwisted`, `swarm/M174/result.md` and `REVIEW.md`). The models for checkers and their statements: M169's
format (`swarm/M169/result.md`, `lean/QS/Defs/CertPoly.lean`, `CertCheck.lean`, `lean/statements/CertSound.md`) and
X93's branch checker (`swarm/X93/result.md`, `lean/QS/Defs/CertBranch*.lean`, `lean/statements/CertBranchSound.md`).

**Statements**, all **light**:
- Definitions (new `QS/Defs/` files): the stored forms of kinds 10 and 11 in M169's format, and Boolean checkers for
  the kernel.
- One soundness statement per kind (or per step family, if cleaner): a passing check implies what the certificate
  means, stated in the problem's own objects (`Places`, `TStarGradings`, `QS.Cert.eval`), never in the checker's.
- Witnesses: the checker accepts a real certificate or a real branch of one (from `swarm/M152/cert/`,
  `swarm/M155/cert/`), its data written by a generator in `lean/gen/` that records the source sha256, and rejects
  controls (as M152's `controls.py`).
- English text first: one file in `lean/statements/` for both kinds. Lean names and file names are yours to choose.

**Decisions already taken:**
- Frozen files (rows with a sha256 in `lean/STATEMENTS.md`) are imported, never edited: among them M169's and X93's
  checkers, `Places`, `TStarGradings` and K2's statements.
- No new certificates go through the Python checkers of M152, M155: the Lean checkers replace them (the user, 9 Dec).
- Kernel only: no `native_decide`, `decide +native`, `Lean.ofReduceBool` (`lean/README.md`, Forbidden). Before a
  kernel check of real data, lint it for the hash pitfall (`lean/README.md`, Data; `swarm/M173/review/lint64.py`).
- The review tier is the user's choice (9 Dec): light. Out of scope: kind 12 (symbolic exponents, the fan).
- Do not prove the soundness statements, not even outside `QS/`. In `result.md`, say for each why you expect it to be
  true and which step is the delicate one.
- Running beside you: X98 (statements for the surfaces and germs) and X100 (checkers for kinds 7 and 8). None of you
  writes another's files.

**Small proofs:** the witnesses.

**Setup:** cores 4-7, memory: your scope's cap of 2 GB, Lean included (a statement file checks in 1.2-1.6 GB;
`swarm/sw lean` sets Lean's threads from your share), worktree `~/Code/mhd_wt/X99` (branch X99), time limit 3 h from
the start your log gives. If 2 GB is not enough for a check you need, say so at once in your status line (`STATUS
HH:MM | MEMORY: <which check, how much> | ...`) and in result.md; never weaken a statement or skip a check to fit.
