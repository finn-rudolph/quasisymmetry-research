Last updated 2026-11-23 01:10 by the prior-art checker of M74 (Claude Opus 5.5)

# M74 prior-art check: the odd stage-10 block, M40's (R) one stage up (R10 IDEAS I42)

The question (the orchestrator and the user; I42 of `rounds/R10/IDEAS.md`; `rounds/R10/panel/answer_opus.md` Sec. 3;
`rounds/R10/panel/SHORTLIST.md` route R3, shortlist #1): reduce the linearised odd rows of stages 4-10 of M40's engine
by M70's monomial-pivot staircase. Either the odd sector is square again (then H and E_T have stage-10 analogues with
a dimension count), or a jet-independent row involves only (dP, du11) with alpha v1 + beta v2 a monomial times g s,
which would give (AX)(i) at stage 11 on h g s != 0 by an identity. Kill: every row that sees (Pp, q11) also sees
another odd column. Aim (the user): understanding the structure, aimed at (i).

Evidence words of `rules/COMMON.md`. Everything below is exact mod p relative to M40's engine (fact 388e24d8), one
engine, nothing refereed: CLAIM.

## Answer in brief

1. **The first test answers the question, negatively on both alternatives.** The odd stage-10 block is neither square
   nor does it isolate (dP, du11). M40's engine at LTOP = 10 has 44 odd rows (stages 4-10: 1, 1, 4, 4, 9, 9, 16) on 37
   odd kernel coordinates (levels 3-9) plus Pp, q11. M70's staircase, with (h, g, s) symbolic mod 67108859, first
   reproduces M70's 22 pivots and core rows exactly. It then finds 7 more monomial pivots in stage-10 rows, each an
   integer times h^a s^b, with no g. It ends at a **15 x 6 odd core**: M70's six rows (stages 8, 9) plus nine stage-10
   rows, on (o3_0, o3_2, o3_3, o4_2 | Pp, q11). **Every one of the 15 rows sees all six columns**, with jet-dependent
   entries of up to 120038 terms. No row is supported on (Pp, q11) alone, and **no constant combination of the 15 rows**
   kills the four C columns. At a numeric slice a constant combination means one with coefficients rational in
   (h, g, s) alone. The kill criterion is met.
2. **No identity of any kind can do it.** The slice core is jointly affine in the even coordinates of levels 6-9. So
   one can solve for explicit points of the coordinate space where v(y) lies in Pi10(y). At three such points the
   original 44 x 39 matrix of a fresh build has rank C10 = 33 (the generic value), rank M10 = 34, Pi10 = span(v), and
   v1 + v2 = g s != 0. Any identity "Pi10 inside {a + b = 0}", or any other identity that forces v outside Pi10, would
   fail there.
3. **The shape is M66's count.** The odd sector at stage 10 is **overdetermined by 9**, not square: 44 rows against
   39 - 4 = 35 effective unknowns (C10 has a 4-dimensional kernel, the free odd directions). At random points of the
   coordinate space rank C10 = 33 and rank M10 = 35. The nine excess rows are the nine odd functionals of M66
   (eed8cb38: 14 = 5 invariant + 9 odd). The analogy with the even side is exact: stage 10 puts nine new rows over M70's
   6 x 6 odd core, as it puts F1..F5 over the even core EC9.
4. **The stage-10 analogues of H and E_T.** The odd tangent space at stage 10 projects into the one at stage 9, so
   Pi10 ⊂ Pi9 and the stage-10 analogue of E_T lies over E_T. At an E_T jet the six old core rows fix w. The nine new
   rows then become an affine system in the coordinates the stage-9 jet leaves free; in fact only e7_4 and e8_6 enter,
   with rank 2. So "v in Pi10 for some value of the free coordinates" is **7 conditions on the curve E_T** (heuristic
   count; H10 = {Pi10 != 0} has expected codimension 10 against 1 for H). **At both known E_T jets, (23, 26, 11) mod 43
   and (1, 3, 39) mod 53, no value of the free coordinates puts v in Pi10.** The affine system there has rank 2 and
   augmented rank 3. So M40's criterion one stage up, (R_A^(10)), holds exactly where (R_A) fails, and is expected to
   hold for all parameters. But it is a statement on E_T, not an identity.

**Recommendation: do not launch M74.** The question is answered, and the identity route is dead. What is left (the
seven conditions along E_T) is another family of functions on E_T. It belongs as a cheap add-on in I44's pipeline (one
plane section of E_T, gated on P31). It is not a lane of its own (MISSION.md).

