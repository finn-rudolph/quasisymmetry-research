Last updated 2026-11-18 21:07 by the orchestrator (Claude Opus 5.5)

# M40: the re-centring mechanism behind (AX)(i) and (ii-a) (round 8)

You are lane M40 (Claude). Rules: `rules/COMMON.md`, `rules/LANE.md`. Read also `PROBLEM_STATEMENT.md`,
`rounds/R8/STATUS.md`, `KNOWLEDGE.md` (K6, K7, K9, K20, K28, K33, K40), `PRIOR_ART.md` in this directory, and the round-8
panel: `rounds/R8/panel/DOSSIER.md` and the answers `answer_astra.md` (approach 2), `answer_fable.md` (approaches 2, 5),
`answer_opus.md` (approach 3).

## Question

(AX) (dossier Sec. 2) is the one finite statement left for the stellarator-symmetric vacuum theorem with an elliptic
axis. M32 proved a mechanism for part (i): the first-order translate of a stage-(L+1) jet along the axis is a tangent
vector of the stage-L scheme; on the stage-9 invariant variety the stage-10 conditions read M(e) r(e) = 0 with M square
(odd equations against odd directions) and r the re-centring vector, whose (P + u11)-component is g s. Where det M != 0,
stage 10 forces g s = 0. The panel found, independently twice, that the mechanism should also give part (ii-a):
- Astra: the third jet prescribes both odd velocities, (dP, du11) = (q + 4hs, -q + (g - 4h)s) with q = u0''(0).e_z, so
  at s = 0 the test still sees the field-parallel component of u0''; where det M = 0, augmented minors of [C | c_P | c_u]
  still test the prescribed motion.
- Fable: at s = 0, du11 = -dP = -kappa''/kappa, identified with nr2 (to be checked); at (h, g, s) = (1, 6, 0) mod 32003,
  det M != 0 on every non-symmetric invariant stage-9 jet (the ideal (invariant equations, det M) is the linear ideal
  of the symmetric jets), so nr2 = 0 at stage 10 there from stage-9 data.
Your task: turn this into one mechanism for (i) and (ii-a), with proofs where possible and exact evidence otherwise,
and find out where it can fail.

## What to do

1. First hour: check both velocity formulas and the identification du11 <-> nr2 exactly (signs, normalisations, gauge),
   reconcile Astra's and Fable's versions, and repeat Fable's s = 0 test at one more slice. Tools: `swarm/M32/`
   (`gx7_export_sym.py`, `gx10_lin.py`, `theorem.md`), `swarm/M37/` (`axis.py`, `a4_tr.py`, Lemma H, Prop. T),
   `swarm/M36/jetlib.py`, `qslib.engines`.
2. State the reduced finite statement precisely: what about stage-9 data (det M, augmented minors, the re-centring
   vector) implies (i) and (ii-a), with all hypotheses and the exact implication proved (theorem.md).
3. Evidence for the reduced statement: slices at two primes (at least ten, including the planes where the stage-9
   degree drops: h0 = s0, 4h0 + 5g0 = 0, g0 = 2h0), cross-checked with a second, independently written engine on at
   least one slice (`rules/COMMON.md`, Standards; KNOWLEDGE K40: one leg off `qslib`). Measure how large the reduced
   statement is with symbolic parameters (degrees, terms), so the orchestrator can judge a cluster run.
4. Where det M = 0 happens: Fable's pitchfork picture (a branch of non-invariant jets leaves along {det M = 0}; is it
   M36's Y'?), and the real question of Opus approach 3 / Fable approach 5: does det M vanish on REAL invariant stage-9
   jets with g != 0? Numerical continuation of M36's real jets (`swarm/M36/runs/symtype.npz`), any zero confirmed exactly.
5. If the identification fails or the mechanism does not give (ii-a), say so plainly and stop that branch.

## Deliverable and stop

`swarm/M40/theorem.md` (the mechanism and the reduced statement, proofs), `result.md` (evidence levels, what is open),
cluster requests if a symbolic run of the reduced statement looks feasible (`rules/LANE.md`; generator + targets for
`qslib/cluster/gen_solve.sh`). Stop when the reduced statement is proved as an implication and tested (or refuted), or
when your context is nearly used up. A referee (Opus) checks the lane afterwards.

## Practical

Model: Fable, effort max. Cores 0-3; 3 GB per run (`swarm/sw run`); one heavy run at a time (four lanes share 15 GB).
msolve only through `qslib.msolve` (timeouts, `OMP_NUM_THREADS`) or `swarm/sw run`.
