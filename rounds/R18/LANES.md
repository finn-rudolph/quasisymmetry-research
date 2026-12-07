Last updated 2026-12-07 15:38 by the orchestrator (swarm/ORCH/open_round.sh)

# Round 18: lanes

Last merge commit: `032ceac76b07380b8cb5c481b48a0f269a3b3cb8` (2026-12-07 15:38, "[ORCH] round 17 closed: graph merge (N = 0, (T) at every complex profile, (D), closed axes with W h_F != 0 are Killing c...").

Status: opened 7 Dec 15:38 after round 17's close. The aim (the user): `rounds/R18/aim.md`.

Agents that are not lanes: **S3** (the user, 7 Dec): strategy agent, big-scope proof map for R18's aim (casework
inventory, conceptual routes, page estimate), Opus xhigh, cores 12-15, 2 GB, 3 h from 15:43, output
`rounds/R18/strategy/`.

## Open items carried over

- Parked (the user, 6 Dec): M141's follow-ups (`swarm/M141/REVIEW.md`, addendum); pressure candidates
  (`rounds/R16/LANES.md`, `rounds/R17/LANES.md`, Open items). Lean (M153-b) was parked for R17 ("no Lean this round").
- Leftovers of R17's close (graph merge's final message and `rounds/R17/RESULTS_REVIEW.md`, Sec. 4):
  `swarm/X84/position_infinity.txt` is a timed-out run (M153 verdict 10); M152 `lemma.md` Secs. 6 and 8 miss 5(b) and
  C8 among the leaves using F (M153 item 5); `statements/KNOWN_THEOREMS.md` Sec. 6 item 3 still lists (AXG'_L),
  (A*_L) and Sec. 5 should say kappa(s0)^2; the frozen statements of [4033d044] and [c398917b] say "twelve
  constants" but list thirteen; Q9 [06d4c149] still lists smooth non-analytic fields (in vacuum (N) holds for C^1).

## Next lanes

Lane candidates: proposals from referees, lanes or other agents, each removed when launched or dropped; kept clean
(`rules/ORCH.md`, A lane's life). Source in brackets.

- X89-a. **N = 0 as a readable text:** three lemmas plus a certificate table; try to shrink the two universal
  symbolic steps (face polynomials at q, four-jet ranks at the branch points). Opus, small. [`swarm/X89/REVIEW.md`]
- M148-a. **Dominance proof for the graph:** a short development lane that turns M148's main line (Props. 1-4,
  Lemmas 5-6, Prop. 6) into the project's dominance proof with certificate files; optionally exclude the three a = 0
  types with the field and (K3) alone (the lane's "parabola bundle" lead, §9). [`swarm/M148/REVIEW.md`]
- M151-a. **Level 4 against the literature:** repeat M151's Results A/B at level 4: is level 4 the same as QS through
  r³ in some flux label? About an hour. [`swarm/M151/REVIEW.md`, Next steps]
- M149-a. **Periodic orbits, local (low priority; the referee recommends no lane on (P) without a global
  mechanism, M149-b):** certify helices A, B, C by Krawczyk; make Prop. 9 exact for R3, R4, R6, R7; the q = 0 blow-up.
  [`swarm/M149/REVIEW.md`]
- M149-b. **A global mechanism for (P), for R18** (the user, 7 Dec: "would be huge if that works out"): a signed
  integral identity over the closed axis or a flux tube, e.g. a Bochner or Gauss-Bonnet identity for the shear
  pi = L_u g (M149's idea 4), that forces every periodic solution of (P) (`statements/N_periodic.md`) to be constant:
  a short dynamical proof of (N) that uses the periodicity and bypasses (T). Known: the only global uses of
  periodicity so far are integral identities that already hold on (S) item 1 (M149 Props. 5, 6, 6b; X63, M126, X67).
  Necessary test for a candidate identity: the six helices of M149's Prop. 9 and the curves through them (M149
  REVIEW, Tools and techniques). Related programme: X77/M139/X80, area condition [d1f7594a]. [`swarm/M149/REVIEW.md`,
  What it answers, Next steps 1]
- M155-a. **Checker fixes** (continuation of M155, about 30 min; before any further certificate in format M155/1):
  close X1-X4, add the referee's probes to the controls, correct the texts, rerun the 12 certificates.
  [`swarm/M155/REVIEW.md`, Important 1, 3]
- M155-c. **Certificates for the pole table and rows 3-8** in M155's format (after M155-a): leading equations
  from division-free rows (raw rows or Du = t^2 C3/16), never from De; M157's referee's formal-jet engine
  (`swarm/M157/review/fj.py`) as a second engine. [`swarm/M155/REVIEW.md`, Next steps 2-3; `swarm/M157/REVIEW.md`]
- M153-b. **Lean pilots** (parked: no Lean this round, the user, 7 Dec): M153's pilots P1-P3 and a calibration pilot (formalize F1, measure Lean lines per word);
  needs a Lean toolchain installed (the user's call). [`swarm/M153/scoping.tex` Sec. 3.4; `swarm/M153/REVIEW.md`]
- T-a. **Fail-closed Singular runner for independent lanes** (tooling; the user, 7 Dec; not for the R18 strategy agent): a minimal runner in the
  independent-lane package that stops on Singular's `?` error lines, like `qslib.singular.run`. [`swarm/M149/REVIEW.md`]
- M145-a. **Rerun (T)'s generators with the four genuine rows** (also X89's open question: its analysis at q uses
  only 6H03, W12, W21) instead of the eight (X88's `top.py`, derivative
  order 3): do the fibre-length bounds and the degree bound (V) still hold? [`swarm/M145/result.md`, next steps;
  `swarm/M145/REVIEW.md`, Next steps 2]

## Lanes

Next free IDs: M158 (Claude), X90 (Codex). One row per lane (`rules/ORCH.md`, A lane's life): the problem; the setup
(independent or in the repository, model, cores, memory, cluster or not); the start and the time limit; a State of
about 20 words and a pointer, and when the lane ends, the usage of the lane and of its referee. `swarm/sw status` reads
this table: the ID in the first column, the State in the last, starting with ENDED or DROPPED once the lane is over.

| ID | Problem | Setup | Started, time limit | State |
|---|---|---|---|---|
