Last updated 2026-11-23 05:26 by the cluster-result checker of M75 (Claude Opus 5.5)

# Referee report: M75 (Claude, Fable), I43 re-aimed after X41: where stage-11 failures can reach s0 = 0 through the symmetric family

Exploration lane, stopped at its 150-minute checkpoint. Read: `MISSION.md`, `PRIOR_ART.md`, `result.md`, `theorem.md`,
`NOTES.md`, the bulletin lines, the scripts the results rest on (`m75lib.py`, `mac.py`, `macelim.py`,
`generic_verify.py`, `generic_exact.py`, `iiscaled.py`, `guardii2.py`, `leaves.py`, `linecensus.py`, `e50_ii.py`,
`calib.py`), the logs in `runs/`, and for the footing `swarm/X41/REVIEW.md`, `swarm/X41/reduce.py`, X41's line
reductions `swarm/X41/runs/guard11_*.json.gz`, `swarm/X41/guard_escape.md` and facts a43ac028, 3806c377, 812095de,
90646929, 5dcb6653, 892a2711. In outline only: `cones.py`, `conesys.py`, `recon.py`, `idea_a.py`, `toplin.py`,
`rho.py`, the route-2 scan logs.

Referee runs (cores 12-15, at most 5.5 GB; scripts and logs in `review/`; scratch inputs outside the repository):
- `generic_verify.py` rerun: output identical to `runs/generic_verify.txt`, 2 min 17 s, 0.27 GB.
- `review/indep_N.py` (own construction of the linearised matrix N with sympy from X41's residual rows, not
  m75lib/mac.py; ranks mod p; Singular module std over Q[A2] at rational (r, z)): `review/indep_N_L11.txt` (6 min),
  negative control `review/indep_N_L10.txt` (1.4 min).
- `review/indep_top.py` (the top-background statement on the own construction, L = 9, 10, 11): `review/indep_top.txt`.
- `review/common_a2free.py` (common content factors of the eight eliminations, by gcd): `review/common_a2free.txt`.
- Reruns of the point, chart and line checks (Singular over Q, msolve at two primes): `review/rerun_points.txt`
  (seconds each); e50 at the lane's five points, (0, 5) and 13 new points (guard lines, special loci):
  `review/rerun_e50.txt`; leaves 1-17 at 65519 and the r-line census mod 251: `review/rerun_leaves_census.txt`.
- The stage-9 line runs `iiscaled.py 9 p s 120 r=6` at 65521 and 65519 (and r = 7/2): 0.3-0.4 s each
  (`review/stage9_lines.txt`; V5).
