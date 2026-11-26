Last updated 2026-11-26 14:44 by the referee of M97 (Claude Opus 5.5)

# M97 referee: Z_0, F1..F4 on (AX0)'s stage-9 jets mod p (target lane), with the cluster-result check

**What I read:** `MISSION.md`, `PRIOR_ART.md`, `result.md`, `NOTES.md`, `cluster/README.md`, `cluster/z0_inputs.sha256`;
`gen_z0.py`, `prior/z0_build.py`, `prior/z0lib.py`, `z0_h0.py`, `u35.py`, `u35b.py` line by line; the other scripts
skimmed; every log in `runs/`; the JOBS rows 143-166 of `rounds/R11/JOBS.md` and the copied logs in
`rounds/R11/cluster_out/M97_Z0GEN`, `M97_Z0W`, `M97_Z0C`; `swarm/M40/m40_red.py` (`reduce_even`, `reduce_ff`); the
build registry `qslib/msolve_passes.jsonl`; facts ea4faafd, 6aa2ca0d, d5c9a75c, 43c16443, f306189d, c6e4bc52,
09dced9c, 68342c39, 0d44ccda, d6cc5cff; `swarm/M94/result.md` Sec. 4 and `REVIEW.md` verdict 11; R11 IDEAS I82,
U35-U37; K70.

**How I ran things:** cores 8-11, every run through `swarm/sw run M97` (3 GB; 5 GB for one line run). My scripts and
logs are in `review/` (each log starts with its command). Wall times: input regeneration at 65519 43 s + 6 s; Kummer
check 2 x 5 s; `z0_h0.py` main chart 80 s, charts 1/24 and 1/32 1 s each; my h = 0 gap check 1 s per prime; `u35.py`
24 s and `u35b.py` 8 s at 65519; `ref_u35.py` (third prime) 28 s; `ref_indep.py` 33 s; `ref_line_check.py` on
h = 5 46 s at 5 GB; one Krawczyk certificate 7 s. Unfinished (memory caps, not results): the control of the line
check (the 8-equation form alone, exact, killed at 5 GB) and its positive controls at p = 101 (exact linear algebra,
killed at 3 GB). Nothing of mine is running. No cluster login. Review 14:10-14:44.

## Verdicts