## Closest earlier attempts

- **M40** (round 8; `swarm/M40/theorem.md`, `result.md`, `REVIEW.md`): re-centring, Theorem 2 (v in Pi at stage 9),
  (R) => (i), (ii-a). (R_A) fails on the curve E_T (facts accd84a5, 45dd7b17). The engine `m40_engine.py` has had
  stage 10 since then, used by M63/M70 for the *even* stage-10 rows (`Slice` in `swarm/M63/m63lib.py`;
  `swarm/M70/prior/ext10_check.py`), never for its odd rows. M40 Sec. 5 says that prescribing more of the re-centring
  vector gives no test lighter than stage 10. That is about the stage-10 decision. The question here is the analogue
  at stage 11.
- **M70** (round 10; `swarm/M70/result.md` Sec. 1, `REVIEW.md` verdicts 1-3; facts bcdabf6c, e5f61417, 176699ef): the
  exact stage-9 odd core N (6 x 6), rank C <= 26 by four kernel vectors, the even core EC9. Stages 4-9 only. Its
  `oddcore_q.py` is the staircase reused here, with the same greedy rule.
- **M63** (round 9; `swarm/M63/result.md` Sec. 3-4, 9 I-b; facts d23b8cb5, 584ee5f0, f306189d): the invariant (even)
  stage-10 structure, five functionals. Item I-b **predicted** "cokernel 14 at stage 10 (5 in the invariant sector + 9
  in the odd one)", to be tested "with the odd rows of M40's engine". That test is the first part of this check.
- **M66** (round 9; `swarm/M66/result.md` Sec. 2.5, 5.1; fact eed8cb38): at general axis jets, 14 stage-10 functionals
  = 5 invariant + 9 odd, with the odd partners of the free directions of rank 3 of 4. Near the invariant family the
  odd-type ones appear as t (N(e) n(e) + O(t^2)), "N the nine new odd rows", applied to the kernel direction n of H.
  No sign or identity was found (K71: "odd functionals carry no sign"). The count measured here is M66's. What M66 did
  not have is the reduction in M40's coordinates against (dP, du11).
- **X41** (round 10, running, Codex; `swarm/X41/NOTES.md`, bulletin LEMMAs to 23:52): the first-order system J along the
  symmetric family L (in the variables (s0, s_j, nr_j, ni_j), even sector, s0 -> 0), with Sigma_9 a curve, Sigma_10
  nine points, Gamma_11 finite. That is a different linearisation: across L in the invariant sector, not the odd
  sector at invariant jets. It fits the picture "stage 11 is the first stage with margin at first order" but shares no
  computation with I42.
- **M56, M65** (facts 773c608c, b7c9bea6, 13aaadad): det S and Pi at real stage-9 jets. Stage 9 only.
- Ledger: `knowledge/attempts.md`, (AX)(i), lines M40, M63, M66 (Q5 section), M70, M73. K28 (re-centring sees only
  the z-type rows), K71 (the stage-10 structure is for meaning, not a route), K63 (no all-parameter F4 of E_T).

## What is new

The odd stage-10 block in M40's coordinates had never been built or reduced. The panel called it "never computed: no
known wall", and that is right. What is new here (all CLAIM, exact mod p, one engine):
- its shape (44 x (37 + 2), rank C10 = 33, rank M10 = 35 at random points). The level-9 odd coordinates enter only
  the four z-free odd rows (x^6, x^4y^2, x^2y^4, y^6), with constant entries, rank 4. This is the odd analogue of
  d23b8cb5 (a). Of the even level-9 coordinates only e9_6 enters, and only in the Pp, q11 entries of those four rows;
- the staircase: 22 + 7 monomial pivots (integer x h^a s^b), the 15 x 6 core, the four zero columns o8_4, o9_0, o9_5,
  o9_6, every core row full;
- no jet-independent combination; explicit coordinate-space points with v in Pi10;
- Pi10 ⊂ Pi9, the reduction of "v in Pi10" over E_T to a 9 x 2 affine system in (e7_4, e8_6), and its
  inconsistency at both known E_T jets.

## Expected failure mode (from what was known; now measured)