- `review/leaf_gen.py` (generator of the leaf targets for `gen_solve.sh`; byte-identical to the lane's inputs) and
  local `gen_solve.sh` runs (2 threads, -m 2000): leaves 18, 19, 28 UNIT mod 65521 and leaf 18 UNIT mod 65519, each
  2.3 GB, 911-919 s alone, 1466 s two at a time (`review/gs_leaf*_p*.txt`).
- `review/line_rank.py`, `review/line_lin.py` (the linear criterion on the five lines, mod p and over Q[tau, a2]):
  `review/line_rank.txt`, V4 (e). Target hashes of the leaf generator at both primes: `review/leaf_gen_hashes.txt`.

Summary. Route 1: the generic statement (Prop. 2: off a curve of X41's chart the v_s0 = 0 half of J11 is injective at
every background) is ACCEPTED (exact), rerun and confirmed by an independent construction; the five rational points
are exact; the rest (five lines, the chart's special surfaces) is CLAIM mod p; of the 11 surfaces the lane left, the
referee cleared leaf 18 at both primes and leaves 19, 28 at one (15-25 min, 2.3 GB each); 18 runs remain, ready as
cluster jobs. Route 2: the reduction to bounded backgrounds and the product-coordinate reduction are right in
mechanism, but the n = 7 and n = 6 conclusions omit a second alternative (a failure of the v_s0 = 0 half at stage 10
or 9, which at stage 9 really occurs); one step of the leading-system argument is overstated. New facts f835a25f
(proved part of 5dcb6653) and a2ecf21b (stage 9 fails, CLAIM).

## Verdicts

1. **Footing: the system M75 works on.** J11 restricted to v_s0 = 0 on X41's chart D != 0 is reduced to M(r, z, A) U =
   0 (51 distinct scaled rows in U = (v_s1/h0^2, v_nr2/h0, v_nr3/h0^3)), taken from
   `swarm/X41/runs/reduced_L11.json.gz` with the s0 column dropped. **ACCEPTED (exact, relative to qexp).** This is
   the output of `reduce.py` graded ACCEPTED in `swarm/X41/REVIEW.md` verdict 2 (file unchanged since X41's commit
   a3d80ab): background-free pivots, every removed content a guard in D (X41 referee's `guard_factors.txt`), rows
   linear in all 22 columns with s0 kept as a column, so dropping it is the v_s0 = 0 system; the pivot rows are
   triangular in the 18 high normals with chart-unit pivots, so u = 0 forces v = 0 (theorem.md Sec. 0). The columns
   s_(w-4), nr_(w-3), ni_(w-3) first occur at stage w (checked in qexp's J) and each is pivoted by a row of the same
   stage, except s2v (stage 6, pivot at 7); so for k >= 7 the residual rows of stage <= k with the pivot rows of stage
   <= k are the reduction of J_k: the lane's "stage <= 9/10" statements are statements about J9, J10. The weighted
   scaling (sign quotient h0 -> -h0, parity asserted on every monomial) is X41's chart. Referee re-derivation: own
   parser and scaling (`review/indep_N.py`) give the same 51 distinct rows, the same 29 monomial columns {1, A3, A3^2,
   A3^3, A4, A3 A4, A4^2, A5, A3 A5, A6, A7} x U (no A8), generic ranks (N, N_hi) = (24, 21) at stage 11 and (14, 12)
   at stage 10, as `mac.py` states.

2. **Proposition 1 (linear criterion)** (`theorem.md` Sec. 1): if e_U1, e_U2, e_U3 lie in the row space of N(b),
   no background with this a2 carries a kernel with v_s0 = 0 over b. **ACCEPTED (proved).** One line: a kernel point
   gives a monomial vector Y with N(b) Y = 0 whose U-coordinates are U. Remark (b) ("rank N(b) = 24 implies the
   hypothesis") needs the generic rank of N_hi over Q(r, z, A2) to be exactly 21; it was measured mod p at random
   points, which bounds it from below only. Remark (b) is used by no proof (rho.py computes both ranks at each
   point), so this is a wording point (Errors 4).

3. **Proposition 2 (generic injectivity, exact over Q)**: there is a nonzero d in Q[r, z] such that for all complex
   (h0, g0) with D != 0 and d(g0/h0, 1/h0^2) != 0 and every background a, J11(h0, g0, a) restricted to v_s0 = 0 is
   injective. **ACCEPTED (exact, relative to qexp and X41's reduction).** Read line by line: the Lemma (each row
   produced times a product of removed content factors lies in the row module Mod) is right; `macelim.py` performs
   only the Lemma's two kinds of step (R <- (p/g) R - (c/g) P; division by the row's gcd, every non-unit irreducible
   factor recorded; python-flint's `/` raises on inexact division and its factors are primitive with positive
   leading coefficient, so the unit filter by string works and is in any case conservative); the last pivot row of
   an elimination with U_m last has support {U_m} automatically, and `generic_verify.py` asserts it is a nonzero
   constant multiple of e_Um in all 24 eliminations; the coprimality test is by polynomial gcd; the Gauss-lemma and
   Bezout step in Q(r, z)[A2] is correct (the squarefree c_s has the zero set of the true multiplier with
   multiplicities, which is all the proof uses: Errors 5). Rerun: identical output. Second engine (`review/indep_N.py`,
   own construction of N, Singular module std over Q[A2]): at 10 rational (r, z), among them points on both common
   A2-free factors (the conic 18 r^2 - 30 r - z + 16: (1, 4), (3, 88), (5, 316); r + 4: (-4, 3)), on r = 1, 3, on
   7r + z - 24 (1, 17), on r = -6, 4 and (6, 1), all three e_Um lie in the Q[A2]-module: at these (r, z) the
   criterion holds at every complex a2, so no background carries a kernel (exact). Negative control: at stage <= 10
   no e_Um is in the module (rank 14 of 19), as the lane's rank count predicts.
   **Referee addition (exact):** the gcd-based recount (`review/common_a2free.txt`) confirms that the only factors
   common to all eight eliminations are r + 4 and the conic (no A2-dependent one), for m = 1, 2, 3. Both cylinders
   are irreducible and the fibre of the failure set of Prop. 1 over (1, 4) and over (-4, 3) is empty (above); so the
   set of b = (r, z, A2) in the chart over which a kernel with v_s0 = 0 can exist has dimension <= 1 (finitely many
   curves and points), and the lane's "cylinders are pivot artefacts" (rho.py, mod p) is now exact.
   What is missing for the full chart: d is not computed, and the failure set of Prop. 1 is not the kernel locus
   (Prop. 1 is sufficient only); the remaining leaves (V6) or an exact treatment of the dimension-<= 1 set.

4. **Exact point and chart results over Q** (`runs/iiscaled_Q_points.txt`, `runs/iiscaled_Q_charts.txt`,
   `runs/guardii2_Q.txt`). (a) At (h0, g0) = (3, 5), (1, 6), (-2, 7), (2, 10), (5, -3) no kernel with v_s0 = 0 at any
   background (Singular std over Q, all three charts of U, rows of stage <= 10): **ACCEPTED (exact, relative to qexp
   and X41's reduction)**; rerun, 0.1 s each (`review/rerun_points.txt`). Since only stage <= 10 rows are used, this
   holds for the v_s0 = 0 half of J10 at these points as well (the lane does not say so). (b) No kernel of the form
   (0, 0, v_nr3) over any point of the chart: **ACCEPTED (exact)**, rerun 0.4 s. (c) On h0 = 0, no kernel with
   v_ni2 = 0 other than the tail (chart v_ni2 = 0, v_s1 = 1, Singular over Q, 2.4 s, rerun): **accepted in outline
   (exact)**: the footing is X41's h0 = 0 line reduction, which X41's referee read in logic only (pivots rational
   multiples of powers of tau, guard tau only, s0 kept as a column: checked here). (d) The linearised system at
   (r, z) = (6, 1), (5, 4), (-3, 2) over Q (`runs/maclin_Q_points.txt`): accepted, superseded by V3's ten points.
   (e) Referee test toward exactness on the five lines (I50): the linear criterion of Prop. 1 holds generically on
   each line (rank N - rank N_hi = number of low unknowns at random (tau, a2) mod 65521: 2 on h0 = 0, 3 on
   g0/h0 = -16, -8, 8, 4 on g0 = 2h0; `review/line_rank.txt`); a direct Singular module std over Q[tau, a2] on h0 = 0
   gave no answer in 600 s (`review/line_lin.py`). Prop. 2's route (fraction-free eliminations with recorded contents)
   is the way there.

5. **CLAIMs mod p** (all reproduced where rerun). (a) The five lines outside the chart (g0/h0 = -16, -8, 2, 8; h0 = 0
   modulo the tail): [1] with tau symbolic at 65521 and 65519, two normalisations (`runs/guardii2_lines.txt`; rerun
   identical, 0.1-1.7 s). Second engine (new): e50 at (1, -16), (1, -8), (1, 2), (1, 8), (3, -48), (2, 4) mod 65521:
   [1]; positive control (0, 5): not unit (the tail) (`review/rerun_e50.txt`). **CLAIM** (two primes; footing X41's
   line reductions, read in logic only). (b) Kernels with v_s1 = 0 on the whole chart: chart (0, 1, *) [1] mod 65521,
   65519, 251, 241 (rerun at the first two, 8-9 s), chart (0, 0, 1) exact (V4b): **CLAIM** (exact for the (0, 0, *)
   part). (c) Leaves: kernel vectors with v_s1 != 0 lie over one of 28 surfaces phi_k = 0 (exact, the Lemma applied to
   elimination 321/0); leaves 1-17 (degree <= 9) [1] at 65521 and 65519 (rerun at 65519:
   `review/rerun_leaves_census.txt`); by the referee, leaves 18 (degree 23) at 65521 and 65519, 19 (degree 29) and 28
   (degree 38) at 65521: [1] (V6): **CLAIM**. (d) Two-way line census mod 251 and 241: every line r = r0 and z = z0
   (r0, z0 in F_p) is [1] (`runs/linecensus_p2*_*.txt`; r-lines at 251 rerun): **CLAIM**; the lane's reading "a
   failure curve would meet such a line, so at most isolated points with both coordinates outside F_p" is a sound
   heuristic for the reduction mod p only. (e) e50 at the lane's five points (rerun) and, new, at points on r = -4, 1,
   3, -6, 4, on the conic (z = 1, r = 24420 mod 65521) and on 7r + z - 24 = 0: all [1] (`review/rerun_e50.txt`):
   **CLAIM** (one prime; a second engine independent of qexp and of X41's reduction). (f) **Stage 9 alone fails**: on
   g0 = 6 h0 the stage <= 9 block has a kernel with v_s0 = 0, v_s1 != 0 over a zero-dimensional set of (1/h0^2,
   a2..a5) of degree 170 (charts U1 = 0 are [1]); reproduced at 65521 and, new, at 65519 (vdim 170 both), and on g0 =
   7h0/2 (vdim 171): **CLAIM** (two primes, two lines; a curve of (h0, g0) in all likelihood). X41's left inverse at
   (1, 6) is consistent ((6, 1) is [1]). It is the (ii)-half analogue of U2 (stage 9 fails on a curve, stage 10
   repairs it).

6. **The 11 unresolved surfaces** (leaves 18-28, phi of degree 23-38, 942-3233 terms; `runs/leaves_p65521_*.txt`).
   Not results; what each needs is one msolve run of {23 stage <= 10 rows, U1 = 1, chart guard, phi_k = 0} in 11
   variables, mod two primes. Done by the referee: leaf 18 at both primes, leaves 19 and 28 at 65521, all UNIT. The
   cost does not grow with phi's degree: 911-919 s and 2.3 GB for degrees 23 and 29 alone at 2 threads, 1466 s for
   degree 38 with a second run beside it (the lane's 150 s and 1250 s caps were the obstacle, not memory). Left: 18
   runs (leaves 20-27 at 65521, 19-28 at 65519), about 15 min each. Commands in Open ends.
   If all are [1] at two primes: no kernel with v_s0 = 0 anywhere on the chart (CLAIM), and with V5a the statement of
   5dcb6653 for all (h0, g0), g0 != 0, at CLAIM level.

7. **Top background through one linear form** (`theorem.md` Sec. 3): in X41's reduced rows the top background A_(L-4)
   enters the v_s0 = 0 half at stage <= L only as c(r) A_(L-4) ell(U), ell(U) = (r + 4) U1 - 2 (r - z + 48) U2 (one
   row at L = 9, 10; two rows, D[0,0,7] and D[6,0,1], at L = 11). **ACCEPTED (exact)** as a statement about the
   reduced rows: reproduced on the referee's own construction (`review/indep_top.txt`: one row with c = -20480 r^2/243
   at L = 9, one with -655360 r^3/1159 at L = 10, two with -73400320 r^4/6817 at L = 11, as the lane states). The
   raw-J statement (`toplin.py`: a_(w-4) occurs at stage w only in the columns s0, s1, nr2, ni2) was read in its log,
   not rerun: accepted in outline; it agrees with M64's dictionary (fact 892a2711: the a_n column at stage n + 3 is
   rho(-G/(n+1)), G proportional to s0). Unexplained (U23 below).

8. **Route 2, reduction to bounded backgrounds** (`result.md` Sec. 2.1): near a finite point of L where the v_s0 = 0
   half is injective, stage-11 solutions have x' = s0 eta(y, s0) (implicit function theorem), so a family with
   s0 -> 0, x' -> 0 and bounded background ends at a normalized resonance, i.e. over Gamma11. **ACCEPTED (argument)**,
   relative to route 1 at the limit point (generic exact by V3, else CLAIM).

9. **Route 2, what a leading system decides** (Sec. 2.2): **conclusion accepted, one step overstated.** Off
   Gamma11 the face system (h0, g0 fixed) has no solution, but this gives a Nullstellensatz certificate
   1 = lambda(a, xi) . (j0 + J' xi) with lambda polynomial in a AND xi, not a row mu(a) with mu J' = 0, mu j0 = 1:
   such a polynomial mu need not exist where the rank of J'(a) drops (Errors 1). With lambda(a, xi) the conclusion
   stands: every stage-11 solution with s0 != 0 satisfies 1 + s0 lambda . N = 0, so the nonlinear terms decide
   escape and the face system alone cannot.

10. **Route 2, calibration and scan** (Sec. 2.3-2.4). The stage-10 calibration reproduces X41's a3-pole on
    g0 = -6h0: on r = -6 the leading system of the cone B -> infinity has the limit A = (297 - 35 z)/4 (rerun at 65521:
    A + (35/4) z - 297/4, the constant -297/4 = 16306 mod 65521, which the lane's log left unreconstructed), R2 = -5 =
    (r - 4)/2: **CLAIM, reproduced**. The same cone at stage 11 is [1] at two primes: CLAIM. The scan of 961 rays
    (202 classes, one prime) is **CLAIM, read in outline, no conclusion**: as the lane says, classes with solutions
    over every (r, z) are generator artefacts (the projection of the stage-11 face system to (h0, g0) is the finite
    Gamma11, fact a43ac028); the lane's stronger "the stage-11 face system has finitely many solutions in all" also
    needs finite fibres over the non-constructed points of Gamma11, which are not located (Errors 3). Method lesson:
    K78 below.

11. **Route 2, reduction by M64's product coordinate** (Sec. 2.5). Let n be the lowest index with a_n unbounded; at
    stage n + 3 the translation (s_(n-1), ni_n, a_n) -> (s_(n-1) + n s0 a_n/(2h0), ni_n - s0 a_n/(2h0), 0) preserves
    the conditions (X41 REVIEW verdict 12, from M64's identity), the newest normals enter linearly with coefficients
    in (h0, g0, s0) (fact 892a2711) through three columns that X41's reduction pivots with chart units at
    s0 = 0, so the translated jets are non-symmetric stage-(n+3) jets converging to a finite point of L.
    **Accepted in outline (argument)**: the mechanism is right. **The case conclusions for n = 7 and n = 6 are
    incomplete** (Errors 2): the limit point is EITHER a stage-(n+3) normalized resonance whose germ is not symmetric
    (I48 at n = 7; its stage-9 analogue at n = 6) OR a point where the v_s0 = 0 half of J_(n+3) has a kernel. At
    stage 9 that half fails on a curve (V5f, the lane's own finding), so the n = 6 regime also needs the stage-9
    germs over that curve; at stage 10 the half is exact at five points (V4a) and CLAIM on lines and charts (the
    lane's stage <= 10 runs), not proved generically (Prop. 2 is a stage-11 statement; at stage 10 the criterion
    fails generically). n = 8: no escape where route 1 holds; n <= 5: open, as the lane says.

12. **Structure readings and Idea A** (Sec. 4, 5). The readings are labelled heuristic or observation, correctly.
    New observations: the stage-9 (ii)-failure curve, the linear criterion at stage 11 (rank difference 3 = number of
    low unknowns; at stage 10 it is 2, at stage 9 an eigenvalue problem for a3), lambda(v), and the conic
    18 g0^2 - 30 g0 h0 + 16 h0^2 = 1 in three roles. Idea A (monomial linearisation of the NORMALIZED system gives
    no container for Gamma11: the constant column is never in the row space, rank 32 with and without it, mod 47
    and 65521): CLAIM, plausible, not rerun.

## Errors and overstatements

1. `result.md` Sec. 2 item 2: "there is mu(y), polynomial in a, with mu J' = 0, mu j0 = 1". Not justified: the
   Nullstellensatz gives lambda(a, xi) . (j0 + J' xi) = 1 (or = c(h0, g0) with c vanishing on Gamma11 when (h0, g0)
   move), polynomial in xi too. Correct statement: every stage-11 solution with s0 != 0 satisfies
   c(h0, g0) + s0 lambda(y, xi) . N(y, xi, s0) = 0. The conclusion of the item is unchanged.
2. `result.md` Sec. 2 item 5 and Sec. 4 (third bullet), bulletin 03:16: "n = 7 needs ... a stage-10 resonance at
   which the stage-10 germ is not symmetric: this is I48"; "n = 6 needs the same at stage 9". Each also allows a
   limit point where the v_s0 = 0 half of J_(n+3) has a kernel; at stage 9 such points exist on a curve (V5f).
   Correct: n = 7 needs I48 OR a failure of the v_s0 = 0 half of J10 (not excluded generically); n = 6 needs the
   stage-9 analogue of I48 OR a non-symmetric stage-9 germ over the stage-9 (ii)-failure curve.
3. `result.md` Sec. 2 item 4: "the stage-11 face system has finitely many solutions in all, so it has no branch at
   infinity". Proved: its projection to (h0, g0) is the finite Gamma11 (a43ac028), with one constructed background per
   constructed pair (X41 verdict 6; the full fibre is one point at six F_p-points, CLAIM); the fibres over
   non-constructed points (if any) are not known. The reading of the scan does not depend on it.
4. `theorem.md` Sec. 1 Remark (b): "generic rank is the maximum ... rank N_hi <= 21 everywhere": the generic rank 21 is
   a mod-p measurement at random points (a lower bound for the rank over Q). Harmless (used by no proof).
5. `theorem.md` Prop. 2 proof: "c_s the product of the elements of C_s" with "u_s c_s e_Um in Mod": the Lemma gives a
   product with multiplicities; the squarefree c_s has the same zero set, which is all the proof uses. Wording.
6. `result.md` Sec. 1 table, "chart, five rational points" and the line census: computed with stage <= 10 rows; the
   statements hold for J10's v_s0 = 0 half too (stronger than written); conversely the 28 leaves come from a stage-11
   elimination and say nothing about J10.
7. Bulletin 02:46 (LEMMA, the generic statement): posted about ten minutes before the written proof (`theorem.md`,
   02:57 per `NOTES.md`); `rules/COMMON.md` asks for the written proof first. Process, not substance: the statement is
   ACCEPTED here.

## Graph changes

New facts (group "Q2 symmetric family"; `swarm/sw facts check` passes, its one warning is about 0e3b3ff8, outside this
review):
- f835a25f "The v_s0 = 0 half of J11 is injective off a curve of X41's chart (M75)": side result, status proved,
  part_of 5dcb6653; statement = `theorem.md` Prop. 2; evidence exact, ACCEPTED (verdicts 1, 3); depends on qexp,
  python-flint; checked by Singular (the referee's module std over Q[A2]) and e50; missing: d not computed.
- a2ecf21b "The v_s0 = 0 half fails at stage 9 (M75)": finite statement ("stage 9 is not enough"), status open,
  evidence CLAIM (verdict 5 (f): vdim 170 on g0 = 6h0 at 65521 and 65519, 171 on g0 = 7h0/2); depends on qexp, msolve.
Changed:
- 5dcb6653 "The v_s0 = 0 half of J11 along the symmetric jets is injective": statement unchanged (it remains the
  target: every (h0, g0), g0 != 0), status stays partial, now with the proved part f835a25f. New evidence entries:
  exact, ACCEPTED, covers the five rational points and the kernels (0, 0, v_nr3) on the whole chart (verdict 4); exact,
  accepted in outline, covers h0 = 0 with v_ni2 = 0 (verdict 4 (c)); CLAIM, covers the five lines (two primes), the
  chart's v_s1 = 0 kernels, leaves 1-18 at two primes and 19, 28 at 65521, the F_p-line censuses, e50 at 19 points
  (verdict 5). `missing` rewritten: the curve d = 0 (mod p: 18 leaf runs left, request M75/LEAVES), exactness on the
  lines. Body: points to the part and to a2ecf21b. Layout: an order for the group (`knowledge/graph/layout.toml`).
Not changed: a43ac028, 812095de, 3806c377, 90646929 (M75 builds on them and does not change them); f785685f (nothing
here decides a point of D_ell). No superseding fact: Prop. 2 is a part of 5dcb6653, not a restatement of it.

## Knowledge changes

- K77 (new, `knowledge/methods.md`, index line; next free K79): injectivity at every background by linearising in
  (background monomial) x unknown, the row-space criterion, coprime contents of several fraction-free orders and gcds
  (a method that worked where whole-chart msolve runs did not finish); scope and limits (sufficient only; not at
  stages 9, 10; no container for the normalized system, Idea A).
- K78 (new, `knowledge/methods.md`, index line): escape along L at stage 11: weight-cone leading systems of the face
  equations decide nothing; the O(s0) terms do; the product-coordinate reduction (a7-/a6-lowest escape -> stage 10/9
  finite-background questions, with the v_s0 = 0 half there as the second alternative; a2..a5: open).
- `knowledge/attempts.md`, (AX)(i): an M75 line (formulation, outcome, where it stopped, scope); the open-leads
  paragraph (I43 tried by M75; I49-I52; U23, U24).
- `knowledge/review_log.md`: section "Review of M75" with three rows.

## Ideas and unexplained observations

In `rounds/R10/IDEAS.md`:
- I43: state "tried by M75: partly worked" (route 1 generic exact, five points exact, the rest mod p; route 2 reduced,
  face leading systems decide nothing), pointers to `result.md` and this review.
- I3: the "Left" sentence points to f835a25f, I49, I50, I48, I52.
- I47: M75's Idea A recorded as tried and negative (no container from the plain linearisation).
- I48: now also decides the a7-lowest escape regime (with J10's v_s0 = 0 half).
- New I49 (the half on all of the chart: the 11 leaves, then the curve d = 0 exactly), I50 (the five lines exactly, by
  Prop. 2's route on X41's line reductions), I51 (M75's Idea B: a stage-independent linear criterion from M64's
  dictionary; the rank pattern 0/2/3 and coranks 6/5/5), I52 (M75's Idea C: escape with a2..a5 lowest, the quadratic
  terms on the cones, first (1,0,1,1,0) and the conic; the n = 6 regime over the stage-9 failure curve).
- Ledger: U2 rewritten (the v_s0 = 0 half fails at stage 9 on a curve and holds at stage 10 on every line tested);
  new U23 (the top background enters through one linear form lambda(v)), U24 (the conic 18 g0^2 - 30 g0 h0 +
  16 h0^2 = 1 in three roles).
Observation of the lane not entered separately: "kernels with v_s1 = 0 are excluded in seconds, those with v_s1 != 0
are the hard part" (result.md Sec. 5 (4)); minor, unexplained. New observations of this review: the five exact points
and the line census also hold for J10's half (stage <= 10 rows); leaf 18 is [1] mod 65521.

## Open ends

No cluster request of the lane is pending (exploration lane, no cluster use). Smallest next steps, in order:

1. **Cluster request M75/LEAVES (ready; the referee's generator).** One job per surface and prime: leaves K = 20..27
   at P = 65521 and K = 19..28 at P = 65519 (18 jobs; leaves 18, 19, 28 at 65521 and 18 at 65519 are done locally,
   UNIT). Each target
   is {23 distinct scaled rows of stage <= 10, U1 = 1, chart guard w z r (r+8)(r+16)(r-2)(r-8) = 1, phi_K = 0} in the
   11 variables U1, U2, U3, A6..A2, z, r, w, phi_K the K-th content factor of `macelim.run(11, '321', 0)` (degree
   23-38); byte-identical to the lane's `leaves.py` inputs (checked at 65521). Command (from the repository root of
   the cluster checkout, as ONE quoted string for `shell_job.sbatch`; P and K substituted, OUT e.g.
   `out/M75/LEAVES_P_K`):

       sbatch -p mit_preemptable -c 4 --mem=8G -t 03:00:00 -J m75leaf_P_K -o OUT.log \
         swarm/ORCH/cluster/shell_job.sbatch M75 'qslib/cluster/gen_solve.sh -g "python -B swarm/M75/review/leaf_gen.py P OUT 10 K" -G g1 -m 2000 -t 7200 -o OUT -- OUT/m75_leaf_pP_L10_K.ms'

   Target hashes for both primes (and the whole-chart target K = 0): `review/leaf_gen_hashes.txt`; the generator
   prints them again (python-flint's pinned version decides the factor order; a different hash means a different
   phi_K: stop). Resources: measured locally 911-1466 s and 2.3 GB at 2 threads for degrees 23, 29, 38
   (`review/gs_leaf*_p*.txt`); 4 cores, 8 GB, gen_solve `-t 7200` and a Slurm limit of 3 h leave a wide margin. The 18
   runs also fit locally (two at
   a time on 4 cores: about 2.5 h), or as two jobs, one per prime, with all its targets after `--` (about 2.5 h each).
   Answers: UNIT = no kernel of J11 with v_s0 = 0,
   v_s1 != 0 over phi_K = 0 (mod P, CLAIM). Not unit = the stage <= 10 rows have points over phi_K = 0 mod P (not a
   failure of J11): regenerate with Lrows = 11 (`leaf_gen.py P OUT 11 K`), then eliminate to (z, r, w) (msolve -e 8) to
   locate, and test the points with `e50_ii.py`. All 21 UNIT: with the 17 small leaves, the charts v_s1 = 0 and the
   five lines, the statement of 5dcb6653 for every (h0, g0), g0 != 0, at CLAIM level (two primes); a cluster-result
   check then adds a CLAIM entry to 5dcb6653. Optional: the whole chart without phi (K = 0) at both primes, 16 cores,
   128 GB, 24 h: UNIT there would replace all leaves (locally a random-normalisation version was stopped by the lane,
   unfinished, at 2.4 GB after 19 min; it may be far heavier than the leaves).
2. **The five lines exactly (I50; Opus, an hour or two, local).** The linear criterion holds generically on every line
   (verdict 4 (e)); adapt `macelim.py` to `swarm/X41/runs/guard11_<line>.json.gz` (coefficients in Q[tau, a2], s0
   column dropped, ni8 absent on h0 = 0), run several pivot orders, check coprimality of the contents by gcd as
   `generic_verify.py` does: injectivity for tau off finitely many values; then each exceptional tau (a factor of the
   common A2-free contents) by Singular std over Q of the nonlinear system with that factor added (seconds per line in
   M75's runs). Footing: X41's line reductions (read in logic only), so the result would be "accepted in outline"
   unless someone replays a line reduction from qexp's J (one line, minutes).
3. **The chart exactly on the curve d = 0 (I49, after 1).** By verdict 3 the failure set of Prop. 1 has dimension
   <= 1. Compute it: pairwise resultants in A2 of the A2-dependent content factors of two eliminations (mod p first,
   to find the plane curves; degrees up to 41), intersected over the eight orders; on each curve component the
   nonlinear system is a one-parameter problem (Singular over Q, or K65 certificates). Opus pipeline; size unknown.
4. **I48 (Opus pipeline lane).** A fresh lane would ask: at each of the nine generic stage-10 resonant backgrounds,
   is the second-order class Q(v, v) mod [J10 | D_a J10 v | D_hg J10 v] nonzero, and where on the nine-sheeted cover
   does it vanish (mod p on lines with `swarm/X41/prior/second.py` at L = 10, then a norm over X41's rank-9 basis
   `candidate_free_basis.md`)? Plus the v_s0 = 0 half of J10, which K77 does not decide (rank difference 2): the
   stage <= 10 runs of M75 (exact at five points, mod p on lines and the chart's v_s1 = 0 part) are the start. It
   decides the stage-10 local statement near L off a curve and the a7-lowest escape regime. Computational, known
   tools: Opus.
5. **I52, the quadratic terms on the escape cones (structural: Fable or Astra, with an Opus assistant).** A fresh lane
   would ask: in the blown-up system G = J(y)(1, xi) + s0 N(y, xi, s0) with a2..a5 allowed to grow (the regime M64's
   translation does not reduce), which weight cones of (s0, xi, a) carry a leading system WITH the quadratic terms
   that has solutions over (h0, g0) in the closure of D_ell; first (1,0,1,1,0) (the constructed family's direction)
   and the conic of U24; and how to make "leading order" necessary (K53's embedded lengths rather than generator-level
   initial forms, K47). The formulation is the hard part. It decides only the edge s0 = 0, never the interior of
   D_ell; lower priority than 1-4.
6. Unchanged by M75: X41's open ends (`swarm/X41/REVIEW.md`, Open ends: the RUR source identities, the T-branch
   replays, I47).

Recommendation: submit M75/LEAVES now (18 runs of about 15 min each; or run them locally); give items 2 and 3 to one
Opus pipeline lane ("finish the v_s0 = 0 half exactly", a few hours, local) once the leaves are in; I48 as its own Opus
lane (with or after I47); I52 only if the edge s0 = 0 still matters after I47 and I48.

## Addendum 2026-11-23: cluster-result check of M75/LEAVES

By the cluster-result checker (Claude Opus 5.5), fresh context. Read: the M75/LEAVES SUB and OUT rows of
`rounds/R10/JOBS.md`, the 20 stripped logs `rounds/R10/cluster_out/M75_LEAVES/`, Open ends 1 and Verdicts 1, 4-6
above, `review/leaf_gen.py`, `review/leaf_gen_hashes.txt`, `m75lib.py` (`load`, `scale_row`), `theorem.md` Sec. 0,
`runs/iiscaled_charts23.txt`, `runs/guardii2_lines.txt`, the g1 answer parser of `qslib/msolve.py`, fact 5dcb6653.

Reading. 20 jobs, all COMPLETED: leaves 20-27 at 65521 and 19-28 at 65519 (4 threads, 6-10 min each) and the whole
chart, leaf 0, at both primes (16 threads; 232 s at 65521, 170 s at 65519; peak 2.3 GB). Every log: generator rc 0
with its assertions passed (elimination 321/0 ends in U1, 28 content factors), 11 variables, characteristic = the
job's prime, 25 polynomials (leaf 0) or 26, lint OK, msolve rc 0, no timeout, answer "UNIT (1 elements, mode g1)"
(qslib's parser: complete header and the basis exactly [1]). The full sha256 of all 20 inputs equals
`review/leaf_gen_hashes.txt`. Regenerated here with the generator at HEAD (generator, `m75lib.py`, `macelim.py` and
`qslib/msolve.py` unchanged since the cluster checkout bed9a6e): leaf 0 at 65521 and 65519 and leaf 24 at 65521,
byte-identical (4 s each). Local msolve on the regenerated leaf 0 at 65521 (same command, 4 threads on cores
12-15, 3 GB cap): UNIT in 13 min 41 s, 2.33 GB (`review/leaf0_local_p65521.txt`): the cluster's answer reproduces.

What leaf 0 covers (the reading asked for). Its system is {the 23 distinct scaled residual rows of stage <= 10 (s0
column dropped), U1 = 1, w z r (r+8)(r+16)(r-2)(r-8) = 1} in U1, U2, U3, A6..A2, z, r, w, with no phi. (i) U1 =
v_s1/h0^2 and kernels are linear spaces: every kernel vector with v_s1 != 0 has a multiple with U1 = 1. (ii) z delta(r)
= D(h0, g0)/h0^8, so the guard is exactly X41's chart D != 0, on which the removed contents and pivots are units
(Verdict 1). (iii) A kernel vector of J11 with v_s0 = 0 satisfies all 56 residual rows (row combinations of J11
divided by chart units), in particular those of stage <= 10; A7 does not occur in these, so it is free. Hence UNIT =
no kernel vector of J11 with v_s0 = 0 and v_s1 != 0 anywhere on the chart, at any background (mod p). Fewer rows make
a [1] stronger, not weaker: the reading is right, and leaf 0 alone replaces the 28 leaves (which agree: 1-28 all
UNIT at both primes). More: by Verdict 1 (residual and pivot rows of stage <= k are the reduction of J_k, k >= 7) the
same run concerns J10's half, and the charts v_s1 = 0 (Verdict 5 (b)) were also run with stage <= 10 rows
(`iiscaled.py 10`), so **J10's v_s0 = 0 half is injective on the whole chart D != 0 at every background (mod 65521
and 65519): CLAIM**. On the chart this implies J11's (the stage-11 columns are pivoted by chart units). The five line
runs (Verdict 5 (a)) use stage <= 11 rows, so off the chart only J11 is covered. For route 2 (Verdict 11, Errors 2):
on the chart and mod p, the a7-lowest escape regime is left with I48 alone.

Meaning for 5dcb6653 and grade. Chart, v_s1 != 0: leaf 0 (two primes); chart, v_s1 = 0: Verdict 5 (b) (four primes;
(0, 0, *) exact); u = 0 forces v = 0 (Verdict 1); off the chart, the five lines g0/h0 = -16, -8, 2, 8 and h0 = 0
(modulo the tail): Verdict 5 (a), two primes. Together they cover every (h0, g0) with g0 != 0. **The statement of
5dcb6653 for every (h0, g0), g0 != 0, every finite background: CLAIM (two primes)**, as Open ends 1 said; footing
X41's chart reduction (ACCEPTED) and line reductions (read in logic only). Not more than CLAIM: the unit ideals are
mod p. Missing for exactness: the curve d = 0 of f835a25f (Open ends 3, I49) and the five lines (Open ends 2, I50).
Planning note: the whole chart was as cheap as one leaf (same 2.3 GB); the lane stopped its whole-chart runs at its
own caps (`NOTES.md`: random normalisation at 18.7 min, 2.4 GB; this very chart U1 = 1 at 100 s), so the caps, not
the system, were the obstacle, as for the leaves (Verdict 6). K77's scope sentence is rewritten accordingly.

Graph and knowledge changes (`swarm/sw facts check` passes): 5dcb6653: new CLAIM entry for the whole statement, and
`missing` rewritten (exactness only). New fact b1f6d4ba "The v_s0 = 0 half of J10 is injective on X41's chart
(M75/LEAVES)" (finite statement, partial: exact and ACCEPTED at the five points of Verdict 4 (a), CLAIM on the whole
chart by this addendum; layout order after a2ecf21b); a2ecf21b's body points to it. `knowledge/methods.md` K77 (scope
sentence); `knowledge/attempts.md`, the M75 line of (AX)(i).
