Last updated 2026-11-27 15:27 by the referee of X49's continuation (Claude Opus 5.5)

# Review of X49's continuation: earlier poles at the (h, s) corner of (AX0)(i)'s lift at 65521 (R11 I107, step 1)

X49 (Astra/Codex), resumed 14:08-14:44 on step 1 only (`swarm/.state/X49.resume_msg_1.md`): the earlier raw poles at
the (h, s) corner; pass = they close or reduce to finitely many closed charts; fail = stop the lift. The first turn is
reviewed in `REVIEW.md` (fact 1fe0eca7). Read: `result.md`, `earlier.md`, `NOTES.md`, `continuation/` (README and all
logs), every new script; `REVIEW.md`, `MISSION.md`; facts 1fe0eca7, d4dedf66, ea4faafd, 029cccaf, 6957894c, 881d8f5d;
K84; `swarm/M108/PRIOR_ART.md`. Referee work 14:50-15:27, cores 4-7, every run through `swarm/sw run X49`, one at a time:
- every command of `continuation/README.txt` rerun on a scratch copy of the scripts (outputs outside the repository):
  all outputs identical to the lane's logs, all projection hashes equal (`review/ref_reruns_2.txt`; 0.4-75 s each);
- `review/ref_c2.py` (22 s), written from `earlier.md`, not from the lane's code: the raw rows from M48's `build_raw`,
  level 8 through the accepted quotient (Y, T), levels 7, 6, 5 eliminated by the referee's own affine pivots (another
  variable order and another row choice than X49's), so P7', P6', P5' are an independent second projection; on them
  and on X49's P_6: graph identities over Q, faces by Rabinowitsch targets and Jacobians by kernel charts in msolve
  `-l 2`, the divided system of the z = 0 branch, its face in msolve solve mode and Singular over Q
  (`review/ref_c2.txt`);
- `review/ref_c2b.py` (9 s): the single-k4v0-pole chains in both charts on P6', every decision by msolve
  (`review/ref_c2b.txt`);
- `review/ref_c2c.py` (49 s): fan-free sampling checks of the z-alone and v4-pivot exclusions (`review/ref_c2c.txt`);
- `review/ref_c2_npts.py` (1 s): distinct points and Galois orbits of two solve-mode inputs of `ref_c2.py`;
- `review/ref_c2_bug.py` (2 s): the evaluation error behind the z = 0 rank claim, on X49's own matrices
  (`review/ref_c2_bug.txt`);
- `swarm/sw stacks check` on `earlier.md`, `result.md`, `theorem.md`: no tags cited.

Coordinates as in `REVIEW.md`: the 76 raw rows of model J at stage 10, h s g_1 != 0, a place v above 65521 with
v(h), v(s) > 0 and g_1 a unit ("the (h, s) corner"). P_L: the necessary system obtained by eliminating the raw
unknowns of levels >= L by affine pivots whose coefficients are constants times monomials in (h, s, g_1).

## Verdicts

1. **The guarded high projections P_L (L = 4..7).** Each row of P_L vanishes at the lower coordinates of every raw
   zero over the torus, whatever the valuations of the eliminated unknowns, and all coefficients are p-integral.
   Correct: the pivots are units on the torus, the substitution is c^d g(-f_0/c), and only parameter monomials and
   p-unit scalars are divided out. **ACCEPTED.** Engine check: the referee's P7', P6', P5' (other pivot order and
   rows; 70, 66, 62 rows) are p-integral and give the same faces and conclusions where compared (verdicts 2, 3, 5);
   X49's P_4..P_7 rerun with equal hashes. Note: different necessary projections need not have the same first-order
   behaviour at the corner; both carry the same exact consequences used below.

