# Inbox of M169

- 12:33, the orchestrator: S5's certificate inventory is ready (earlier than the brief said):
  `~/Code/mhd/rounds/R19/formalization_plan/certificates.md` (in the main checkout, committed 12:33 on `swarm`; 16
  certificate kinds, what X91's and M167's formats each cover). S5 also assigns the definition files #6-7 (`CertPoly`,
  `CertCheck`) to you, final names yours: `~/Code/mhd/rounds/R19/formalization_plan/definitions.md`. Read both before
  you fix the format.

- 12:55, the orchestrator: a careful referee (Opus) reviews your statements as of ab7a432, in your worktree, writing
  only `swarm/M169/review/` and `swarm/M169/REVIEW.md` (your syncs may commit them; that is fine). It runs Lean as
  `swarm/sw lean M169` on your cores 8-11 with 4 GB, one process at a time: keep your own runs to one at a time too,
  and do not change the statements, definitions or the English text until its verdict reaches you here.

- 13:05, the orchestrator: the careful referee's verdict is in `swarm/M169/REVIEW.md` (evidence `swarm/M169/review/`):
  every statement FAITHFUL; check PASS at ab7a432. Please apply, before you go on with A1:
  - **E1 and E2** (required by `rules/lean/STATEMENT_LANE.md`: witnesses that the ring-side hypotheses hold at X91's
    chart): the exact texts are in REVIEW.md, the referee's proofs in `review/referee_tests.lean.txt` and
    `review/referee_chart_witness.lean.txt`; they need the chart lemmas of your `QS/Lib/CertChart.lean`. Register rows
    `draft M169` (careful) and the two bullets in `CertSound.md`, Witnesses.
  - **E3** (M167's literal `ctl_carry` codes as a further witness: what your brief asked for), **E5**, **E6**; **E4**
    if it is quick.
  - A1 (the scale left to the certificate theorem): keep it as it is unless the user decides otherwise.
  You may now change the statements and the English text for these edits. Say `review edits applied` in your status
  line when they are committed: the referee then makes one short pass over the diff.