1. **Z_0 mod 65521 and 65519** (result.md Sec. 0; the deliverable). The three cluster answers, F1F2_w2 at 65521
   (30604476) and 65519 (30604496) and Z0_w2 at 65521 (30604475), are `[1]` and mean what the lane says.
   **CLAIM (two primes; cluster-result checked)**, the strongest grade a mod-p unit can have. Checks:
   - **Input = generator's output.** Each job log prints the input's sha256 (`4bfa8567`, `bbf778fc`, `2644417c`);
     they equal `cluster/z0_inputs.sha256`, which equals the cluster generator's hash-checked output (Z0GEN logs:
     every "hash OK") and, for the unweighted L, V, Z0, F1F2, the prior check's list. I regenerated all ten inputs at
     65519 from an empty scratch directory: byte-identical (`review/ref_gen_65519.txt`). The Z0GEN checkout was
     "6b18fa4a+dirty"; the hash match shows the dirty files did not touch the inputs.
   - **The weighted input is the plain one with squares.** My parser-based check (`review/ref_kummer_check.py`,
     independent of gen_z0's flint `compose`): every polynomial of F1F2_w2 and Z0_w2 at 65519, the two guard
     equations `zg0 hh ss - 1` and `zg1 kappa_6 - 1` included, is the plain one with e3_1, e3_2, e3_3, e4_2, e4_4
     squared; both forms lint clean (`review/ref_kummer_65519.txt`).
   - **Soundness of the pullback, guards included.** If the plain system has a zero (e, h, s, zg0, zg1) over the
     closure of F_p, choose square roots of the five e's (they exist there; p odd): the guard polynomials take the
     same values, so (sqrt e, h, s, zg0, zg1) is a zero of the weighted system. A weighted `[1]` therefore gives a plain
     `[1]`. Correct as the lane states it.
   - **Flags, build, run.** Command lines `-g 1 -l 44 -m 2000`, 32 threads; -l 44 at a prime in (2^15, 2^16) is sound
     for a `[1]`. Binaries master-spr (sha256 128034541113...) and master-v3 (2cdbb960cef0...), both in the registry
     (suite-passed 25 Nov). One segment each (Restarts = 0), rc 0, answer file `[1]:`. At 65521 the two forms ran on
     two different builds and CPUs and agree.
   - **The core** (`prior/z0lib.py`): `reduce_ff` with `param_pivots=False` (pivots constants and monomials in h, s
     only), then e5_1, e6_2 with pivots (monomial) x kappa_6^k, asserted in the code; powers of h, s, kappa_6 divided
     out. A jet with h s kappa_6 != 0 maps to a zero of the core, and F_i, kappa_6 change by units there, so the
     forward direction that a `[1]` needs holds. Guards: exactly h s and kappa_6 (the input's last two lines).
   - **A second formulation on a slice (mine).** On h = 5 mod 65519, the 8-equation form (constant and s-monomial
     pivots only, e5_1 and e6_2 kept as unknowns, nothing divided by kappa_6) + F1 + F2, guards s and kappa_6: `[1]`
     in 46 s (`review/ref_line_check_h5_65519.txt`). This checks z0lib's kappa_6-pivot step on a line the lane did not
     use. Its controls did not finish (above).
   - Missing for more: a Q-level argument (K67's tools do not reach a two-parameter plane), or a third prime.

2. **The implication to (AX0)(i)** (result.md Sec. 0, "Consequence"). **The implication ACCEPTED; the statement
   CLAIM** (it rests on verdict 1). The argument: F_i = l_i(stage-10 rows), so F_i = 0 at every stage-10 jet; the
   stage-<=9 rows of Model(p, 10) are those of Model(p, 9); and F_i composed with the stage-9 substitution involves no
   free and no level-9 coordinate. So the stage-9 truncation of an (AX0) stage-10 jet with h s kappa_6 != 0 lies in
   Z_0. I checked all three at a third prime, 65497, as polynomial identities and at four sample points with two
   random choices of the free and level-9 coordinates (`review/ref_indep_65497.txt`). With verdict 4 (h = 0) the
   conclusion is **(AX0)(i) at stage 10 mod 65521 and 65519 for all (h, s) with s != 0, in M40's model**. Two
   provisos:
   - The hypothesis there is kappa_6 != 0. That this is g_1 != 0 rests on kappa_6 = 30 g'(x0), numerical (68342c39;
     ratio 30 to 1e-33 at five rational jets, to 10 digits at the 15 certified jets of the lane's check).
   - M48's model J's own chart AN is not decided; the two models agree on the stage-9 curve on two h-lines mod 65521
     and at 14 points mod 101.

3. **The curve and the real points** (result.md Sec. 1). **CLAIM** for the ideal-level statements, **ACCEPTED (exact,
   relative to M56's Q-model)** for the 13 new certified real (AX0) jets.
   - The control L: 3605 points on a random line (exact -l 2). I re-read the copied answer: vdim 3605.
   - The h-lines h = 3, 7 mod 65521 have 2311 points each, with the same eliminant in s as M48's model J
     (`runs/modelJ_lines.txt`, read). This is a second engine for the curve.
   - F1..F4 in M40's engine over Q equal M94's definition-based jetF to 3.7e-9 at 15 certified jets (numerical;
     log read). kappa_6 = 30 g'(x0) holds to 10 digits there.
   - Krawczyk passed at 14 of 18 class-1 ends tried, 13 of them new (50437+ was certified by M94's referee; with
     52560- the check has 15 jets; the lane says "14 (13 new)"). My rerun of 40863- is identical, margin 7.45e-41
     (`review/ref_ax0cert_40863m_rerun.txt`).
   - The positive controls are as stated (`runs/posctl_p101_h11.txt`). F3's single zero on h = 11 mod 101 gives
     vdim 1, and vdim 32 = 2^5 in the x2 form; F3F4 and F1F3 are `[1]` in both forms.
   - The slice h = 3 at both primes (solve mode, then gcd with the eliminant) is read from the logs, not rerun.

4. **h = 0** (result.md Sec. 2). **CLAIM mod 65521 and 65519, after a gap the lane missed, which I closed.**
   - I reran the main chart at 65519 (`review/ref_h0_65519.txt`): 5 equations in e3_1, e3_2, e3_3, s, parameter
     pivots e3_3 in {0, 1/8, 1/24, 1/32}, all `[1]`.
   - The chart e3_3 = 1/24 has a guard the lane did not report. With `--promote e3_3 --fix e3_3=1/24`, `reduce_ff`
     pivots on s^2 + 1/24 and makes it a guard, so the lane's `[1]` there holds off s^2 = -1/24 only (Errors 1).
   - I decided that locus at both primes (`review/ref_h0_gap.py`, `ref_h0_gap.txt`). The 19 constant-pivot
     equations at h = 0 with e3_3 = 1/24, plus the equation s^2 + 1/24 = 0, are `[1]` with the guard kappa_6. This
     holds exact, in the plain form and in the s-unit-reduced form. At 65519, -1/24 is not a square, so s lies in
     F_p^2; msolve works over the closure.
   - The chart e3_3 = 1/32 has no further guard.
   - Why e3_3 = 0, 1/8 are kappa_6 = 0: the lowest row reads (2s/15) kappa_6 + 8 e3_3 (8 e3_3 - 1) at h = 0, so
     kappa_6 = -60 e3_3 (8 e3_3 - 1)/s there (my reading of the row; it agrees with the lane's reduced kappa_6).
   - The h s guard of the main inputs cannot be dropped (`runs/guard_test.txt`, read).

5. **U35 as an identity; rho = 3600 P5/kappa_6** (result.md Sec. 3). **CLAIM (exact mod 65521 and 65519 with the
   same small integer coefficients; re-derived independently at 65497).**
   - `u35.py` at 65519 reproduces the lane's log line for line. `u35b.py` part (1) reproduces
     E_5(0,1,0) = -4 P3 + 4 g (e3_1 h + 5 e3_2 h - 18 e3_0 s - e3_3 - g s) and P3 o esub = O(g).
   - My own code (`review/ref_u35.py`, `ref_u35_65497.txt`) works at five random points (y_lo, h, s) mod 65497 with
     g symbolic. It does not use M94's formula for k(g). It builds A(g) on the 14 non-free coordinates of levels 6-8
     and finds by linear algebra the vector v0 + g v1 with A(g) v = O(g^2). v0 = k0, and v1 = -30 k1/kappa_6
     + 3 h e8_3 at every point: M94's k(g), found independently.
   - It then evaluates kappa_6 dR . v mod g^2 for F1, F2, F3, F4, [x^3 z^3], [x^3 y^2 z] and [x^5 z]. All equal
     the lane's table: 0, 0, 1200 g P3, -4800 (h + 2s) g P3, 400 g P3, 3600 g P5 and (7/5) kappa_6^2.
   - The stage-9 and stage-10 rows have no term of degree >= 2 in levels 6-8, so F_i(y + t k) = F_i(y) + t dF_i . k
     exactly.
   - The consequences hold as the lane states them. kappa_6 dF_i . k(g) = O(g^2) on the variety, for bounded low
     jets with kappa_6 != 0. M99's rho is 3600 P5/kappa_6 at g = 0. The first-order footprint is the one row
     x^3 y^2 z, which explains U36's "why one row".
   - Caveat (as the lane says): the identity concerns k(g) in the slice where the free coordinates are 0. Their raw
     columns are not zero, so the slice matters.

6. **kappa_6 at the ends** (result.md Sec. 4). **Numerical; the class-3 reading accepted, the kappa_6 -> 0 readings
   partly.**
   - 36387-: kappa_6 = 37.60 .. 37.64 down to |g| = 2.4e-4, slope 0.00, e5_1 ~ 1/g. So the class-3 end is not a
     kappa_6 -> 0 end, and the prior check's hypothesis is refuted (numerical, accepted).
   - 45067- and 42487-: kappa_6/g = 25.52 on |g| in [1.86, 2.0]e-3 only, a factor 1.07. kappa_6(0) ~ 0 is an
     extrapolation; a linear fit bounds |kappa_6(0)| by about 3e-4. The two half-arcs agree to four digits at equal g
     on the same side (g < 0), so they are one end, counted twice (Errors 3).
   - 46991+: slope 0.85, tracker stalled at |g| = 1e-3 while s drifts from 1.00 to 1.23. This is consistent with
     kappa_6 -> 0, not shown.
   - Graded: real kappa_6 -> 0 ends are likely (heuristic-numerical). One is well supported (45067-/42487-).

7. **What failed, and the price** (result.md Sec. 0 "Price", Sec. 6). **Accepted as reported** (job logs and OUT
   rows read):
   - the plain DRL planes were killed at 128 GB in weighted degree 18, with matrices up to 2.6M x 3.5M;
   - the x2 forms answered in 1 h 55 to 2 h 06 at about 125 GiB;
   - Z0C F1 (the solve-mode second route) was killed at 128 GB in degree 18;
   - Z0CEN is still running.
   This is the lesson for K70 (Knowledge changes).

8. **The reduction of I82 to the edge of (i)** (result.md Sec. 5). **Accepted in outline, as an implication with
   explicit hypotheses; the lane's sketch completed by me.** Fact 319e2825.
   - **Setting.** A continuous curve of real stage-9 jets with g -> 0, (h, s) -> (h*, s*), h* s* != 0. Levels 3-5
     converge to y_lo* with kappa_6* != 0, rank A_0 = 13 and P5* != 0. Proposition P's (N) holds, in the slice with
     the free coordinates 0.
   - **Decomposition.** Proposition P gives y_hi = t v + b with b bounded, t ~ delta/g^2, and v = k(g) + O(g^2).
     F_i is affine in y_hi, so F_i(y) = F_i(y_lo, b) + t dF_i . v.
   - **What the identities give.** By verdict 5, t dF_i . v = O(t g^2) = O(delta) for i <= 4. F5 gains
     2240 h s rho (t g) + O(delta).
   - **Case t g unbounded.** F5 is unbounded, since rho* != 0.
   - **Case t g bounded.** Then delta -> 0 and t A(g) v = O(delta) -> 0. So (y_lo*, lim b) is a real zero of the
     model at g = 0 (an (AX0) jet), and F_i -> F_i(y0) for i <= 4. Z_0 excludes their common vanishing.
   - **What this adds to the lane's sketch.** The sketch used the class-1/class-2 dichotomy and U36's numerical
     residue. The case analysis above covers every escape order, including M94 REVIEW Errors 3's intermediate
     orders, and needs no residue measurement.
   - **Inputs and grade.** The implication assumes Z_0 (CLAIM mod p) and verdict 5 (CLAIM). It is accepted in
     outline because Proposition P is.

   **The open strata, plainly** (none of them is touched by Z_0):
   - (a) **kappa_6 -> 0 ends** (rank A_0 <= 12; fibres at g = 0 positive-dimensional): real ones likely exist
     (verdict 6). They need their own statement. A pointer: (AX0_2) at stage 10 is proved (946b76e8), so what is
     missing there may be only the escape and continuity analysis at rank 12, not a new finite statement
     (heuristic).
   - (b) **{rho = 0} on class 2**: P5(y_lo*) = 0 with escape order > 1. P5 is now explicit, but the class-2 limit set
     S0 is a surface without a chart (I83). P5 != 0 on the (AX0) curve says nothing about S0.
   - (c) **Unbounded low jets**: the 28 stretches whose kernel-form point grows.
   - (d) **Class 3** (36387-: e5_1 ~ 1/g with kappa_6 -> 37.6). Its level-5 coordinate is unbounded, so it lies
     outside the hypothesis of bounded levels 3-5. It is not a kappa_6 -> 0 end, so (a) does not cover it either.
   - (e) **The corners.**
     - h* = 0: the class-1 branch is empty (verdict 4: no (AX0) jet there). F5's residue 2240 h s rho C vanishes,
       so the escape branch is not excluded.
     - s* -> 0: I84.
   - (f) **Proposition P's hypothesis (N)**: assumed, not proved.
   - (g) **Z_0 over Q.**

9. **Not done, and the pending work** (result.md Sec. 6). As stated:
   - Z0C F1 (the second route) died at 128 GB and was not resubmitted;
   - V, and L/F1 at 65519, were never submitted;
   - the census Z0CEN (15 jobs) is pending (no OUT rows at 14:44). It is extra evidence only: a line
     "all four: k > 0" would contradict verdict 1 and must be read.

## Errors and overstatements

1. `result.md` Sec. 2 and `runs/h0.txt` (row "e3_3 = 1/24 (--fix), guard s (kappa_6 a non-zero constant)"): the chart
   e3_3 = 1/24 has a second guard, s^2 + 1/24 (a parameter pivot of `reduce_ff`). So "no jet on h = 0" was shown off
   that locus only. The locus itself has no jet at both primes (verdict 4, `review/ref_h0_gap.txt`), so the
   conclusion stands.
2. `result.md` Sec. 3 (first paragraph) and NOTES: "M40's raw stage-10 rows ... involve no level-9 coordinate".
   Only the nine rows containing z are free of level 9; the three z-free rows x y^5, x^3 y^3, x^5 y contain e9_*
   (`review/ref_indep_65497.txt` (b)). The l_i read only rows containing z, so nothing downstream changes.
3. `result.md` Sec. 4 (table, rows 45067- and 42487-; "one crossing of the wall, two sides"). Both half-arcs approach
   from g < 0 and agree to four digits at equal g, so they are one end, not two sides. "kappa_6 -> 0" is an
   extrapolation from |g| >= 1.86e-3 (a range factor of 1.07). The row 46991+ ("kappa_6 -> 0, about linearly")
   should read "consistent with kappa_6 -> 0": the tracker stalls and s drifts by 0.23.
4. `result.md` Sec. 0 and the bulletin: "(AX0)(i) ... on h s g_1 != 0". The computed hypothesis is kappa_6 != 0, and
   g_1 != 0 <=> kappa_6 != 0 is numerical (68342c39). The lane could also have dropped "h": with Sec. 2 the
   statement holds on s kappa_6 != 0 (an understatement).
5. `result.md` Sec. 5, "it ends at a class-1 (AX0) jet: this uses F5's pole on class 2 (U36, numerical)". With
   verdict 5 the pole is a consequence of the identity and Proposition P, not a separate numerical input; and the
   argument must also cover intermediate escape orders (verdict 8 does).

## Graph changes

`swarm/sw facts check` passes for these files. The one error it still prints belongs to another agent's new file
(028c727c, M100's referee: a cited file not yet in place). New facts:
- **98b7cf3a** "Z_0: F1..F4 have no common zero on (AX0)'s stage-9 jets with h s kappa_6 != 0 (M97)": a finite
  statement, open, CLAIM (verdict 1). It depends on f306189d and 68342c39; checked by M48's core (model J). Its notes
  point to 09dced9c (Z_0 is that statement at g0 = 0) and to the guard loci.
- **c4630cbc** "No (AX0) stage-9 jet on h = 0 with s kappa_6 != 0 (M40's model) (M97)": open, CLAIM (verdict 4).
- **13108f34** "The shear chain on the stage-10 rows: O(g^2) on the rows of F1..F4, 3600 g P5 on x^3 y^2 z (M97)":
  side result, open, CLAIM (verdict 5).
- **319e2825** "Z_0 excludes near-failures of (i) at the wall g = 0 with bounded low jet and h s kappa_6 P5 != 0
  (M94, M97)": an implication, proved (exact, accepted in outline; verdict 8). It assumes 98b7cf3a and 13108f34 and
  depends on 0d44ccda.

Evidence added to existing facts:
- **ea4faafd** (AX0)(i): a CLAIM entry, verdict 2. It covers the whole statement mod 65521 and 65519 in M40's model,
  with g_1 read as kappa_6, and depends on 98b7cf3a and c4630cbc. `missing` is rewritten: over Q, and chart AN in
  model J.
- **6aa2ca0d** (AX0)(i) fails at stage 9: an exact ACCEPTED entry for the 13 new certified real jets (verdict 3), and
  a CLAIM entry that the stage-9 jets form a curve mod p (vdim 3605 on a line; 2311 points on h-lines; model J).
- **d5c9a75c** (lines and h = 0): a CLAIM entry for h = 0 in M40's model, already at stage 9 (verdict 4).
- **d6cc5cff** (F5 at the wall): a CLAIM entry for (a) and (b) as identities mod p, with rho = 3600 P5/kappa_6
  (verdict 5). Its notes now point to 13108f34 and 319e2825 instead of "unexplained" and "heuristic".
- `layout.toml`: the four new ids.

## Knowledge changes

- **K70** (`methods.md`, index line) rewritten. Kummer x2 decided an (AX)-type plane where DRL could not, at the same
  memory: M97's (AX0) stage-9 plane (Z_0), weighted x2 `[1]` in about 2 h at 125 GiB, where the DRL forms died at
  128 GB in degree 18 with 2.6M-row matrices. Also: weights x3, x4 and wsearch vectors were no better on the
  calibration line; the solve-mode route multiplies the points by 2^5. The scope and the "planes not" in the title are
  updated.
- **attempts.md**: a new line under (AX0)(i) (M97: the whole statement mod p in M40's model, where it stopped, the
  scope) and a new line under (AX)(i), the wall g -> 0 (I82 decided mod p; the open strata).
- **review_log.md**: a section for this review.

## Ideas and unexplained observations (`rounds/R11/IDEAS.md`)

- **I82**: Z_0 decided mod p (worked). I rewrote the entry to the open strata of verdict 8 (a)-(g), which are what
  remains of the edge g -> 0 for bounded low jets. Carried over: yes, narrowed to those strata (they are the next
  statements for Route B's g-edge).
- **U35**: explained (verdict 5; fact 13108f34). Settled: not to be carried over.
- **U36**: the state line now records rho's closed form and that {rho = 0} and class 3 stay open, carried in I82 (as
  U36's own text asked). Settled as a ledger entry: not to be carried over.
- **U37** (q + 4hs small at some jets): the lane's data (-1.0e-5 .. 0.34 at 15 jets, so not small at every jet) are
  for M103, which owns U37 and I85 now. I did not edit them.
- **New U40**: rho takes nearly equal values at two distinct certified (AX0) jets, 41.3638 (40863-) and 41.3619
  (73837-), and -16.61 / -16.46 at 29225+ / 32123+. Cheap test: follow the real (AX0) curve between the jets and
  watch rho (is P5 - c kappa_6 an equation of a component?).
- **Not added**: e3_3 = 1/24, 1/32 at h = 0 coinciding with M88's ET0 split charts. Both systems at h = 0 share
  their low-stage rows, and these pivots come from them (heuristic). The lane's ideas I-a (weighted retries of DRL
  "no answer" planes) and I-b (P5 on S0) are in K70 and in I82's narrowed form.

## Open ends

- Read Z0CEN when it ends: the tally lines, "all four: 0" expected at all 15 primes.
- The next statements for the edge are I82's strata (a) and (b): kappa_6 = 0 at the wall (promote kappa_6, weighted
  from the start), and P5 on S0 (needs I83's chart).
- (AX0)(i) in model J: retry M48's C10SYM chart AN weighted (K70). That gives a second model for verdict 2; it is
  optional, since M40's model decides the statement mod p.
- A third prime for Z_0 (2 h, 128 GB) if a Q-level reading is wanted; a Q certificate is beyond K67.
