# Lean statement lane X97: track C2, Theorem A (eight rows are four)

**Rules:** `rules/lean/STATEMENT_LANE.md` (with `rules/COMMON.md`, `lean/README.md`).

**Plan:** `rounds/R19/formalization_plan/plan.md`, track C, item 2 (C2), the statement and its data only;
`definitions.md`, file #8. Source: M163's Theorem A (`swarm/M163/lane/result.md` §1; graph: `swarm/sw facts search
Theorem A M163`).

**Statements**, all **light**:
- Definitions and data: `QS/Defs/TStarRows8.lean` and the rows R_4..R_7 as data (`definitions.md` #8), in M169's frozen
  format, written by a generator in `lean/gen/` (extend `lean/gen/tstar4.py` or `lean/gen/cert_a1.py`) that records
  its sources' sha256; each data file under 2 MB. This lane owns these files; write no other `QS/Defs/` file.
- `QS.EightRowsAreFour`: Theorem A in the frozen chart ring (R_4..R_7 lie in the ideal of R_0..R_3, DR_1, DR_2), and
  what it gives for the frozen `J k` (the D-stable ideal of the four rows contains the eight).
- The certificate theorems the proof lane will prove by M169's checker, one per identity, as `QS.CertA1` (M169,
  proved) does for A1; reuse `QS.CertA1` and its data, do not restate A1.
- Lean names and file names are yours to choose.

**Decisions already taken:**
- Frozen files (rows with a sha256 in `lean/STATEMENTS.md`) are imported, never edited; among them X91's
  `TStarChart`, `TStarTerms`, `TStarSystem`, `QS/Data/TStar4.lean`, and M169's `CertPoly`, `CertCheck`, `CertTable`,
  `QS.CertA1` with its data.
- One data format: M169's (its `swarm/M169/result.md` and review).
- The review tier is the user's choice (9 Dec): light. The proof is a later lane (chunked; costs in
  `swarm/M167/result.md`).
- Do not prove the statements, not even outside `QS/`; witnesses and small checks that the data decode as their
  sources are fine. In `result.md`, say for each statement why you expect it to be true and how the proof lane should
  chunk it.
- A kernel pitfall (M173, `swarm/M173/result.md`, under review): `Nat` literals are hashed by their low 64 bits, so
  kernel reduction on integers sharing those bits can turn quadratic. M169's `checkSum` is not affected; keep it in
  mind for any new kernel computation.
- Running beside you: M174 (track K2), M176 (a research lane), and referees of finished lanes. None of you writes
  another's files.

**Small proofs:** the witnesses.

**Setup:** cores 0-1, memory: your scope's cap of 3 GB, Lean included (the frozen 380 KB row data elaborates in
1.4 GB; run Lean with `LEAN_NUM_THREADS=1`), worktree `~/Code/mhd_wt/X97` (branch X97), time limit 3 h from the start
your log gives. If 3 GB is not enough for a check you need, say so at once in your status line (`STATUS HH:MM |
MEMORY: <which check, how much> | ...`) and in result.md; never weaken a statement or skip a check to fit.
