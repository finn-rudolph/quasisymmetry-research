Last updated 2026-12-01 by the referee of X61 (Claude Opus 5.5)

# X61 review: numerical search for closed non-circular solutions of the degenerate-axis system

Refereed: `lane/result.md` (230 lines), `lane/NOTES.md`, the scripts and C sources in `lane/`, the saved records in
`lane/runs/`, against `BRIEF.md`, `statements/degenerate_axis.md` (+ dictionary), `swarm/X59/REVIEW_2.md` and, for
consistency only, `swarm/X62/lane/result.md` (being refereed in parallel; not graded here).

All runs: `swarm/sw run X61 ...` on cores 8-15, each well under 1 GB resident. The lane directory's sha256 sums match
`lane/SHA256SUMS.txt`. Reruns of the lane's code used a scratch copy (scratchpad, outside git). My files are in
`review/`; nothing there imports the lane's code.

## Summary

- **The two rejected closed returns are real** (numerical | ACCEPTED, independently reproduced).
  - Case A (stellarator-symmetric, a_F != 0): a non-circular orbit of the reduced system (first equation, imaginary
    equation) that closes in space after four periods (quarter turn, zero drift). The real equation fails:
    Re(Phat)/4 = -0.5697 at both symmetry sections, +0.1842 at the midpoint.
  - Case B (a_F = a_G = 0): a non-symmetric orbit of the same kind (centered d_FG = -0.163). Re(Phat) must vanish
    identically there; along the period it reaches -843 and +2097 (lane, 65 samples; mine: -682 to +679 on 33).
  - My own engine reproduces both. It uses symbolic Lie-derivative jets, mpmath Taylor integration and the polynomial
    read from the statement. The returns close to 1e-26 to 1e-31, and the Re(Phat) values agree in all 15 printed
    digits.
  - Along both orbits Im(Phat) and I' vanish to 1e-26. So the lane's reduced systems are correct, and the
    rejections are not an artefact of the reduction.
- **The cusp restriction is exact and correct** (exact | ACCEPTED, second route).
  - Statement: at a_F = a_G = 0, every stop of a periodic solution (E = 1, h = X59's jet parameter,
    Phi_0 = S''(0)) satisfies Phi_0^2 (1+h^2)^2 (1+4h^2) = 6 h^4.
  - My route uses only E == 1 and Phat == 0 as power series. No moment equations, no singular chart, no K.
  - The rank formula for (K_2, K_3) in (d_FG, d_GG) is confirmed by my engine at 4 random points to 1e-58.
- **The K_4 sign is numerical evidence only** (CLAIM, numerical, independently reproduced).
  - The claim: sgn K_4 = -sgn(h Phi_0) once K_1 = K_2 = K_3 = 0. If true, no case-B solution has a stop.
  - My engine confirms it at 100 points, |h| from 1e-3 to 1e3, all four sign pairs.
  - The worked example h = 1 agrees to 15 digits.
- **"No closed non-circular solution found"** (CLAIM, numerical, finite search). The search is honest and
  reproducible.
  - I reran 9 representative campaign shards and the A high-precision correction. With one BLAS thread, as the lane
    ran them, all reproduce the saved records byte for byte.
  - Its information content is modest:
    - The dimension count, done correctly, predicts **no** solutions. The real equation is a functional constraint
      on an orbit that the other equations already determine. So finding nothing is the generic outcome, not a
      surprise that would signal hidden structure.
    - The search covers bounded boxes, mostly regular arcs, and O(100) local optimisations per campaign.
    - The residual minima are not normalised.
    - The local jet test is too ill-conditioned to say anything (my 50-digit rerun below).
- **Relation to the other lanes.**
  - Case B is superseded. X59's second referee found mod-p evidence of no non-stationary local solution at
    a_F = a_G = 0 with forcing. X62 claims a proof that every closed solution there is a circle.
  - X61's case-B results agree with both: no near-misses (reduced closed orbits miss the real equation by
    K-variations of 47-62), and K_4 != 0 at cusps. If X62 is accepted, the case-B numerics add nothing.
  - **Case A (a_F != 0) is X61's real contribution.** No proof covers it. X61 shows that the reduced equations and
    spatial closure can be met by non-circular curves, so the only obstruction is the real equation. Within the
    explored region that obstruction held everywhere.
  - This is moderate evidence for rigidity in case A, not strong evidence.