The count of M63 I-b and M66 predicts an overdetermined odd block: nine new odd functionals over a stage-9 core that
is already square. Overdetermined blocks with jet-dependent entries have no reason to contain a row in (dP, du11)
alone. The "identity" hope rested on the analogy with rank C <= 26. But that identity came from **constant top
blocks** (B8 and the parameter-only 8 x 5 block A7 on level 7). The new stage-10 rows meet the stage-9 core columns
o3_0, o3_2, o3_3, o4_2 only through large jet polynomials (116-681 terms per entry in the symbolic build, before
elimination; 77-1844 in the slice core after it). The
route stops exactly there. The monomial pivots of stage 10 all fall on top-level columns (o7_4, o8_0, o8_5, o9_1..o9_4)
and none on the core columns.

## Cheapest decisive first test (run; about 70 minutes of wall time, under 10 minutes of compute)

All runs: `taskset -c 4-7`, `ulimit -v 3000000`, from the repository root unless said otherwise. Scripts and logs are
in `swarm/M74/prior/`. Pickles go to a scratch directory (`$M74_TMP`), outside git, and are regenerated by the scripts.

| step | command | time | result | log |
|---|---|---|---|---|
| shape | `odd10_shape.py 67108859 3` | 60 s | Model(p, 10) builds in 34 s; M40's `validate()` (now covering the stage-10 odd rows against M16's Jacobian) passes; stages <= 9 identical to Model(p, 9) row by row; odd rows per stage 1, 1, 4, 4, 9, 9, 16; columns o3..o9 = 4, 4, 5, 5, 6, 6, 7 + Pp, q11; 3 random points: rank C9 26, rank M9 28, **rank C10 33, rank M10 35, dim Pi10 0**; stage-10 rows on o9: rank 4 | `odd10_shape_p67108859.txt` |
| staircase, (h, g, s) symbolic | `odd10_staircase.py 67108859 sym --maxterms 3000000` | 300 s, < 3 GB | phase 1 = M70's 22 pivots (same columns, same monomials h^a s^b) and core rows 12, 16, 18, 21, 22, 27; phase 2: o7_4 (h^7 s^3), o8_5 (h^8 s^4), o8_0, o9_1, o9_4, o9_3, o9_2 (h^8 s^5); core rows 12, 16, 18, 21, 22, 27, 30, 33, 34, 35, 36, 39, 41, 42, 43; core columns o3_0, o3_2, o3_3, o4_2; zero columns o8_4, o9_0, o9_5, o9_6; **every row sees all six columns; rows on (Pp, q11) alone: none; constant combinations killing core C: dimension 0** (15 x 250637 coefficient matrix of rank 15); at random jet points rank core C 4, rank core 6 | `odd10_staircase_sym_p67108859.txt` |
| staircase at slices (every jet-free entry allowed as pivot: the permissive form) | `odd10_staircase.py p slice h g s` at (1234567, 7654321, 3141592) mod 67108859, (23, 26, 11) mod 43, (1, 3, 39) mod 53 | 23 s each | the same: 22 + 7 pivots, 15 x 6 core, the same zero columns, no isolating row, constant combinations of dimension 0 (these are combinations rational in (h, g, s)) | `odd10_staircase_slice_p67108859.txt`, `odd10_staircase_slice_23_26_11_p43.txt`, `odd10_staircase_slice_1_3_39_p53.txt` |
| no identity | `odd10_point.py 67108859 1234567 7654321 3141592 3` | 21 s | the slice core is jointly affine in the 17 level-6..8 coordinates that occur; one core row (row 18) has none of them and is solved for w; the other 14 are linear of rank 14 in 17 unknowns; at the three solutions, on the **original 44 x 39 matrix** of a fresh build: rank C10 33, rank M10 34, dim Pi10 1, **v(y*) in Pi10(y*)** with v1 + v2 = g s != 0, and (1, -1) not in Pi10 | `odd10_point_p67108859.txt` |
| (R_A^(10)) at E_T jets | `odd10_ET.py 43 23 26 11 23 7`, `odd10_ET.py 53 1 3 39 49 4` (from the root of a scratch copy of HEAD 2e02166, because `m63lib` writes into `swarm/M63/work`) | 31 s each | the E_T jet found (degree-1 orbit, nr2, ni2 as in M73); the core is affine in the 12 free directions (5 free even + 7 e9; random check), and only e7_4, e8_6 change it; the stage-8/9 core rows do not depend on them; rank C' 4, v in Pi9 (E_T confirmed), 6 x 6 rank 5; the nine stage-10 rows at (w, v): **rank 2, augmented rank 3: no value of the free coordinates puts v in Pi10**; at random free values Pi10 = 0 | `odd10_ET_23_26_11_p43.txt`, `odd10_ET_1_3_39_p53.txt` |

