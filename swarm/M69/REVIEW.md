Last updated 2026-11-22 16:16 by the batch referee of M68, M69, M73 (Claude Opus 5.5)

# Review of M69: is X38's conic intrinsic? (U13 with I25(a); prior-art check; no lane)

M69 is no lane: its prior-art check (`PRIOR_ART.md`, `prior/`) answered the question and recommended not to launch;
the user closed U13 and the second-plane campaign on 22 Nov (R10 IDEAS U13, I25). This is the short referee that
`rules/ORCH.md` ("A lane's life", step 2) requires before the findings enter the graph or the knowledge base,
batched with M68 and M73.

**Read:** `PRIOR_ART.md`, `MISSION.md`, every script and log in `prior/` (`line_certs.py`, `m69util.py`,
`level5_syzygy.py`, `excluded_cols.py`, `block_rank.py`, `section_rank.py`, `s9_fibre.py`, `sign_symmetry.py`);
X38 `result.md` (structure), `theorem.md` Sec. 4, `quadric_records.md`, `REVIEW.md` v7, v9, v12-14; facts
[[97c10cc1|(AX)(i) at stage 11 on the plane h0 = 3 (X38)]], [[72c2e645|Plane certificates from line certificates
(X38)]]; K55, K64, K65, K67; R10 IDEAS U8, U13, U18, I25.

**How I ran things:** the scratch copy of HEAD 9035b44 used for M68, X38's untracked work files (`core11.pkl` and the
three orders' structures, regenerable by `swarm/X38/reproduce.sh`) linked in read-only; cores 10-11, `ulimit -v` 3 GB,
peak 1.34 GB. Commands in `review/rerun.sh`, logs in `review/`. About 15 min of computing.
- `line_certs.py rebind` (M69's script, X38's verifier) on two lines M69 did not use, as predictions: (7, 3 + 5t,
  -11 + 4t) in the new plane h0 = 7 (197 s) and (2 + 3t, -5 + 7t, 9 - 4t) with h, g, s moving (483 s), at
  2147483647 (P1). All six certificates pass X38's full identity (902 rows).