2. **P_7: the (h, s) corner with raw levels 3-6 integral (levels 7, 8 unrestricted).** The s = 0 graph (s = 0,
   k3v0 = -g_1/12 - h^3/3, other lower normals 0, k4v0, k5v0, k6v0 free) annihilates P_7 over Q; the face h = s = 0,
   g_1 != 0, is the linear sheet; the Jacobian in (s, 12 normals) has full rank 13 at every sheet point; comparison of
   the actual zero with the graph at the same horizontal coordinates forces s = 0. This is the argument of
   `REVIEW.md` verdict 2 one level lower; it needs no ratio v(h)/v(s). **ACCEPTED (exact at 65521).** Lane:
   `continuation/projgraph_7.txt`, `projctrl.txt` (Singular minors; msolve kernel and face controls), reproduced.
   Referee, on the independent P7': graph identity (flint), 12 face targets UNIT, 13 kernel charts UNIT
   (`review/ref_c2.txt` 1a-1c). Supersedes the first turn's (C1) (levels 3-7).

3. **P_6 on the residue branch z = 0 ("integral raw levels 3-5 with z reducing to 0"): the closure is rejected.**
   Correct and ACCEPTED (exact at 65521): the z = 0 face of P_6 is the sheet and the nine-column vertical Jacobian has
   full rank on all of it, so the nine normal differences N from the graph satisfy N in sO (lane `projface_6.txt`,
   `projctrl.txt`; referee 2b-2c on P6'); the divided system Q = P_6(graph + s(1, u))/s is exact; its face at
   h = s = 0 is a reduced degree-10 algebra, exact over Q with a p-integral shape basis over
   483840 g_1^10 - 1291200 g_1^8 + 14531616 g_1^6 + 15554503 g_1^4 + 9477620 g_1^2 - 10130432 (squarefree mod p;
   factors of degrees 1, 1, 8), so every centre is the reduction of an exact point at h = s = 0 (simple roots lift in
   a complete, hence henselian, local ring: Stacks 04GG "Let (R, m, kappa) be a local ring. The following are
   equivalent", item (2); Stacks 03QG "Complete local rings are henselian.") (referee 2d-2g, on X49's P_6 and on P6': same
   eliminant). **Wrong**: "the normalized equations have Jacobian rank 14 in all variables" (`earlier.md` l. 62-63).
   The rank is **13 at all ten centres**: the s-column lies in the span of the twelve face columns; the h-column is
   independent. msolve: the h kernel chart is UNIT, the s kernel chart is not, and its solve-mode system has ten
   distinct points in the orbits 1, 1, 8 of the centres (one kernel vector with v_s = 1, v_h = 0 at each centre), for
   X49's P_6, for P6' and for their union (`review/ref_c2.txt` 2h-2i and its last lines, `review/ref_c2_npts.py`). X49's 14 is an evaluation error (Errors 1; `review/ref_c2_bug.txt`: X49's own matrix
   at g_1 = 51786 and 13735 has rank 13 with h = 0, rank 14 only when h is read as 1). **Rejected** as a closure.
   Correct statement: the z = 0 branch reduces to ten exact centres (Q-algebra of degree 10), each with Jacobian rank
   13 of 14 and an s-tangent (no tangent with dh != 0) -- the same state as the z = 1/8 branch. Open.

4. **P_6 on z = 1/8.** 30 finite centres (length 30 over Q and mod p), Jacobian rank 13 of 14, no tangent with
   dh != 0, modular quadratic coefficient along the s-tangent zero in the cokernel; the generic h = 0 boundary
   reduced to three rows whose 3 x 3 determinant vanishes on the whole degree-30 algebra. The z8 branch builds its
   derivatives at h = s = 0 directly (no h left in them), so the evaluation error of verdict 3 does not apply.
   **CLAIM (exact algebra and modular measurements, reproduced; not re-derived)**; it closes nothing.
   `continuation/six_z8_*.txt`, `z8_*.txt`, `z8last.txt`.