Controls and checks built in: M40's `validate()` at LTOP = 10; equality with LTOP = 9 for stages <= 9; the symbolic
phase 1 equals M70's published staircase (e5f61417); the slice core is a polynomial identity verified at each
constructed point (`core(y*) x = 0` asserted); the coordinate-space points are verified on the unreduced matrix, so a
staircase error cannot fake them; E_T membership (v in Pi9, rank C' = 4) is recomputed at both jets.

Not done: a second engine (JetSys) for the stage-10 odd rows. A kill needs none, but a graph fact would. Nor a
proof over Q: the pivots are integers times h^a s^b, so with the bad primes of M70 ({2, 3, 5, 7}) the mod-p shape is
expected to hold over Q; unchecked at stage 10.

## Reading for the structure (heuristic unless marked)

- Theorem 2 one stage up holds in substance. The re-centring identity is proved at every stage (c437be02), and v
  depends only on the 3-jet (M40 Lemma 1). So an invariant stage-10 jet y10 that extends to stage 11 has
  v(y10) in Pi10(y10). (This is M40's proof with c437be02 at stage 10. Not refereed in this form.)
- Because Pi10 ⊂ Pi9 (the stage <= 9 rows do not see o9; exact, by the shape), the stage-11 support of (i) lies over
  E_T. There it is cut by two systems that are affine in the coordinates the stage-9 jet leaves free: M63's even system
  (cokernel 5: F1..F5) and the odd system measured here (nine rows, rank 2 in (e7_4, e8_6): 7 conditions). That makes
  about 12 conditions on a curve. Stage 10 alone is 5 conditions (the container, dd5bb762). This is U2's pattern
  ("stage L+1 repairs stage L"), with the odd sector supplying most of the extra margin at stage 11.
- The stage-9 odd sector is square (U12) because its top blocks are constant (bcdabf6c). At stage 10 the top-level odd
  coordinates (o9; o7_4, o8_0, o8_5 among the free ones) absorb only 4 + 3 of the 16 new rows; the remaining nine
  reach the core columns only through jet polynomials. So nothing like rank C <= 26 can appear one stage up, and the
  odd sector's role at stage 10 is margin, not identities.

## Required reading (if any follow-up is briefed)

- Facts (`swarm/sw facts show <id>`): e5f61417, bcdabf6c, 176699ef, dd5bb762, d23b8cb5, c437be02, eed8cb38, 29d8475f,
  f306189d, 388e24d8.
- `swarm/M40/theorem.md` Sec. 0-3 and 5; `swarm/M70/result.md` Sec. 1-2; `swarm/M63/result.md` Sec. 3-4;
  `swarm/M66/result.md` Sec. 2.5, 5.1; `swarm/M73/PRIOR_ART.md`.
- Knowledge: K28, K63, K71; `knowledge/attempts.md`, (AX)(i), lines M40, M63, M70, M73.
- This directory: `prior/odd10_staircase.py`, `prior/odd10_ET.py` and their logs.

## Recommendation

**Do not launch M74.** The first test answers I42.
- Alternative (b), "a jet-independent row in (dP, du11) alone, giving (i) at stage 11 by an identity", is refuted.
  The kill criterion holds (every row of the 15 x 6 core sees all four core C columns). No jet-independent
  combination exists. Explicit coordinate-space points with v in Pi10 rule out every identity of this kind.
- Alternative (a), "square again", is also false. The block is overdetermined by nine rows (M66's nine odd
  functionals). So H and E_T have stage-10 analogues only in the weak sense of point 4: H10 has expected codimension
  10, and the analogue of E_T is 7 conditions on the curve E_T, empty at both of its known points.
- What the brief had to give up: everything. The identity is the lane's whole purpose, and a structural lane on "why
  overdetermined by nine" would only re-derive M66's count (eed8cb38).
- What to keep (for the orchestrator; no lane):
  1. I42's state → answered (this file).
  2. An add-on to I44. At each E_T point of a plane section, also solve the 9 x 2 odd system of `prior/odd10_ET.py`
     together with M63's even affine system. Cost: one small linear system per point. A common zero of F1..F5 on E_T
     would then still need these seven conditions before it could reach stage 11.
  3. A knowledge line for the referee or orchestrator: "the odd stage-10 block (M74 prior-art check) is
     overdetermined by 9 with jet-dependent entries in every core row; no identity gives (i) at stage 11; v in Pi10
     reduces over E_T to 7 affine-consistency conditions" (CLAIM, mod p, one engine; scope: M40's engine, h s != 0).
