Last updated 2026-11-18 21:36 by the orchestrator (Claude Opus 5.5)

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

## What to do (revised after `PRIOR_ART.md`)

The checker already confirmed (mod 32003, M32's model): Astra's identity d_xz u_x = -q - 2hs (at s = 0 and s = 1);
at s = 0, du11 = -q = -2 nr2 (Fable's -kappa''/kappa); Fable's (1, 6, 0) result, and the same at (2, -4, 0): there no
non-symmetric invariant stage-9 jet has q = 0, u_y'' = 0 or det M = 0, so (ii-a) in full (nr2 AND ni2) follows from
stage-9 data on these slices; the non-symmetric part has 338 points, as in M31's engine. M32's "third order" remark for
(ii-a) is contradicted by M37's Lemma H.

1. First (cheapest decisive test): the line g0 = 6, h0 symbolic, s0 = 0 (X37's baseline line, where the stage-10 run
   was killed at 2 GB): (a) does q = 0 (with u_y'' = 0) force the symmetric type on the whole line; (b) where does
   det M vanish on non-symmetric jets of the line? If both finish under 3 GB, (ii-a) is decided on a whole line more
   cheaply than any stage-10 run; if not, drop the all-parameter aim and report why. Note: `gx10_lin.py`'s constant
   pivots fail once a parameter is symbolic (M is 12 x 12 at h = 0); write the line version accordingly. Also the
   cross-engine check nr2 = q/2 against M31's `slices.py` on one slice (KNOWLEDGE K40).
2. State the reduced finite statement as an IMPLICATION (M32 proves "stage 10 => M r = 0", not an equivalence): which
   stage-9 condition (det M != 0 on the non-symmetric jets, plus the q, u_y'' conditions) implies (i) and (ii-a); where
   det M = 0, use M37's Proposition T (prescribed velocity / tangency test). Proofs in theorem.md.
3. Evidence on slices at two primes, including the special planes: for (ii-a) g0 = h0, g0 = 3h0, h0 = 0, 8h0 + g0 = 0;
   for (i) h0 = s0, 4h0 + 5g0 = 0, g0 = 2h0, 2h0 + s0 = 0. Measure the size of the reduced statement with symbolic
   parameters (degrees, terms; the checker expects the det M = 0 locus to be a curve for (ii-a) and a surface for (i),
   degree around 10^4), so the orchestrator can judge a cluster run.
4. The real question (Opus approach 3 / Fable approach 5): does det M vanish on REAL invariant stage-9 jets with
   g != 0? Start from M32's 55 exact real points at (1, 6, 1) (`swarm/M32/runs/q2_L9.ms.real`), not from M36's
   `symtype.npz` (those jets are invariant only through level 6); continue along real parameter paths, confirm any
   zero exactly.
5. Fable's pitchfork picture (is M36's Y' the branch leaving along {det M = 0}?): time-boxed to about 2 hours.
6. If the mechanism does not give (ii-a) or (i) somewhere, say so plainly and stop that branch.

## Deliverable and stop

`swarm/M40/theorem.md` (the mechanism and the reduced statement, proofs), `result.md` (evidence levels, what is open),
cluster requests if a symbolic run of the reduced statement looks feasible (`rules/LANE.md`; generator + targets for
`qslib/cluster/gen_solve.sh`). Stop when the reduced statement is proved as an implication and tested (or refuted), or
when your context is nearly used up. A referee (Opus) checks the lane afterwards.

## Practical

Model: Fable, effort max. Cores 0-3; 3 GB per run (`swarm/sw run`); one heavy run at a time (four lanes share 15 GB).
msolve only through `qslib.msolve` (timeouts, `OMP_NUM_THREADS`) or `swarm/sw run`.
