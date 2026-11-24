Last updated 2026-11-23 20:27 by the referee of M81 (Claude Opus 5.5)

# M81 review (round 10): stage 10 at the certified real points of E_T over h = 1, and along their real arcs (I56)

**What I read:** `MISSION.md`, `result.md`, `NOTES.md`, `RUNS.txt`, `cluster/README.md`; the scripts `c10.py`
(elimination start, Newton, parametric Krawczyk, rows), `points.py`, `refine.py`, `arcs.py` (tracker, crossings, rows),
`make_starts.py`, `summarize_points.py`, `summarize_newpts.py`; the logs `points_summary.txt`, `points_table.txt`,
`newpts_summary.txt`, `newpts_args.txt`, `refine.txt`, `arcs_summary.txt`, `compare_arcs.txt`, `polish_check.txt`,
`gscan.txt`, `xcheck_iv.txt`, `xcheck_iv_2.txt`; the lane's records in `scratch/` (`points.jsonl`, `points_hp.jsonl`,
`newpts_merged.jsonl`, `refine.jsonl`; sha256 as in `RUNS.txt`). Sources: `swarm/M79/REVIEW.md`,
`swarm/M79/review/ref_et56.py`, `ref_sample.py`, `ref_cert_many.py`; `swarm/M65/result.md` Sec. 4, `s11_transport.py`,
`m65_core.py`, `prior/realfib.py`, `runs/transport_ET1_k22.txt`, `review/ref_iv_transport.py`, `REVIEW.md` verdict 5;
`swarm/M63/result.md` Sec. 6; facts b86eef18, 902f1626, dd5bb762, 13aaadad, f306189d, c6e4bc52, 45dd7b17, 30948700;
K46, K66, K71, K79; `rounds/R10/IDEAS.md` I56, `rounds/R10/STRATEGY_i.md` Route B.