5. **A single k4v0 pole: k4v0 not integral, every other raw unknown of levels 3-5 integral (levels 6-8
   unrestricted), any pole order, any ratio v(h)/v(s).** The preconditions hold (referee, exact): row 2 has k4v0
   coefficient 8s and integral other terms, so s k4v0 is integral; row 8 has k4v0 coefficient 12hs + 24s^2 + 24 k3v3,
   equal to 3 at h = s = 0, k3v3 = 1/8, so the residue of k3v3 is 0; the level-3 rows are multiples of
   8h^4 + 32h^2 k3v3 + 2h g_1 + s g_1 + 24h k3v0 + 16 k3v3^2 - 2 k3v3, so k3v3 lies in (h, s). The charts
   A (v(h) >= v(t0): h = t0 eta, s = t0 U, z = t0 Z) and B (v(h) < v(t0): t0 = h tau) cover all cases. Each chain
   step is a graph comparison: the face lies at the root, the face Jacobian in the step's normals has unit pivots
   uniformly in the free coordinates, the rows at the root lie in the boundary ideal, and divided differences pass
   to the next step; the last root (all normals 0) is an exact zero, so U = 0 and s = 0. Chart A: three steps
   (divisors t0, t0); chart B: four (h, tau, h tau). **ACCEPTED (exact at 65521).** Lane:
   `continuation/k4_tau_final.txt`, `k4_hfinal.txt` (Singular faces, unit pivots, ten msolve terminal controls),
   reproduced. Missing from the lane's files: the first step's face containment ("the first face forces the seven
   normals to vanish"), which is true on P_6 (referee rerun of `k4pole49.py --project 6`, `review/ref_reruns_2.txt`;
   on raw rows alone k4v2 would stay free). Referee: both chains re-derived on P6' with msolve for every face,
   containment and kernel decision (`review/ref_c2b.txt`). Supersedes the first turn's (C2).