- **Verdict on lane time.**
  - More numerical search in either case: not worthwhile.
  - The useful next step for case A is algebraic. Run X59-referee-2's prolongation and elimination test (finite type,
    mod p) at a_G = d_FG = 0 with a_F != 0. This is worth a short slot only if case A still matters after X62 and X63.

## How the claims were checked

| What | Command (from repo root) | Time | Result |
|---|---|---|---|
| Lane's check mode on a scratch copy | `swarm/sw run X61 swarm/X61/review/indir.py <copy> reproduce.py check` | 6 s | output identical to `lane/runs/check.txt` |
| Campaign shards, one BLAS thread | same wrapper, scripts `survey.py ac 0 1`, `survey.py fa 0 2`, `closure.py 0 4`, `cusp_continue.py`, `filters.py A 0 3`, `geometry_a.py 0 4`, `asym.py 0 2`, `cusp_b.py 0 4`, `geometry_b.py stops 0 2` | 2-41 s each | all 9 record files byte-identical to the saved ones (`review/rerun.txt`) |
| A high-precision correction (62 digits) | same wrapper, `precision.py` | 14 s | identical to `lane/runs/precision.json` |
| Independent check of the two returns | `swarm/sw run X61 swarm/X61/review/indep_returns.py` | 13 s | `review/indep_returns.txt` (Verdicts 2-4) |
| Independent cusp restriction, rank, K_4 | `swarm/sw run X61 swarm/X61/review/indep_cusp.py` | 46 s | `review/indep_cusp.txt` (Verdicts 8-10) |
| Local jet test for A at 50 digits | `swarm/sw run X61 swarm/X61/review/local_A.py 0,1,2` | 7 min | `review/local_A.txt` (Verdict 6) |

`review/indir.py` only changes into the copy and sets one BLAS thread, as the lane's `reproduce.py` does.
- With 8 BLAS threads (the `sw run` default), converged shooting records differ from the saved ones at the 1e-7
  level. Non-converged optimizer paths can differ by more. Byte identity needs one thread. I stopped that attempt
  after the first 76 records, so I did not compare full-file statistics at 8 threads.
- With one thread, `survey.py ac` ran in 24 s. At 8 threads it had done 74 of 484 records in about 3 min.

## Verdicts

Notation as in the lane: w = kappa^2, u = 1/w, p = x + iy, R = |p|^2, E = R + w/4, q = m^2 + u^2, a = a_F, d = d_FG,
g = d_GG, f = a_FFF, c = J (X59 (5)), K = uT' - 2cm + dq/2 (X59 (10)-(11)).

