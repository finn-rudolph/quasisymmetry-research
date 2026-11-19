Last updated 2026-11-19 01:55 by the orchestrator (Claude Opus 5.5)

# M46: generic validity of (AX)(i): the last hypothesis (b9), time-boxed (round 8)

You are lane M46 (Claude). Rules: `rules/COMMON.md`, `rules/LANE.md`. Read also `PROBLEM_STATEMENT.md`,
`rounds/R8/STATUS.md`, `KNOWLEDGE.md` (K23, K40, K41, K42, K45, K47), `PRIOR_ART.md` in this directory, and above all
lanes M42 and M43: `swarm/M42/result.md`, `theorem.md`, `REVIEW.md`; `swarm/M43/result.md`, `theorem.md`, `NOTES.md`,
`REVIEW.md` (its "Open ends" define this lane), and `rounds/R8/cluster_out/M43_CORE10/` (the symbolic stage-10 core).

## Question

"(AX)(i) holds for all (h0, g0, s0) off a proper algebraic subset, exactly over Q" now rests on one hypothesis:
- M42 Lemma 1 + M43 Lemma 2 (ACCEPTED as conditionals) reduce it to (a), (b9), (c);
- (a), no stage-10 solution at p0 = (1, -2, 3/2) in the M31 model: EXACT (M43 Prop 1, two checkers, referee rerun);
- (c), the pivots of the four stage-10 unknowns are parameter-only near p0: HOLDS (cluster CORE10: every pivot is a
  constant times a monomial in h0, g0, s0; the referee asks to state (c) as a triangular elimination whose pivots are
  non-zero at p0, noting that s6v is a free direction for all parameters);
- (b9), the closure of the symbolic stage-9 core (in M43's compactification U x P(1, B)) has no point at infinity over
  p0: OPEN. Exact at p0: the first-residual test fails at five pieces (z_axis = [0:0:1:0:0], O*, z6, the curve C1, an
  orbit z5 on the sextic C2); C5 is cleared except O*, z_axis and C1 n C5; persistence of C2, C6, C3, C4 in the family is
  unknown. Numerically the escaping root on the drop plane h0 = s0 goes to z5 (sigma ~ eps^2), not to O* (K47).

## What to do (the referee's order; time-boxed)

1. The symbolic B-face components: compute the components at infinity of the stage-9 core with (h0, g0, s0) symbolic
   (C1-C6 as families over the parameters) and decide which persist near p0. The symbolic stage-9 core is in
   `rounds/R8/cluster_out/M43_CORE10/coresym_L10_summary.json` (and M42's `core_sym.py` reproduces it in seconds).
2. An exact stage-10 round-1 test at p0 (with the symbolic stage-10 core): which pieces survive the stage-10 residual?
3. z5 with symbolic parameters: the local analysis must produce the factor h0 - s0 (the positive control, where the
   stage-9 degree drops); stop after two weighted levels if it does not, and write precisely where it stands.
4. If (b9) is proved: state the generic theorem for (i) with the hypotheses as the referee restated them, and write the
   exceptional set as far as it is known. If not: the exact list of what remains, for `KNOWLEDGE.md`.
Do not repeat what K41 rules out (weight scans, mixed-volume reformulations in these coordinates).

## Deliverable and stop

`swarm/M46/theorem.md` (proofs, exact checks by two independent scripts; K40: one leg off `qslib`), `result.md` with
evidence levels. Time box: stop when (b9) is proved or refuted, or after the three steps with their stop rules, or when
your context is nearly used up.

## Practical

Model: Fable, effort max. Cores 8-11; 3 GB per run; one heavy run at a time. msolve only through `qslib.msolve` or
`swarm/sw run`; Singular installed. Cluster requests: `rules/LANE.md` (`swarm/sw ask`).