6. **Only z = k3v3 unbounded among the core coordinates (x, w integral).** All 37 cones of the three-weight fan in
   (v(h), v(s), -v(z)) have a row whose initial form is a single monomial in h, s, z, g_1, hence no residue; no
   solver is involved. **accepted in outline (exact).** Lane `continuation/corepole_z_control.txt`, reproduced;
   referee: 8096 sampled integer weights (the grid [1, 16]^3 and 4000 random ones up to 1000), each with such a row,
   without the fan code (`review/ref_c2c.txt` (a)). Missing for ACCEPTED: a proof that X47's fan (`triple.fan`)
   lists every cone (`REVIEW.md` verdict 9 left the fans' completeness at CLAIM).

7. **First raw pole at level 4 (5) with k4v4 (k5v4) of maximal pole order** (lower levels integral, higher levels
   unrestricted, ties allowed). All 35 (21) initial systems on P_5 (P_6) are [1] with t s g_1 guarded.
   **accepted in outline (exact at 65521).** Lane `continuation/rawtop_4.txt`, `rawtop_5.txt` (Singular),
   reproduced; referee on the independent P5', P6' at 643 sampled weights each: every initial system UNIT (msolve; at
   level 4 every sampled weight already has a constant initial form) (`review/ref_c2c.txt` (b)). Missing for
   ACCEPTED: the fan's completeness, as in verdict 6.

8. **Measurements of the open charts** (necessary systems; non-units say nothing, 029cccaf): v0, v1, v2 pivots at
   levels 4 and 5 (initial schemes of dimension 6 and 7, every cone); the simultaneous level-4 block (U = s(k4v0 -
   k4v1) and V = h k4v1 integral by rows 2 and 9 with minor 64; D = h s g_1 k4v2 has a p-integral numerator in
   (h, s), so v(k4v2) >= -max(v(h), v(s)); the D-unit chart empty, the U- and V-unit charts of dimension 4); the
   bounded-core k3v0 pole (sub-charts v(s) < v(t0) and v(h) > v(s) closed; the rest pushed to one cone over
   z = 1/8, v(h) = v(s), 3s/h = 1 mod m, with three occupied strict charts of dimensions 5, 5, 4); x alone (54 of 97
   cones empty), w alone (14 of 31); the (5, 1, 4) weighted charts of mixed core infinity (231 cones, 156 occupied,
   one more closed by row cancellation). **CLAIM (reproduced; the k3v0 sub-chart closures and the D bound read, not
   re-derived; fan completeness unproved).** `continuation/simultaneous.txt`, `rawtop_*.txt`, `qpath_refine.txt`,
   `qwall*.txt`, `corepole_*.txt`, `corner_inf.txt`, `corner_refine.txt`.

9. **The gate: "Step 1 did not pass".** Correct, and in substance, not only by its letter. The closures (verdicts 2,
   5, 6, 7) are exactly the strata where one direction is unbounded; wherever two or more can move (v0/v1/v2 pivots,
   simultaneous level-4 poles, the k3v0 wall, mixed core infinity), the necessary systems stay positive-dimensional,
   in several charts after one or two further strict steps (the brief's original fail criterion), and the occupied
   chart count (156 mixed cones, six pivot charts with 56 cones, the k3v0 wall) gives no finite list in sight. With
   verdict 3, even the stratum "levels 3-5 integral" is open on both residue branches (40 finite centres with an
   s-tangent). Caveat, as in the first turn: the lane used 36 minutes of a half-day budget, and the v0/v1/v2 pivot
   charts got no further step; that does not change the verdict. **ACCEPTED.**

## Errors and overstatements

1. `earlier.md` l. 62-70, `result.md` l. 26 (table row 2), `NOTES.md` l. 9: the z = 0 closure is wrong (verdict 3).
   Cause: `six49.py` l. 24-25 builds `at0` from `floor` with h -> 0, but floor's value of k3v0 is -g_1/12 - h^3/3 and
   flint's `compose` substitutes simultaneously, so the second-order column keeps h^3 terms (56 of 60 rows);
   `sixrank49.py` `eval_grad` (l. 44: `gidx` lists only the face coordinates) evaluates monomials by those exponents
   and reads every power of h and s as 1. The Singular "linear control" for the degree-8 factor and the "exact"
   rerun over Q (`six_z0_q.txt`) use the same matrix. Correct: rank 13 at all ten centres, an s-tangent at each; the
   z = 0 branch is open.
2. `earlier.md`, "A first pole only in k4v0": the first face's containment in the seven-normal floor is asserted but
   no file records it; it holds (verdict 5).
3. `earlier.md` l. 64-66 uses "the simple-root criterion" without a citation: Stacks 04GG (2) with 03QG.
4. `NOTES.md`/`result.md` do not give the time used against the half-day budget (36 minutes); the stop is
   nevertheless right (verdict 9).

## What is closed of (AX0)(i)'s lift at 65521, and what remains

Closed, exact at 65521 (with X47's d4dedf66: jet infinity over the torus, the bounded s- and h-edges, the rank-two
g_1-edge sheet; the integral torus by M106's UNIT, CLAIM-level input):
- the (h, s) corner with raw levels 3-6 integral, any level-7 and level-8 poles (ACCEPTED);
- the (h, s) corner with a single k4v0 pole, other raw unknowns of levels 3-5 integral, any order and ratio
  (ACCEPTED);
- the (h, s) corner with only z = k3v3 unbounded among x, z, w; with a first raw pole at level 4 or 5 whose v4
  unknown has a pole of maximal order (accepted in outline: fan completeness).

Open:
- at the (h, s) corner: levels 3-5 integral with a level-6 pole (10 centres at z = 0 and 30 at z = 1/8, each rank 13
  of 14 with an s-tangent); first poles at levels 4 and 5 in the v0/v1/v2 pivots and simultaneous poles; the k3v0
  pole with bounded core (one cone over z = 1/8); x or w unbounded, and mixed core infinity;
- elsewhere (unchanged since `REVIEW.md`): the g_1-edge at rank drop (Gamma_V, at most 60 residue h-values) and its
  eight multiplier centres; the z-unit part (T2 missing); the corners (h, g_1), (s, g_1), (h, s, g_1); parameter
  poles; mixed jet infinity with a non-unit parameter.

## Stopping, and what Theorem A0 over Q would need

I agree that the lift stops. The method closes a stratum when one direction is unbounded, by a chain of graph
comparisons; it has no step for several unbounded directions, and the corner (h, s) is only one of four guard
corners, with parameter poles and mixed infinity still unpriced. The circuit route is walled at the same place: every
circuit determinant contains C_V, C_13 and s = -h and vanishes to high order at h = s = 0 (`swarm/M108/PRIOR_ART.md`
Sec. 0, 5). Both routes fail at the corner h = s = 0, where all core rows lie in (h, s), the s = 0 family of raw
zeros passes through, and that family reaches raw infinity along its free v0 directions (k4v0, ..., k7v0).

What a new idea must supply: a treatment of the corner as a whole, not stratum by stratum. Two directions, both
heuristic and unpriced:
- treat the s = 0 family at raw infinity as the comparison object: in multi-pole charts, compare with the closure
  of the graph in projective raw coordinates instead of asking for an empty residue (the single k4v0 pole closed only
  this way, verdict 5). The finite pieces (the 40 corner centres, Gamma_V's fibres, the eight multiplier centres) have
  the second-order tools (X48's tangent-derivative pencil, X50's order-two coefficient formula), but no finite list of
  charts is known for the rest;
- a corner-adapted exact certificate over Q in raw coordinates (R11 I112): the raw face at the corner is a reduced
  linear sheet (`REVIEW.md` verdict 1), unlike the core's, so a Cramer circuit u(h, s) s^m g_1^k in the raw ideal
  (the s = 0 family forces the power of s) might have u(0, 0) != 0, which would close the corner at every prime at
  once; whether raw poles force u(0, 0) = 0 is the first question.
Independently, I109 (A0 needs (AX0)(i) only for real (h, s) with h != s and a sign condition) may shrink what must
be proved, but the Killing implication still uses all (h, s, g_1) (881d8f5d notes).

## Graph changes

- New fact **0e37d935** "Raw (h, s) corner strata of the one-prime lift of (AX0)(i) at 65521 (X49, continuation)"
  (lemma, group (AX0)(i), status proved; supersedes 1fe0eca7): (C1) levels 3-6 integral; (C2) a single k4v0 pole of
  any order at any ratio. Evidence exact | ACCEPTED (verdicts 2, 5; first turn `REVIEW.md` verdicts 1-4).
- New fact **3618a90b** "Single-direction poles at the raw (h, s) corner by initial forms (X49)" (lemma, group
  (AX0)(i), status proved): (C3) only k3v3 unbounded among k3v1, k3v3, k4v4; (C4) first raw pole at level 4 or 5
  with the v4 unknown of maximal pole order. Evidence exact | accepted in outline (verdicts 6, 7).
- **1fe0eca7**: status superseded (by 0e37d935); body note.
- **d4dedf66**: body note (the (h, s) corner after the continuation); `updated`.
- **ea4faafd**: `missing` rewritten (the lift stopped; what is closed and open); `updated`.

## Knowledge changes

- **K84** (`knowledge/methods.md`): the X49 bullet rewritten (single-direction poles close by chains of graph
  comparisons; several unbounded directions leave positive-dimensional necessary systems; the evaluation pitfall of
  Errors 1); Scope and Evidence lines updated; index line in `knowledge/INDEX.md`.
- **attempts.md**, (AX0)(i): X49's line rewritten for the continuation and the stop.
- **review_log.md**: section "Referee of X49's continuation".

## Ideas and unexplained observations

Set in `rounds/R11/IDEAS.md`:
- I107: state rewritten: **did not work** for the corners (step 1 failed; the lift stopped by the stop rule); what
  closed; pointer to this review.
- I112 (new): a corner-adapted raw Cramer certificate (the second direction above), with a cheap first test.
- U46 (new): the z = 0 and z = 1/8 centres of the "levels 3-5 integral" stratum both have rank 13 of 14 with an
  s-tangent and no h-tangent (10 and 30 centres); unexplained.
- Raised by the lane and not given entries of their own (the lift stopped; they bear on no goal unless I107 or I112
  resumes the corner): adjusted coordinates for simultaneous v1/v2 poles from the exact U, V, D block (`result.md`
  Next steps 1, close to the first direction under "Stopping"); the z = 1/8 centres (Next steps 2, now U46); strict
  transforms of occupied cones (Next steps 3).

## Open ends

- No local run of the lane or of this review is pending; no cluster request.
- If the corner is ever resumed: the 40 centres of U46 with X50's order-two coefficient formula (minutes each), then
  I112's first test; the v0/v1/v2 pivot charts got no further step.