1. **Dimension count** (`result.md` l. 5-41).
   - Statement. The shooting subsystem (first equation + imaginary equation, i.e. E' = wam and J = c) gives these
     families modulo similarity and phase:
     - symmetric case-A returns: 3 parameters;
     - case-B periodic orbits: 2 parameters (g != 0) or 1 (g = 0);
     - after zero axial drift and a prescribed rational rotation angle, 1, 0 and -1 respectively.
   - The real equation is a functional condition on these orbits. Re(Phat) + 4f must vanish identically, or K must be
     constant. So the full system is formally overdetermined.
   - **heuristic | ACCEPTED.** I re-derived every number.
     - The reversible count is dim Fix 3 + flight time 1 - 3 return conditions, then (a, g, c), less scaling. The
       nonsymmetric B count is 5 + 1 - 5 - 1, then (c, d, g), less translation; at g = 0 translation removes c.
     - In case A, zero drift means the normals at the two symmetry sections intersect. The rotation is twice the angle
       between them: two half-turns compose to a screw motion along their common perpendicular.
   - What the count implies, which the lane states only conditionally (l. 32 "formally overdetermined if these extra
     evaluations are independent", l. 41 "Parameter counts alone give no such prediction"):
     - the generic prediction for the full system is **no** solutions;
     - a solution family needs a prolongation that closes up (finite type with an invariant set);
     - a numerical search that finds nothing is therefore the expected outcome.
   - The brief's hope (a count predicting solutions against a search finding none, pointing to hidden structure) does
     not apply here. It is not the lane's error.
2. **Reduced shooting systems** (l. 17-30; `flow.c`, `precision.py` series).
   - Statement. On R > 0, with b = (S - wy/2)/R and lambda = wam/(2R):
     - w' = 2xw, m' = 2uy, p' = [lambda + i(b - 2y)]p - w/4, S' = A;
     - A' = w[c - dm - gq/2 + 3am(y' + 2xy) - au(3x' + (x^2 - 11y^2)/2)].
   - These encode E' = wam (I = 0) and J = c.
   - **exact derivation | ACCEPTED.**
     - By hand: Re(conj(p) p') = lambda R - wx/4 gives E' = wam. Im(conj(p) p') + (E + R)y = bR + wy/2 = S. A' is
       X59 (5) solved for S''.
     - Numerically, independent of the lane's code (`review/indep_returns.py`): jets p', ..., p'''' as symbolic Lie
       derivatives of this field; Phat read from the statement.
       - Along the A orbit: |Im Phat| <= 3e-29, |I| <= 4e-32, |I'| <= 2e-31.
       - Along the B orbit: |Im Phat| <= 1e-26, |E - 1| <= 1e-31.
     - In power series at a symmetry section (`review/local_A.py`), the Im Phat coefficients vanish to 1e-50.
3. **Rejected case-A quarter-turn return** (l. 47-62; data `runs/precision.json`).
   - Statement. The symmetric orbit with (y(0), h, S(0), g, c, a) = (0.338408653464557, 3.580300686316898,
     0.056430192036749, 0.096744817695471, 0.058121570414066, -0.003925843191933) (w(0) = 1, d = 0) has these
     properties:
     - it returns to the fixed set m = x = A = 0 at s = h;
     - its normals at s = 0 and s = h meet at 135 degrees, so it closes after four periods;
     - Re(Phat)/4 is -0.569656636171441 at both sections and +0.184191287141275 at h/2.
     - So Re(Phat) + 4f != 0 for every f: the deficit at the midpoint is 3.015.
   - **numerical (to 1e-29 in my check, 1e-44 in the lane's) | ACCEPTED.**
     - My values (30-digit mpmath Taylor integration, my jets) agree with the lane's in all 15 printed digits.
     - The return to the fixed set holds to 3e-31.
     - Frenet check: N(0)·N(h) = -0.70710678118644 and normal-line offset 1e-13 (float64 DOP853).
   - Caveat. a = -0.0039 is small. This is one orbit of a 3-parameter family, chosen for closure, and illustrates the
     obstruction.
4. **Rejected case-B asymmetric quarter-turn return** (l. 64-76; `runs/precision_b.json`).
   - Statement. The orbit with E = 1, d = 0 gauge, m(0) = 0 and (x, y, S, A, g, c, P) as printed has these
     properties:
     - it is periodic;
     - its monodromy is a quarter turn with zero axial drift;
     - it is not stellarator-symmetric (centered d = -0.163);
     - K is not constant (0.126, -40.10, 7.58 at 0, 3P/8, P/2).
   - **numerical | ACCEPTED.** My check:
     - period gap 3e-26 and |E - 1| <= 1e-31;
     - Re(Phat) itself (not K) ranges from -682 to +679 over 33 samples (the lane: -843 to +2097 over 65);
     - cos of the rotation angle 9e-11 and axial drift 2e-10 (float64);
     - centered d = -0.16302 (trapezoid on 32 points).
   - The non-symmetry criterion (odd part of S'' = w(c - dm - gq/2) in the centered gauge gives d = 0 for a symmetric
     orbit) is correct.
5. **Search coverage: no closed non-circular solution** (l. 82-131, 225-229).
   - **CLAIM (numerical, finite search).** I accept the coverage tables as a faithful summary of the records.
     - `check_search.py`/`summarize.py` reproduce every number in the tables from `runs/`.
     - The 9 reran shards are byte-identical.
   - What it shows, and what it does not:
     - Region (A): w(0) = 1, y(0) roughly in [0.12, 1.55], half-period roughly in [0.4, 16], |a| up to about 4,
       g in (-0.08, 23) on the continuation records. Mostly regular arcs (R > 0), and stops only in prescribed
       patterns.
     - The smallest real-equation ranges are 0.135 (A, simultaneous fits) and 0.038 (B, approximate fits that also
       violate continuity). They are measured in the similarity gauge, are not normalised by amplitude or by the
       size of the terms of Phat, and are not comparable across campaigns.
     - The smallest-range accepted A returns are large-amplitude orbits (w_min/w_max about 0.5). They are continuation
       records off the constant-speed starting branch (which X59 excludes), at small |a| (about 0.05). I see no sign
       of a near-miss, but an unnormalised range could not show one.
     - Exceptional constants. Full solutions, if any, sit where the real equation is compatible. The constants are
       varied continuously, so nothing is excluded a priori, but nothing searches dedicated strata. Examples:
       d_GG = 0 in case A (a_F alone), large forcing, long periods, orbits near stops. A lower-dimensional solution
       family with a small basin could be missed.
   - Missing for more than CLAIM: an exact or validated argument. Interval Newton on boxes would give an exclusion on
     a region. The algebraic finite-type test would give an exclusion at generic constants.
6. **Local jet test** (l. 131).
   - The claim: "None met a 1e-8 maximum coefficient tolerance".
   - **CLAIM, uninformative.**
   - My 50-digit Newton (`review/local_A.py`) works on the five even coefficients 2, ..., 10 of Re(Phat) at a case-A
     section in the five unknowns (y, x', a, g, c). Started from the lane's three best fits, it stalls:
     - scaled residuals 2e-10 to 9e-7;
     - Jacobian singular values decay geometrically to 3e-11;
     - the held-out coefficients 12, 14, 16 are 1e-5 to 1e-9, the same size as the unsatisfied equations.
   - So the test can decide neither whether the 5x5 system has real roots nor whether the next coefficient vanishes on
     them. The lane half-says this ("a poor proxy for accuracy over a period"). This test should not be cited as
     evidence.
7. **Forced stops in case A** (l. 128).
   - Statement. Let a_G = 0 and a_F != 0. At a stop p = 0: m = -I/a_F (so m = 0 in case A), and
     |p'|^2 + w x'/4 = 0. At a symmetry section this gives x' = 0 or x' = -w/4.
   - **exact | ACCEPTED** (re-derived: E'' = w a_F m' = 0 at the stop, and R'' = 2|p'|^2, w'' = 2x'w).
8. **Cusp restriction in case B** (l. 158-168; `cusp_jet_check.py`).
   - Statement. Let a_F = a_G = 0, E = 1, and let the stop be at s = 0 with m(0) = 0. Let h be X59's jet parameter
     and Phi_0 = S''(0). Then
     - K(0) = (4 Phi_0 h + d)/32;
     - K'(0) = [6h^4 - Phi_0^2 (1+h^2)^2 (1+4h^2)] / [8(1+h^2)(1+3h^2)].
   - Hence every stop of a periodic solution satisfies Phi_0^2 (1+h^2)^2 (1+4h^2) = 6h^4.
   - **exact | ACCEPTED** (second route, `review/indep_cusp.py` part 1, sympy).
     - From p_1 = -(h^2 + ih)/(1+h^2) and p_2 = Phi_0(3h + i(1 - 2h^2))/2, I checked E_2 = E_3 = 0 and S''(0) = Phi_0
       for the smooth S.
     - I solved E_4 = 0 and Im Phat_0 = 0 for p_3, using only the statement's polynomial.
     - Then Re Phat_0 = 8 K'(0) with exactly the lane's formula. The constants d, g drop out at order 0, as they
       must.
   - Scope:
     - every stop of every periodic solution at a_F = a_G = 0 with forcing (X59: stops are ordinary cusps with
       h, Phi_0 != 0);
     - E normalised by similarity;
     - K(0) not re-derived (not used).
9. **Rank of (K_2, K_3) in (d, g)** (l. 172-178).
   - Statement. The pair is affine in (d, g), with determinant
     Phi_0 h^2 (240h^4 + 57h^2 + 5)/(1536(8h^2+1)(15h^2+1)) != 0.
   - **exact | ACCEPTED.**
     - The lane's check is exact sympy.
     - My series engine confirms affinity and the determinant at 4 random (h, Phi_0) to relative 1e-58.
   - Consequence (correct): after K_1 = K_2 = K_3 = 0 one parameter h remains on each of two branches (sign of
     Phi_0), with unique (d, g).
10. **K_4 sign** (l. 170-184).
    - Statement. On the branch K_1 = K_2 = K_3 = 0, sgn K_4 = -sgn(h Phi_0). In particular K_4 != 0, so no case-B
      solution has a stop.
    - **CLAIM (numerical | independently reproduced).**
      - The lane has 1,204 double-precision points with |h| in [0.015, 40] and 41 points at 85 digits.
      - I have 100 points at 60 digits with |h| in [1e-3, 1e3], all four sign pairs (`review/indep_cusp.txt`), all
        agreeing.
      - At h = 1, Phi_0 = sqrt(3/10): d = -1.752893549101798, g = 12.58310961579749, K_4 = -0.290380010718666, as the
        lane has.
      - The magnitude behaves like 0.18|h|^3 as h -> 0 and 0.154 h^2 as h -> infinity. It does not approach zero at
        any finite h in the samples.
    - Missing for exact: K_4 in closed form on each branch. It lies in Q(h, sqrt(6(1+4h^2))), a one-variable
      algebraic function. A sign proof (resultant/Sturm) follows. This is about an hour of sympy work with the
      lane's exact recurrence carried to n = 6.
11. **Embeddedness of the rejected examples, cusp-pair reduced returns, branch switching, doubled and asymmetric
    reduced B returns, spatial continuation** (l. 80, 108-127, 152-156).
    - CLAIM (numerical), incidental.
    - Spot-checked through the reruns of `closure.py`, `asym.py`, `cusp_b.py` (byte-identical) and the summary
      numbers.
    - None of these is used for a conclusion beyond "the reduced equations are not obstructed".

## Errors and overstatements

No mathematical error found. Minor points:

1. l. 168, "The printed complex polynomial at the cusp independently gives exactly 8K'(0)".
   - `cusp_jet_check.py` substitutes the jets of the moment recurrence into Phat. That is a consistency check, not an
     independent derivation.
   - The statement is nevertheless true: my route derives p_3 from E and Im Phat alone (Verdict 8).
2. l. 32 and l. 41. "formally overdetermined if these extra evaluations are independent" and "Parameter counts alone
   give no such prediction after imposing the real equation".
   - Correct statement: generically there are no solutions. Any solution requires the prolonged system to close up on
     an invariant set.
   - The lane's own numbers are consistent with that. The brief's framing invited the misreading that a count could
     predict solutions.
3. l. 106 and the coverage table. The "smallest sampled range" figures are gauge-dependent, unnormalised,
   and mix exact reduced returns with approximate fits (B: 0.038 is an approximate fit with nonzero matching error).
   - They should be read only as "no near-miss found", not compared across campaigns.
4. l. 131 (local jets). As Verdict 6 says, the test is uninformative, not merely unsuccessful.
5. l. 3 links `rejected_returns.pdf`, but `*.pdf` is gitignored (top-level `.gitignore`). The figure is regenerable
   (`profiles.py`, then `plot_profiles.py`), and nothing depends on it.

## Relation to the graph

The graph still has no node for the limit system (`statements/degenerate_axis.md`). The related open node is
Q8 [4b1dee36]. The proposed facts 1-13 of `swarm/X59/REVIEW.md` and `REVIEW_2.md` are not merged. Nothing here
contradicts a fact. Proposed entries, to sit with those:

14. **Reduced closure is not an obstruction; the real equation is (X61).**
    - Statement. In the stellarator-symmetric case A (a_G = d_FG = 0, I = 0, a_F != 0), the first equation and the
      imaginary equation (J constant) admit non-circular solutions that are periodic and close in space.
    - Example: a four-period quarter-turn closed curve with a_F = -0.0039, d_GG = 0.0967, J = 0.0581 at w(0) = 1. On
      it Re(Phat) takes the value -2.279 at the symmetry sections and +0.737 at the midpoint, so it is not a solution
      for any a_FFF.
    - The same holds at a_F = a_G = 0 for an orbit without stellarator symmetry; there the real moment K varies by 62.
    - Grade: numerical (to 1e-29, two engines) | ACCEPTED.
    - Evidence: `swarm/X61/lane/precision.py`, `precision_b.py`, `runs/precision*.json`;
      `swarm/X61/review/indep_returns.py`.
15. **No closed non-circular solution in a bounded numerical search (X61).**
    - Statement. In cases A and B, shooting, continuation, range-minimising fits and spectral fits found no solution
      in the region of Verdict 5. The smallest real-equation residuals there are 0.04-0.3, unnormalised, in the
      similarity gauge.
    - Grade: CLAIM (numerical, finite search; byte-reproducible).
    - It says nothing about exceptional constants, large forcing, long periods or general stop patterns.
    - For case B, X59 REVIEW_2 fact 13 (mod p, CLAIM) is stronger evidence. X62, if accepted, settles case B.
16. **Stops at a_F = a_G = 0: jet restriction (X61).**
    - Statement. At every stop of a periodic solution with a_F = a_G = 0 and (d_FG, d_GG) != 0, after normalising
      E = 1:
      - Phi_0^2 (1+h^2)^2 (1+4h^2) = 6h^4 (h, Phi_0 as in X59's stop lemma);
      - the next two conditions fix (d_FG, d_GG) uniquely in terms of h.
    - Grade: exact | ACCEPTED.
    - Evidence: `swarm/X61/lane/cusp_jet_check.py`; `swarm/X61/review/indep_cusp.py`.
    - Conjectured continuation: the fourth condition never holds, sgn K_4 = -sgn(h Phi_0). CLAIM (numerical, 1,300
      points, two engines). If proved, no case-B solution has a stop.
17. **Forced stops for a_G = 0 (X61).**
    - Statement. If a_G = 0 and a_F != 0, then at a stop m = -I/a_F and |p'|^2 + kappa^2 (kappa'/kappa)'/4 = 0.
    - Grade: exact | ACCEPTED (two lines). Small, but it constrains every stop in case A.

## Open questions

1. Case A, finite type.
   - Setting: a_G = d_FG = 0, a_F != 0, I = 0, state (w, m, x, y, S, A).
   - Question: does the prolongation of C_1 = Re(Phat) + 4a_FFF under the reduced flow cut the state space down to an
     invariant set of dimension <= 1, or empty it, at generic constants?
   - This is the analogue of X59 REVIEW_2 Verdict 11. It would replace numerical search by an algebraic statement,
     and locate any exceptional constants.
2. Is K_4 < 0 on the branch h Phi_0 > 0 (and > 0 on the other) for all h != 0? This needs a closed form; see
   Verdict 10.
3. Does the stratum d_GG = 0 of case A (a_F the only forcing) carry extra structure? It was not searched separately.

## What it answers; premise check

- The brief asked for a count, then a search, then candidates or an exact account of what was searched. The lane
  delivered all three, honestly.
  - The count is right.
  - The search is broad and reproducible.
  - Nothing was found, and the lane does not overclaim.
- Premise.
  - A numerical search in an overdetermined ODE system can only find solutions that hidden structure makes exist. It
    cannot rule them out.
  - The informative questions are algebraic: is the system of finite type, and on which constants? X59's second
    referee showed, the same afternoon, that this test is feasible at a_F = 0 and answers it, mod p, at sampled
    constants.
  - So the brief was reasonable when written. For case B it has been overtaken. For case A it should be replaced by
    the algebraic test.
- What X61 adds for case A, the only one without any proof:
  - (i) A correct, verified shooting formulation.
  - (ii) Explicit closed non-circular curves solving everything except the real equation. So any proof for case A must
    use the real equation essentially; the first equation and J alone do not suffice even with closure.
  - (iii) The stop constraint of Verdict 7.
  - (iv) Moderate numerical evidence that no solution exists in a bounded region of shapes and constants.
- Case B: X61 agrees with both X59 REVIEW_2 (no local solutions at sampled constants, mod p) and X62 (a claimed proof
  of circle rigidity at a_F = a_G = 0 for all d_FG, d_GG).
  - Every reduced closed orbit misses the real moment by a wide margin.
  - At cusps, K_4 != 0 numerically, consistent with the absence of local solutions.
  - If X62 is accepted, X61's case B is an illustration only.

## Tools and techniques

- Stellarator-symmetric closure test.
  - In a reversible shooting with even curvature and torsion, the full-period monodromy is the product of the
    half-turns about the principal normals at the two symmetry sections.
  - Zero drift means the two normal lines intersect. The rotation angle is twice their angle.
  - This is two scalar conditions computed from one half-period. It is reusable for any symmetric-axis search,
    including near-axis searches at W != 0.
- Launch at a stop. The regular-singular chart p = s(X + iY), S = sQ with division-free Taylor coefficients
  (determinant n^2 - 1 + 1/h^2 > 0) gives well-posed shooting from cusps. It is reusable for case A stops.
- Charts that pass through stops at constant energy: w = 4 sech^2 z, p = tanh z e^{i phi}, z signed. It is useful for
  any E-constant reduction.
- Not recommended for reuse: Taylor-coefficient compatibility tests at a point (Verdict 6). They are numerically
  ill-posed; use exact or mod-p prolongation instead.

## Important

- No accepted fact is affected.
- Files: commit only what reproduces the claims (next section).
  - Most of `lane/runs/` (100 of its 109 files, 14 MB of regenerable records), the compiled `*.so` and
    `runs/profiles.npz` do not belong in git.
  - The cited evidence files in `runs/` are small and must be in git.
- Rules: with `sw run`'s default of 8 BLAS threads, the lane's records reproduce only to about 1e-7, not byte for
  byte. `reproduce.py` pins one thread itself, so its own command is fine. Anyone rerunning single scripts under
  `sw run` needs OPENBLAS_NUM_THREADS=1. Otherwise oversubscription slows the run down by a large factor (about 50x
  for `survey.py ac`), and the records are not byte-identical.
  Consider letting `sw run` honour a caller's thread setting.

## Files

Needed to reproduce every claim (keep in git, about 300 KB of text plus the small evidence files):
- `lane/result.md`, `lane/NOTES.md`, `lane/BRIEF.md` (copy with start time), `lane/RULES.md`, `lane/SHA256SUMS.txt`;
- all `lane/*.py` and `lane/*.c`; `make_poly.py` regenerates `poly.inc` (keep it too, 3 KB);
- `lane/degenerate_axis.md`: the scripts read it from their own directory. It is identical to the statement and to
  `attach/`.
- Evidence cited in `result.md`, small:
  - `runs/precision.json`, `runs/precision_b.json`;
  - `runs/point_checks.jsonl`, `runs/cusp_refine.jsonl`, `runs/cusp_precision.jsonl`;
  - `runs/check.txt`, `runs/records.sha256`.
  - Optionally also `runs/spatial_check.jsonl` and `runs/profiles.jsonl` (under 1 KB each).
- `lane/X59_result.md` and `lane/ilaw_families.py` duplicate `attach/`; `result.md` links `X59_result.md` from its
  own directory, so keep the copy or fix the link.

Not needed in git:
- `lane/*.so`. `reproduce.py` builds them with gcc.
- The other 100 files in `lane/runs/` (about 14 MB).
  - `reproduce.py all` regenerates them deterministically with one BLAS thread, and `runs/records.sha256` certifies
    the JSON records. If wanted, move them to `scratch/X61/`.
  - The largest of them is `ac_0.jsonl` (0.9 MB). The 1,204-point K_4 data `cuspcontinue.jsonl` takes 4 s to
    regenerate.
- `runs/profiles.npz` (gitignored already) and `rejected_returns.pdf` (gitignored; regenerate with `profiles.py`, then
  `plot_profiles.py`). Neither is evidence.
- `lane/INBOX.md` (empty).

## Next steps

- **No more numerical search** in either case. Its outcome was predictable from the count, and the coverage cannot be
  made decisive.
- **Case B:** nothing from X61. Wait for X62's review.
  - If X62 fails, take the elimination lane X59 REVIEW_2 recommended.
  - The exact K_4 sign (Verdict 10, about an hour of work) would then exclude stops cheaply. It is not worth a lane
    by itself.
- **Case A (a_F != 0), if it still matters after X62 and X63:** one short lane or referee experiment (2 h).
  - Port X59 REVIEW_2's finite-type test to a_G = d_FG = 0, I = 0:
    - state (w, m, x, y, S, A), constants (a_F, d_GG, J, a_FFF);
    - C_1 = Re(Phat) + 4a_FFF on the reduced flow, then C_2 = C_1', and so on;
    - dimension tests by fixing coordinate pairs mod p;
    - positive control at the helix point (a_F = d_GG = J = 0).
  - Expected cost: there is no second first integral, so the state has 6 dimensions, not 4, and the degrees grow
    faster than at a_F = 0. Feasibility is not guaranteed. Try first on the slice d_GG = 0.
  - If C_1, ..., C_k empty the state space at sampled constants, case A is reduced to an exact elimination for
    exceptional constants. Otherwise the invariant set found is the place to look for a counterexample, with X61's
    shooting code as the tool.
- Candid assessment.
  - X61 is a competent, careful and honest numerical lane: every number I checked reproduces, and it overclaims
    nowhere.
  - Its 20-odd campaigns are breadth without a decisive core. Most of its case-B effort is now moot.
  - The lasting pieces are small: the exact cusp restriction, the verified reduced formulation, and the closed
    reduced curves of Verdict 3 that show what a case-A proof must use.
