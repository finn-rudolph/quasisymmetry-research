Last updated 2026-11-22 15:38 by the prior-art checker of M73 (Claude Opus 5.5)

# M73: no lane as posed; contingent brief for the remainder

**Status: not to be launched as posed.** The question agreed on 22 Nov (R10 IDEAS I41: t-adic valuations of F1..F5
along M70's two Newton branches of E_T) is answered by the prior-art check (`PRIOR_ART.md`): all valuations are 0 at
both points, the same pattern at both, in two engines; this shows only that no F_i vanishes identically on the two
components of E_T through the known points, which is the generic case and singles out no small subsystem. No brief is
written around that question.

What follows is the brief for the one remainder of I41 that has a deliverable: its "extend with E_T points from the
cluster answers", which coincides with the stage-10 step M70 planned (`swarm/M70/result.md` Sec. 3) after the request
M70/ET_PLANES. **Launch only when ET_PLANES has answered** (and ET_LINES' L43 has validated the formulation); until
then there is nothing to do. The orchestrator may equally fold it into the cluster-result check of ET_PLANES.

## The question (contingent)

Given every E_T jet over the planes h = 23 mod 43 (P43) and h = 1 mod 2147483647 (P31) from ET_PLANES, does any of them
extend to an invariant stage-10 jet? Record at every Galois orbit the five functionals F1..F5 individually (M63, fact
f306189d), not only M40's rank test.

## What is known (pointers)

- Container (fact dd5bb762, proved): every invariant stage-10 jet over (h, g, s) with g s != 0 truncates to an E_T
  jet, so no E_T jet extending means (AX)(i) at stage 10 on the plane, off g s = 0 (h = 1 and h = 23 are not guards).
- E_T's formulation (kernel form, exact cores EC9 and N): `swarm/M70/cluster/README.md`; it keeps E_T jets with
  rank C' < 4 as positive-dimensional fibres (M70 REVIEW, Errors 7): a zero-dimensional answer shows there are none on
  the plane. E_T meets a general plane in >= 126 points (fact 29d8475f), mostly over extension fields of F_p.
- The pointwise stage-10 test and the five functionals at an orbit: `swarm/M73/prior/t1_points.py` (M63's formulas;
  M40's engine at an F_p-rational slice), `swarm/M63/e4_functions.py`, `swarm/M40/m40_ext10.py`. For orbits whose
  (g, s) is not F_p-rational, M40's engine must carry (g, s) symbolically and be evaluated in the orbit's field
  (M70 Sec. 3: `Model(p, 10).build(1, 0, 0, params={'pg': (0,1,0), 'ps': (0,0,1)})`); that build at stage 10 has not
  been timed.
- Second engine: CORE10's rows core[5], core[6], core[8], core[9], core[17] (facts c6e4bc52, 13aaadad; identification
  through nr2 = -e3_3 - 2hs, ni2 = -e3_1, M70 REVIEW verdict 3; `swarm/M73/prior/t2_core10.py` at F_p-rational
  points). Over extension fields the CORE10 jet must be found inside the orbit's field (M63's `e5_core10_match.py`
  identifies whole fibres through the minimal polynomial of T = nr2 + 7 ni2).
- Expected: no F_i vanishes at any E_T point of a plane (a plane section is finite; a single F_i vanishing there is a
  codimension-one accident). The prior check found exactly this at both known E_T points.

## What is wanted

1. P43 first (control): the zeros must include (g, s) = (26, 11) (else stop: the answer does not count); count the E_T
   points; stage 10 and F1..F5 at each orbit.
2. P31: the same at every orbit of the parametrisation. Deliverable: "no E_T jet over h = 1 mod 2147483647 extends"
   (or the list of those that do), with the per-functional table (orbit degree; which F_i vanish).
3. Second engine on a sample of orbits including every orbit where some F_i vanishes (CORE10 rows, or M41's engine);
   a second prime before any fact changes (`rules/COMMON.md`, Standards).

## What we learn

- If no orbit extends: the first plane of (AX)(i) decided at stage 10 mod p (K63 had none), CLAIM at one prime, by
  E_T and the container lemma; the per-functional table says whether single functionals vanish anywhere on E_T's plane
  section (expected: nowhere).
- If an orbit extends: a stage-10 jet over the plane mod p, a counterexample candidate for (i) at that prime; check
  with the second engine, then at a second prime and over Q.
- If some F_i vanishes at some E_T point: a non-generic coincidence on a finite set; record it (an I41-type datum: a
  zero of F_i on E_T).

## Kind, model, limits

Short measurement lane after a cluster answer; Opus, maximum effort; cores as the orchestrator assigns (4 cores),
`ulimit -v` 3 GB per process; no cluster job of its own. Stop and report if the stage-10 build with (g, s) symbolic
does not fit in 3 GB (then test the F_43-rational points of P43 only and file the rest). Hours, not days.

## Required reading

`swarm/M73/PRIOR_ART.md` (all); `swarm/M70/result.md` Sec. 2.2, 3, 5; `swarm/M70/REVIEW.md` (verdicts 4, 6-8, Errors
7, Open ends); `swarm/M70/cluster/README.md`; `swarm/M63/result.md` Sec. 5-6; facts f306189d, c6e4bc52, dd5bb762,
29d8475f, 13aaadad, 09dced9c; knowledge K63, K64, K54, K57, K71, K73 and the msolve pitfalls of `knowledge/INDEX.md`.

## Standards

Evidence words of `rules/COMMON.md`. Every statement names its prime and its plane; a census-type result on a plane is
CLAIM, not a statement for all parameters (K20). Read msolve's answer through `qslib` and check the control first.
Theorem 1 needs (i) only on D_ell (real; fact 6394de0d): a mod-p plane is evidence for (i), not a step of a proof.