- Own legs (no import of `m69util`): `review/ref_gcd.py` (gcds of the stored denominators, the recorded linear loci
  stripped, the rest compared with the restrictions of Fq, of the cubic Fc and of a control cone
  Fx = 48 g s - (g - 8h)(g + 13h)); `review/ref_level5.py` (M69's syzygy test, copied, at five new points);
  `review/ref_fq_fibres.py` (the stage-9 fibres on Fq by msolve, where M69 used Singular).

## Verdicts

1. **The orders degasc and degasc_r7 share the homogeneous quadric cone Fq = 48 g s - (g - 8h)(g + 14h); degasc_rev
   does not; the cubic extension is excluded.** **CLAIM (exact mod p on lines: P1 on eight lines, two of them new,
   P2 on two).**
   - My gcd reading of all eight stored line triples gives M69's result: beyond h^9 g^5 s^9 (g - 2h)^2 (g + 4h) (the
     powers present on each line), gcd(degasc, degasc_r7) is exactly Fq's restriction (degree 2) on every line, the
     cubic divides only on h0 = 3 (where it agrees with Fq), the control cone never; the gcds with degasc_rev have
     nothing beyond the linear loci (`review/ref_gcd.txt`).
   - Predictions: on the new plane h0 = 7 and on the new general line the shared factor is again exactly Fq's
     restriction, and degasc_rev shares only the lines (`review/ref_gcd_newlines.txt`, `ref_rebind_h7.txt`,
     `ref_rebind_3d.txt`). On h0 = 7 Fq's restriction splits over F_P (two linear factors).
   - The identification argument (PRIOR_ART test 4: the shared surface has degree 2 by the general line; a quadric
     containing X38's conic is c Fq + (h - 3) l; four non-collinear points of the plane h = 1 force l = alpha (h - 1);
     the h0 = 5 line forces alpha = 0) is correct; Fq is non-degenerate (determinant of its form -64512), so
     irreducible. The cubic's exclusion through K55's mirror (a shared cubic would bring the mirror conic
     -48 g s = (g - 24)(g + 42) into X38's gcd on h0 = 3) is right as an argument.
2. **Mechanism: one syzygy avoids the columns both orders leave out.** At every point tested the support columns of
   cofactor degree <= 5 carry an 8-dimensional syzygy space K5; on Fq (and only there among the points tested) K5
   restricted to the 15 columns left out by degasc or degasc_r7 has rank 7, so one syzygy lies in both sections'
   columns and both determinants vanish; on degasc_rev's left-out columns the rank stays 8. **CLAIM (exact ranks mod
   P1 at points).** Rerun with new points (`review/ref_level5.txt`, 49 s): rank 7 on A, C and A + C at two points of Fq
   (h0 = 7 and a random h0), rank 8 on the cubic at h0 = 7, on the control cone and at a random point; dim K5 = 8 at
   all five. The reading follows (a syzygy supported on a section's columns makes them dependent). Why the Pluecker
   coordinate of the 15 columns vanishes exactly on a quadric cone is not explained (U18).
3. **The support and the three sections are canonical; the full support keeps rank 1000 and is consistent on F; no
   level of the degree filtration drops rank there.** **CLAIM (mod p, points; read).** Logs read
   (`support_compare.txt`, `section_rank_p1.txt`, `block_rank_p1.txt`), not rerun (the fresh mode needs a Singular
   lift).
4. **The stage-9 fibres on F and on Fq are reduced with 536 points.** **CLAIM (mod 65521, points; two engines).** M69:
   Singular at 16 points on F and Fq. Mine: msolve (vdim and a squarefree eliminant of degree 536) at 10 further points
   of Fq (h0 = 1, 5, 7 and seven random), with the escape plane 5g0 = 12h0 as positive control (vdim 533 at three
   points) (`review/ref_fq_fibres.txt`); M68's `plane_candidates.py` found vdim 536 at six points of the cone too. So
   Fq is in neither of M68's loci D, B.
5. **The certificates have degree about 1600 in h.** On the line (3 + t, 1234, 567), where only h moves, the three
   denominators have degree 1595, 1602, 1603; on lines with h fixed 1583-1591; with h, g, s moving 1636-1643 (two
   lines, mine included). **CLAIM (exact mod P1, one line for the h-degree).** Reproduced from the stored files.
   - The consequence "a certificate over F_p(h0) by X38's interpolation needs about 1600 planes' worth of samples
     (about 1600 x 100 core-h)" is **heuristic**, and right as a planning estimate: interpolating in h needs at least
     deg_h + 1 values of h, each with a plane's data, whatever the residual. I25(c) is walled by size.
6. **Not intrinsic to (i), not in U8's locus, not in a recorded locus.** The artefact reading is **accepted**: on Fq
   the full support keeps its rank (verdict 3), degasc_rev's denominator does not vanish there (verdict 1), and by X38
   `theorem.md` Sec. 4 a point where the support has generic rank and is consistent is off V(J_S); so the shared
   factor is a property of the column choices. "Not in U8": verdict 4. "Not recorded": X38's `quadric_records.md`.
7. **Recommendation (do not launch; no cluster campaign).** Sound; the user closed U13 and the second plane on 22 Nov.

## Errors and overstatements

None of substance. Two precisions:
1. `PRIOR_ART.md` "Answer in short": "on Fq, and only there among the points tested": the points tested were 13 (M69)
   and 5 (here); the statement is about samples, as the evidence line says.
2. R10 IDEAS I25 state: "(c) walled by size: ... need about 1600 planes' worth of samples": the degree is measured
   (CLAIM, one line), the cost a heuristic estimate (verdict 5); rewritten so.

## Graph changes

`swarm/sw facts check`: 0 errors (the old warning on 0e3b3ff8 only). No new fact: the shared cone is a property of one
certificate method (K64), not of (i). Changed:
- 97c10cc1 "(AX)(i) at stage 11 on the plane h0 = 3 (X38)": body note (no evidence or status change): the residual
  conic is the plane section of the quadric cone Fq shared by the orders degasc, degasc_r7 on every plane tested
  (verdicts 1-2, CLAIM), so the residual of a further plane is predictable; `updated`.

## Knowledge changes

- K64 (methods.md) rewritten (Lesson, Scope, Evidence, index line): how two certificate orders share an artefact locus
  through one syzygy, and the check against a third order (verdicts 1, 2, 6).
- `attempts.md`, (AX)(i): M69 line (the plane route over F_p(h0) walled by the h-degree about 1600; a further plane
  predictable but deciding one h0); "Not tried" rewritten (other planes closed by the user, F_p(h0) walled).
- `review_log.md`: rows in "Short referee of M68, M69, M73 (22 Nov)".

## Ideas and unexplained observations

- R10 IDEAS U13: state rewritten (explained, with the grades of verdicts 1-2, 6 and the prediction on h0 = 7).
- R10 IDEAS I25: state rewritten ((a) done, prediction checked on h0 = 7; (c) walled: degree measured, cost
  heuristic; closed by the user; (b), (d) open).
- R10 IDEAS U18: the cone's homogeneity stays unexplained (verdict 2); see M68's review for the grading.

## Open ends

- The second prime for the h-degree and for the syzygy test (M69 did tests 2, 5 at P1 only); not needed for any
  decision now.
- K67 ("three parameters: no method yet") could name the measured h-degree as the wall of X38's route over F_p(h0);
  left to the orchestrator (outside this review's scope).