**How I checked** (cores 8-11, `ulimit -v` 3 GB per process; my code in `review/`). It shares with M81 only the CORE10
file (read through M65's sha256-pinned loader), the M79 referee's E_T engine `ref_et56.py` (already accepted, b86eef18),
and, where said, M81's `c10.Core.start` to list elimination candidates, M81's 25-digit CORE10 points as Newton starts,
and M81's arc tracker to re-find the arc points' kernel-form starts (a start only: my certificate decides).
- `review/ref81_core.py`: a float64 evaluator and continuation of CORE10's stage-9 core (mine); ball evaluation by M65's
  `FastPoly` (not M81's `c10.Core.ev`); Newton at 256-400 bits; **my own parametric Krawczyk** (P = the E_T box's
  (g, s) balls, h exact) and the five rows on X x P; an arb continuation (`track_ball`) for the paths float64 cannot
  follow.
- `review/ref81_check.py` + `review/ref81_fibre.py`, `ref81_fibre2.py` (`ref81_sample.txt`): **M65's construction**
  (`s11_transport.py`)
  at my random sample (`ref81_jobs.py`, seed 8123: 22 points in D_ell, 8 outside, and the edge cases 53478 (where the
  lane's first candidate was the wrong sheet) and 52979 (smallest N)): the E_T certificate rerun with det C_{J,I},
  q = 2 u2_200 and r = 2 u1_200 evaluated from the Q-model on the box; msolve's real fibre of core[0..4] at a nearby
  rational point (g, s to 4 significant digits for the first 12 points, 3 after: msolve took 230-980 s a point;
  M65's `realfib.run_point`); every real fibre point continued to the target (float64, else arb at 256 bits); the
  real limits listed by their distance to (q/2, -r/2) in (nr2, ni2); the match polished, certified (my Krawczyk), the
  rows' signs; compared with M81's point and signs. The two edge cases at 1000 bits, box 2^-300, as the lane.
- `review/ref81_all.py` (`ref81_all.txt`): item 1 at **all 1127** points in my code (E_T certificate with det C_{J,I},
  q, r from the Q-model; Newton from M81's x25; my parametric Krawczyk; overlap; rows).
- `review/ref81_audit.py` (`ref81_audit.txt`): the elimination audit: every candidate of M81's elimination with
  residual < 1e-6 continued with all five unknowns free; distinct fibre points that keep (nr2, ni2) (sample + 100
  random points, seed 4242).
- `review/ref81_newpts.py` (`ref81_newpts.txt`, `ref81_refine.txt`): all 110 new points and four refined arc points:
  start re-tracked with M81's tracker, then my E_T certificate (det C_{J,I} included), the audit, my Krawczyk, rows.
- `review/ref81_gscan.py` (`ref81_gscan.txt`): CORE10's rows on the stage-9 cover along g -> 0 (the g^2 reading);
  `review/ref81_signs.py` (`ref81_signs.txt`): the rows' signs against factor signs, and the g-fit.
- The run records are in `review/runs/` (`.jsonl`, 0.7 MB in all); `review/ref81_summary.py review/runs` writes the
  `.txt` summaries from them. Wall time of my runs: about 2.5 h on cores 8-11, most of it msolve (32 fibres).

## Verdicts

1. **Stage 10 excludes all 1237 certified real points of E_T over h = 1** (`result.md` Sec. 0 items 1, 6; Sec. 1-2, 3
   "By-product"; `points_summary.txt`, `points_table.txt`, `newpts_summary.txt`). Statement: at each of the 1127 real
   points of b86eef18 (434 in D_ell) and the 110 new ones of verdict 3 (all in D_ell), the CORE10 stage-9 point with
   nr2 = q/2, ni2 = -r/2 exists and all five informative rows core[8], core[5], core[9], core[6], core[17] are non-zero
   with certified signs. **ACCEPTED (exact, computer-assisted), relative to M40's engine through M56's Q-model, CORE10
   and the identification of the CORE10 point by (nr2, ni2) = (q/2, -r/2): the standard of 13aaadad, now at 1237
   points.**
   - Read: `c10.Core.krawczyk_param` and `rows_on_box` are sound (coefficients enclosed over the parameter box P,
     F(m, P) and J_x(X, P) enclosed, strict inclusion K(X, P) in int X, rows enclosed on X x P); P = the real parts
     of the E_T box's g, s balls, which contain the true parameters (h = 1 exact; refine.py: h* dyadic, exact).
   - Rerun in my code at **all 1127 points** (`review/ref81_all.py`, `ref81_all.txt`; 400 bits, E_T box 2^-120, and
     1000 bits, 2^-300 at seven points: the six closest to g = s = 0 where my X box, of radius 2^-rho max(|x|, 1), is
     coarser than the lane's, and 54315, whose jet overflows float64 and needed the acb start): E_T certificate
     rerun (the M79 referee's engine, my driver; det C_{J,I} != 0 on every box), q and r evaluated from the Q-model's
     u2_200, u1_200 on the box, Newton from M81's 25-digit point, **my own parametric Krawczyk on M65's FastPoly
     evaluator** (not M81's evaluator): PASS at every point, the (nr2, ni2) balls overlap (q/2, -r/2) at every point
     (match at the Newton point at most 1.7e-106 relative), all five rows certified at every point, **signs identical
     to M81's at all 1127**. The 110 new points: verdict 3 (all 110 excluded in my code, five rows, signs equal).
   - What the certificate implies, and what it does not: for every p in P there is exactly one zero x(p) of
     core[0..4] in X, so at the true E_T parameters a regular real CORE10 stage-9 point x* with all five rows
     non-zero; its nr2, ni2 lie within about 2^-100 (relative) of q/2, -r/2. That x* is *the* CORE10 image of the
     jet is the identification: the dictionary (q = 2 nr2 accepted as an identification, M40 verdict 4; ni2 = -r/2
     CLAIM, M63; c6e4bc52) plus the uniqueness of the match among the fibre points. Uniqueness is not an interval
     statement anywhere (nor in 13aaadad); the lane did not check it at all (Errors 1); I checked it (verdict 2):
     at 31 of my 32 sample points exactly one real fibre point has these (nr2, ni2), the next one at scaled distance
     1.2e-2 or more (the 32nd, next to g = s = 0, not completed), and at 241 points exactly one fibre point among the
     elimination's candidates. So the grade
     carries the footing of 13aaadad, no more.
2. **The decisive question: is the elimination shortcut equivalent to M65's construction?** (`result.md` Sec. 1
   step 2, Sec. 5, Sec. 9 first idea; `c10.Core.start`, `points.py`). **Yes, at every point where I compared;
   accepted as a method, with one gap in the lane's procedure (no uniqueness check), closed here by the audit.**
   - The algebra: core[0], core[2], core[3] are linear in s2v (checked: s2v-degree 1; core[1], core[4] have degree
     2). With (h, g, s, nr2, ni2) fixed, every common zero of core[0, 2, 3] satisfies R1 = a0 b2 - a2 b0 = 0 and
     R2 = a0 b3 - a3 b0 = 0 (also where a0 = b0 = 0), so its s1v is a root of Res_nr3(R1, R2) unless that resultant
     vanishes identically (the code would stop). A solution is missed only where b0 = 0 (s2v undetermined), where
     R1(s1v, .) is constant in nr3, or where the root sits at a degenerate leading coefficient: non-generic, and a
     miss would show as "no start" or as a wrong candidate failing the keep test, never as a silent wrong point.
     Extra roots are harmless: a candidate is used only if Newton on all five core rows, with all five unknowns free,
     converges to a point that keeps nr2 = q/2 and ni2 = -r/2 (to 2^-133 at 400 bits), and the final match is at
     least 106 digits. A wrong root could therefore be picked only if a second fibre point had the same (nr2, ni2)
     to about 100 digits.
   - M65's construction rerun (`review/ref81_check.py`, `ref81_fibre.py`, `ref81_fibre2.py`; `ref81_sample.txt`; my
     seed 8123, all 32 points): msolve's real fibre of core[0..4] at a rational point next to the target (68-148 real
     points; 230-980 s each), every real point continued to the target (float64 with an arb polish; where float64
     fails, arb at 256 bits). **At 31 of the 32 points exactly one real fibre point matches (q/2, -r/2), and it is
     M81's point (to 1e-15)**; the next real fibre point lies at scaled distance 1.2e-2 to 0.91 (median 0.21) in
     (nr2, ni2). Paths that no tracker followed start at least 0.11 away in (nr2, ni2) (most of them more than 10) at a
     rational point within 5e-3 (relative) of the target. At u47693 the
     first trackers lost the matched path (it moves 0.008 in (nr2, ni2) for 6e-6 in g, condition 4e8); the grid
     tracker `track_robust` and a direct Newton walk connect msolve's box to M81's point. At the edge case 52979
     (g = s = -0.0010, where the lane needed 1000 bits) the continuation did not complete: 28 paths starting within 10
     in (nr2, ni2) were lost (two at 6e-4 and 3e-3) and two paths jumped to one limit; there uniqueness rests on the
     audit (one keeper, M81's point) and the certificate on my 1000-bit rerun. At all 32 points my
     Krawczyk and rows (`ref81_check.py`, or `ref81_all.py` where the float64 continuation missed the match) repeat
     M81's signs, all five rows certified.
   - Audit of the elimination's candidates (`review/ref81_audit.py`, `ref81_audit.txt`: the 32 sample points and 100
     random points, seed 4242, 131 distinct; and all 110 new points, `ref81_newpts.txt`): every candidate with
     residual < 1e-6 (1-27 per point) continued with all five unknowns free, in arb at 256 bits: **at all 241 points
     exactly one distinct fibre point keeps (nr2, ni2) (to 1e-12), and it is M81's point**. The other small-residual
     candidates converge to fibre points with other (nr2, ni2) or not at all: the residual ranking (relative to the
     term scale, where non-solutions reach 1e-7..1e-10) is weak, the keep test is what decides, and it works
     (53478, where the lane's first candidate was the wrong sheet in float64).
   - A pitfall the lane met and I met again: float64 Newton on CORE10's stage-9 core stalls at 1e-8..1e-7 relative on
     ill-conditioned fibre points and fails outright at points with coordinates up to 1e35 (30 of 72 msolve points
     lost at the first sample point); my first audit, in float64, falsely reported four "other" keepers and one
     point without a keeper; in arb all five are M81's point. Only multiprecision limits may decide identity.
3. **110 new real points of E_T over h = 1, all in D_ell; E_T(R) meets h = 1 in at least 1237 certified points, 544
   in D_ell** (`result.md` Sec. 0 item 6, Sec. 3; `newpts_summary.txt`). **ACCEPTED (exact, computer-assisted, on
   M56's Q-model)**, the standard of b86eef18.
   - My certificates at all 110 (`review/ref81_newpts.py`, `ref81_newpts.txt`; starts from M81's arcs, re-tracked and
     polished on h = 1, then my driver of the M79 referee's engine): Krawczyk PASS on 'ET' at h = 1 (400 bits, box
     2^-120), real midpoints (conjugation-symmetric box: the unique zero is real), g, s bounded away from 0, D_ell sign
     + on every box, and **det C_{J,I} != 0 on every box**. My certified (g, s) are at scaled distance >= 3.06e-4 from
     the 1127 and >= 1.28e-2 from each other (box radii 2^-120): 110 new distinct points.
   - **The missing rank certificate.** Membership in E_T does not need it: a zero of 'ET' with g s != 0 gives
     C_I w + v_P c_P + v_u c_u = 0, so v(y) is in Pi(y) for any column set I (M65 Sec. 4.1; M79 REVIEW verdict 1 (i)).
     Rank C = 26 is in fact implied by the lane's own certificate: the Jacobian of 'ET' has the block [0; C_I] in the
     26 w-columns, so a Krawczyk PASS (every Jacobian on the box invertible) forces rank C_I = 26, and rank C <= 26 is
     bcdabf6c. I also certified it directly (det C_{J,I} on the box) at all 110. Statement of b86eef18 therefore
     holds for all 1237 points (new fact below).
   - Stage 10 at the 110 in my code: Krawczyk PASS, overlap, five rows certified, signs equal to M81's at all 110
     (one, 52174 minus 313, near g = s = 0, at 1000 bits / box 2^-300 as the lane). The audit finds exactly
     one fibre point keeping (nr2, ni2) among the candidates at all 110.
   - That the 110 lie on the component through M65's jet is numerical (they were reached by arcs from the 434, which
     are M79's numerical monodromy points), as for b86eef18.
   - Small error: `newpts_summary.txt` labels its g, s "certified box midpoint"; they are the float64 kernel-form
     polish (within 2.4e-9 of the certified midpoints; Errors 4).
4. **Signs: no row is sign-definite on the sample; all 32 sign patterns occur in D_ell** (`result.md` Sec. 2, 8).
   **ACCEPTED (exact signs at 1237 points; reproduced in my code at all of them).** I added a check
   (`review/ref81_signs.py`, `ref81_signs.txt`): no row's sign follows any of the 32 products of the signs of g, s,
   g - 4 + 4s, q, r on the 434 D_ell points (best agreement 0.18 on the [-1, 1] scale; 0.16 outside), and no pair of
   rows has correlated signs (|mean product| <= 0.21). So no sign mechanism of K66's kind, row by row or up to these
   factors.
   But "each row vanishes on E_T(R)" (Sec. 2, Sec. 8) does not follow from the signs (the points need not be joined
   inside D_ell by arcs of E_T(R)); it is a numerical statement from the arcs (verdict 6; Errors 2).
5. **Item 3: thirteen refined arc points, all excluded with five rows certified** (`result.md` Sec. 4, `refine.txt`).
   **ACCEPTED (exact, computer-assisted)**, same footing as verdict 1. Rerun in my code at four of them
   (`review/ref81_newpts.py` on `review/refine_args.txt`, `ref81_refine.txt`: 7900+ step 1922, 28086+, 42134-,
   43539+, at refine.py's dyadic h*): E_T certified at h* (det C_{J,I} included), one keeper, Krawczyk PASS, five rows,
   signs equal to `refine.txt`. The other nine (two at 1000 bits) rest on the lane's code (read, sound). Exact at the
   points only: the arcs between them are numerical.
6. **Item 2: the real arcs** (`result.md` Sec. 3, `arcs_summary.txt`, `compare_arcs.txt`, `polish_check.txt`).
   **Accepted as numerical (float64, uncertified continuation)**, with the lane's own limits: single row values below
   about 1e-12 of the term scale are indicative only (the relaxed CORE10 continuation; `compare_arcs.txt`: the
   per-half-arc minima reproduce at full convergence to 0.00 above 1e-12, 0.54 below 1e-14), 15 % of the sampled
   steps have no rows, 577 of 750 half-arcs are truncated (2000 steps or |X| > 1e8), and the arcs are pieces, not
   components. "No common near-zero of the five rows away from g s ~ 0" and the 843 resolved sign changes (other rows
   at median 1e-8.7) are numerical statements about these pieces. Not rerun (the 1.06e6 steps); the refined points
   (verdict 5) are the exact anchors. Passing turning points in h instead of stopping (a change of the brief) is
   documented and harmless.
7. **The g^2 law** (`result.md` Sec. 0 item 3, Sec. 2, 3, 8, 9). The fit reproduces from the lane's records
   (`ref81_signs.txt`: log10 N = -7.77 + 1.91 log10 |g| on the 434 D_ell points, residual 1.57 decades; 2.16
   outside; per row slopes 1.7-2.3).
   **Numerical as a trend on the sample; the structural reading ("the five rows degenerate together at g = 0 in
   CORE10's chart; the small N on E_T(R) is that degeneration, not a closeness of E_T to a stage-10 jet") is
   heuristic and not supported in general.** My scan on the stage-9 cover (`review/ref81_gscan.py`,
   `ref81_gscan.txt`, arb at 256 bits, h = 1, s fixed, g -> 0, from 30 real fibre points of three sample fibres at
   s = -0.157, -1.388, +0.217): three branches reach |g| < 1e-6 (one per fibre), and on each **core[8], core[5],
   core[9], core[6] fall like |g| (one decade per decade) while core[17] tends to a non-zero value (1e-11.2, 1e-9.7,
   1e-10.7 of its term scale), so N does not tend to 0**; on the branches followed to |g| ~ 0.03-0.06 before they were
   lost, N falls with slopes 1.5-3.5 (s = -1.388: from 1e-11.5 to 1e-14.6 between |g| = 0.29 and 0.029); the other
   paths were lost (fold or tracker failure) early. So on the cover the behaviour at g -> 0 is branch-dependent, and
   the five rows do not all vanish at g = 0; the small N of E_T(R)'s points near g = 0 (1e-15 .. 1e-17 at |g| ~ 1e-3)
   is far below the g -> 0 limit of these branches. A scale-free closeness measure would need the vanishing order
   branch by branch (the lane's next step 5). Not derived; an unexplained regularity (U28).
8. **Internal checks** (`xcheck_iv.py`, 45 points; `compare_arcs.txt`; `polish_check.txt`): accepted as internal
   checks; my reruns (verdicts 1-3, 5) replace them as evidence. A flaw in `xcheck_iv.py`: its parameter box is
   2^-119 relative around the 40-digit midpoints, while the E_T box has radius 2^-120 max(|g|, 1); for |g| or |s| < 1/2
   that box does not contain the E_T box, so at such points the internal check is not parametric (Errors 5).
9. **Methods** (`result.md` Sec. 5, 9, 11): the elimination transport (0.2-1 s against msolve's 230-980 s here,
   164 s for M65) is right and reusable, provided every small-residual candidate is followed and uniqueness of the
   keeper is checked (verdict 2). "float64 resolves CORE10's rows to about 1e-14 of their term scale" is supported by
   the lane's comparisons at certified points (`polish_check.txt`; numerical).

## Errors and overstatements

1. `result.md` Sec. 0 item 1, Sec. 1 step 2-3, Sec. 2, Sec. 11 ("the CORE10 stage-9 point with nr2 = q/2, ni2 = -r/2
   found by elimination and certified by a parametric Krawczyk"): the certificate gives a CORE10 point whose (nr2, ni2)
   balls overlap (q/2, -r/2), to at least 106 digits; that it is the jet's image needs the match to be unique, and
   `points.py` stops at the first candidate whose Newton limit keeps (nr2, ni2) without looking at the others. Correct:
   "... the CORE10 point matching (q/2, -r/2) to >= 106 digits; unique among the real fibre points at the referee's
   sample and among the elimination candidates (referee, verdict 2)". Also Sec. 1 step 2 ("at 1126 points the first
   candidate") describes the code of 15:50; the 400-bit run of 15:39 has no `c10_cand_used` field at 1123 points (it
   was started before the candidate loop existed); harmless, since every record carries its match (>= 106 digits) and
   my audit finds the first candidate to be the only keeper there.
2. `result.md` Sec. 2 ("So each row vanishes somewhere on E_T(R) ∩ D_ell or on the arcs joining these points") and
   Sec. 8 ("(exact signs, sample) ... Each row vanishes on E_T(R)"): opposite signs at points that no known arc joins
   inside D_ell imply no zero. Correct: "each row takes both signs on the sample (exact); along the numerical arcs each
   row changes sign (numerical)".
3. `result.md` Sec. 0 item 3, Sec. 3 ("Why N is smallest there: the g^2 law ... So the five rows degenerate together at
   g = 0 in CORE10's chart, and the small N on E_T(R) is that degeneration, not a closeness of E_T to a stage-10 jet"),
   Sec. 8: a fit with 1.6 decades of scatter is stated as a law and its reading as a finding. On the cover the
   behaviour at g -> 0 is branch-dependent (verdict 7). Correct: "On the sample log10 N falls with log10 |g| with slope
   about 2 (fit, numerical); whether this is a degeneration of CORE10's chart at g = 0 is open (U28)".
4. `result.md` Sec. 3 and Sec. 11 ("rank C = 26 was not certified at the 110"): it is implied by the Krawczyk PASS
   (verdict 3) and is now also certified directly. `newpts_summary.txt` labels its g, s "certified box midpoint,
   float64"; they are `refine.py`'s float64 kernel-form polish (`o['g'] = float(Yp[9])`), within 2.4e-9 of the
   certified midpoints (`ref81_newpts.txt`): the distinctness margins (3e-4, 1.3e-2) are unaffected.
5. `xcheck_iv.py` (internal check, `result.md` Sec. 2): its parameter box (2^-119 relative to the 40-digit
   midpoints) does not contain the E_T box (radius 2^-120 max(|g|, 1)) where |g| or |s| < 1/2, so there the "second
   implementation" is not parametric. It was labelled internal, and my verdicts do not use it.
6. `result.md` Sec. 0 item 1 and NOTES ("0.2 s per point against M65's 164 s fibre solve"): right for the start; my
   timings (0.2-1 s for the elimination, 230-980 s for msolve's fibre with 2 threads at 3-4-digit rational points)
   agree.

## Graph changes

New facts (group Q2, after b86eef18 in `layout.toml`):
- 141d5b89 "E_T(R) meets h = 1 in at least 1237 points, 544 in D_ell (M79, M81)" (side result): proved, exact |
  ACCEPTED (verdict 3), and M79 REVIEW verdict 6 for the 1127 (covers); supersedes b86eef18; depends on M40's engine,
  python-flint, bcdabf6c.
- 9ce2c912 "Stage 10 excludes the 1237 certified real E_T jets over h = 1 (M81)" (finite statement): proved, exact |
  ACCEPTED (verdicts 1, 2, 4); depends on 141d5b89, CORE10, M40's engine, python-flint; the identification's footing
  (M40's q = 2 nr2, c6e4bc52's ni2 = -r/2) in its note, as for 13aaadad.
Changed facts:
- b86eef18 "E_T(R) meets h = 1 in at least 1127 points, 434 in D_ell (M79)": status superseded (by 141d5b89), note.
- 30948700 "Theorem 1, container form": notes only: dimension pointer to 141d5b89; a note "Stage 10 on the set"
  (1237 + 13 real jets excluded, a sample, not a decision) replaces "M81 (CLAIM, unrefereed)".
- 45dd7b17 "(R_A) over R", 13aaadad "Stage 10 excludes the real E_T jet (M65)", dd5bb762 "Support of (AX)(i) at stage
  10 is E_T": notes only (pointers to 141d5b89, 9ce2c912).
`swarm/sw facts check`: 0 errors, 1 known warning (0e3b3ff8).

## Knowledge changes

- K66 (`mathematics.md`, index line): rewritten: E_T(R) has 1237 certified points over h = 1, stage 10 excludes all,
  every row takes both signs and follows none of the obvious factor signs; the arcs (numerical); scope and evidence.
- K46 (`methods.md`, index line): rewritten: a bullet on CORE10 at a real E_T jet (elimination start, keep test,
  uniqueness in arb only, float64's failure on CORE10's stage-9 core, arb continuation), and on the Krawczyk PASS
  giving rank C_I = 26 and the E_T box radius 2^-rho max(|m|, 1); scope and evidence.
- `attempts.md`, (AX)(i): an M81 line; I56 moved to "tried in round 10"; I58, U28, U29 in the open leads.
- `review_log.md`: a section "Review of M81".

## Ideas and unexplained observations

Set in `rounds/R10/IDEAS.md`:
- I56 (tried by M81): worked as far as a sample can: every certified real point of E_T over h = 1 (1237, 544 in
  D_ell) is excluded by stage 10, exact; the arcs numerical; no completeness (Route B's wall).
- New I58: stage 10 at E_T's complex points (M81 `result.md` Sec. 7 item 4): the elimination start and a complex
  parametric Krawczyk at the certified complex points of 902f1626, numerically at M79's whole union.
- New U28: the size of the five rows on E_T(R) falls with |g| (slope about 2 on the sample), while on the cover the
  behaviour at g -> 0 is branch-dependent (verdict 7).
- New U29: three rows change sign within dh = 0.005 on the arc through 7900 (+) while the other two stay at 1e-12.4.
Not taken up as entries: "normalise the rows by g^2" (inside U28); "certified arcs by interval continuation" (M81
`result.md` Sec. 7 item 3; in I56's state as the next step of Route B); "second engine over R by M63's F1..F5" (Sec. 7
item 6; the referee's FastPoly rerun is a second evaluator of CORE10, not of the jet functionals: still open, in I56).

## Open ends

- Cluster M81/ARCS (30244094, running; the arcs through all 1127 starts, no stop at D_ell's boundary, 20000 steps):
  a cluster-result check when the output is copied (`swarm/M81/cluster/README.md`; summary by `summarize_arcs.py`).
  Its crossings of h = 1 can be certified with `refine.py` (M81_H1=1) or my `review/ref81_newpts.py` (which also
  audits the candidates) and would extend 141d5b89 and 9ce2c912 by a restatement.
- `rounds/R10/STRATEGY_i.md` Route B (line 105: "M81 has done the 1127 points over h = 1 (CLAIM, unrefereed)") and
  lines 54-55 are now stale (verdict 1); I did not edit the assessor's file.
- Smallest next steps: certified arcs (interval continuation of the pair (E_T point, CORE10 point) with one row's sign
  per box; the lane's estimate 1e3 boxes per arc at 5 s); the vanishing order of the rows at g = 0 branch by branch
  (U28); I58 over C.
