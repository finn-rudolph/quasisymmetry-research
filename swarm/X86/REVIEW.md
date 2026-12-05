# Review of X86, session 2: K0 != 0 at the four finite-forcing rate points (5 Dec 13:20-13:40)

Referee (Opus), 5 Dec 13:45-. Read: `BRIEF.md` (Continuation), `result.md`, `kappa_proof.md`, `NOTES.md` (13:24-13:40),
the five scripts `kappa_chart.py`, `kappa_fibre.py`, `kappa_physical.py`, `kappa_compare.py`, `kappa_screen.py`
and their transcripts, the engine they rest on (`affine_graph.py`, `review/F/own_fin.py`), and `REVIEW_1.md` (the K0
question). Cores 0-7, at most 3 GB. My scripts and logs: `review/C/` (`log.md`). Nothing is committed by the
review; the graph is unchanged.

**Summary.**

- **The four rate points left open in `REVIEW_1.md` are excluded at K0 != 0: ACCEPTED** (local arguments).
  - (r, h) = (-1, 0) and (0, -1): the cubic combinations -44/c and 352/d of the projected angular rows.
  - The two points 2r^2 + 11r - 3 = 0 on the first factor: the cubic difference 192(r-1)^2/[d(3r-1)^2 q(r)],
    q = 7r^2 + 4r + 1.
  - Re-derived in my own engine: fork E's physical rows (X84 referee `eng.py`), my own Laurent and J conversion,
    the raw rows without the lane's covectors, the tangential rate r symbolic. It gives exactly the lane's
    coefficients, at all four points also with all 13 profiles symbolic.
- **The fibre points also fail one order earlier.** On the lane's own fibre graph, J has z^2 coefficient
  -32(29r^2 + 14r + 5)/((3r-1) q(r)), a unit at both roots (three engines agree). The lane did not use J there.
- **Second engine for the kappa column** (`REVIEW_1.md` open question 2): done. The screening of the open singular
  strata and the second-order exclusions of P1, P2, P5, P6, P7 are upgraded from CLAIM to **ACCEPTED**.
- **Consequence.** With `REVIEW_1.md`, the intermediate affine pair at p = 1, h_F != 0 (finite and zero forcing, every
  rate pair, every K0) is excluded.
  - Grades are those of `REVIEW_1.md` and this review: mostly ACCEPTED.
  - Accepted in outline: the equal rates at K0 = 0, m >= 1/2, and at K0 = 0 the open second factor and the
    exceptional fibre (`REVIEW_1.md` verdicts 4, 11, 12).
  - X84's last coarse node on the h_F != 0 generic-position threefold tree is therefore closed.
  - Under (T)'s threefold half at h_F != 0, what remains are inputs:
    - dim S <= 3 (X75, CLAIM);
    - X78's reduction to the generic position prime, X84 V6 and V7, and the ratios F/(VL) = 1, -1/3: all accepted
      in outline.
- No mathematical error. Three minor overstatements of scope (Errors).

## Verdicts

Setting (as in `REVIEW_1.md`): p = 1, the intermediate affine pair at the generic position prime with algebraically
independent position residues c, d. F_0 != 0 (so m = 1/2 and o = omega_F != 4). kappa = K0/(4 - o) != 0, every
complex profile, h_F free. r = 16U - 1, h = 16V - 1, F_b = (1 - rh)/16, g = 3hr - h - r - 1 (the first factor),
h_*(r) = (1+r)/(3r-1).

**1. The regular radial pivot** (`kappa_proof.md`, first section). **ACCEPTED.**
- Statement:
  - P_R = R - a_R W30 - b_R W31 with the tabulated covectors.
  - At every rate near the four points:
    - P_H30 has linear part exactly -(4/3) kappa F_b A;
    - P_H41 and P_H42 have zero linear part;
    - all constant terms vanish.
- Evidence:
  - `kappa_compare.py` reruns byte-identically. It asserts these identities with free rates, positions and
    profiles, and compares the two exporters (X84 lane rows, X84 referee `eng.py` rows) on 110 + 100
    coefficients.
  - Own check: at P3 and P4, I solved the raw rows and took the combinations that annihilate the order-2
    residual identically in r. Their multipliers are (3c+2d)/(128cd) and -(3c-2d)/(128cd) at P3, and
    -(2c+3d)/(128cd) and (2c-3d)/(128cd) at P4. These equal the lane's b_{H41}, b_{H42} at those points; the
    covectors are recovered without being guessed.
- The covector denominators are D_2 = 4hr + h + r, c and d. D_2 = -1 at P3 and P4, and q(r)/(3r-1) != 0 on the
  fibre.

**2. (r, h) = (-1, 0) and (0, -1).** **ACCEPTED** (local argument). Excluded at K0 != 0.
- Chart:
  - J solves n, with J_n = 1/(16c^2) resp. -1/(32cd);
  - P_H30 solves A, with pivot -kappa/12 (F_b = 1/16 at both points);
  - H30/z solves epsilon = h - h_*(r), since det(H30, J | n, z) = (r - h) g/(768 c^2 d).
- On this three-row graph P_H41 and P_H42 vanish through z^2 identically in r. Their z^3 coefficients at the
  point are 6(c - 2d)/(cd), -2(3c + 16d)/(cd) (sum -44/c) resp. 48(2c - d)/(cd), -16(16c + 3d)/(cd)
  (difference 352/d).
- Reruns: `kappa_chart.py lane|physical -1 0`, byte-identical (20 s, 5 s).
- Own re-derivation (`review/C/own_cubic.py rand1 P3|P4`, 326 s each; `rand2 P34`, 218 s; `sym P34`, 478 s):
  - all six raw rows W30, W31, H30, J, H41, H42 imposed; r symbolic; no lane covector;
  - order 1 is consistent for all r: n1 = 16c/(3r-1) - 8d, a1 = 0;
  - at order 2, a2 = -64/kappa and e1 = 12(16 d kappa - 1)/kappa at P3, as in the lane's table;
  - at order 2, a2 = -256/kappa and e1 = 96(16 c kappa - 1)/kappa at P4, as in the lane's table;
  - the combinations of the order-3 residuals that annihilate the order-2 residual identically in r are exactly
    the lane's four cubic coefficients: at two random profile points, and exactly with all 13 profiles symbolic
    (`sym P34`).
- **A point the proof states but the transcripts do not show.** With all rows imposed, the z^2 residual of the full
  system is not zero off the point. On the (W30, H30, J) graph it is
  r(r+1)(29r^2 + 14r + 5)/(...) times a fixed vector: it vanishes at r = -1, 0 only to first order in r - r0. So a
  tangential displacement r - r0 does enter the full system at z^2.
  - The lane's argument is right because it uses only the subsystem (J, P_H30, H30; P_H41, P_H42), whose z^1 and z^2
    coefficients vanish identically in r.
  - `kappa_chart.py` fixes r = r0 before computing. That is legitimate: all table coefficients are regular at the
    points as functions of both rates (denominators: powers of F_b, c, d, w and the covector denominator D_2). The
    identical vanishing comes from `kappa_compare.py` (linear parts) and `kappa_fibre.py` (static quadratics, r
    symbolic).
  - My symbolic-r run confirms all of it directly.

**3. The two points of the exceptional fibre 2r^2 + 11r - 3 = 0.** **ACCEPTED** (local argument). Excluded at
K0 != 0.
- Chart (r symbolic, no division by p):
  - W30 solves n: W30_n has c^2 coefficient -4r(r+1)(3r+1) up to a unit, nonzero at the roots;
  - P_H30 solves A: A = a_2 z^2, a_2 = -256/(kappa q(r));
  - W31/z solves epsilon: the epsilon-determinant is -r(r+1) q/(16384 c^3 d^2 (3r-1)), coprime to p.
- The H41 and H42 cubics are 48(r-1)^2(±2c + (3r-1)d)/(cd(3r-1)^2 q), with difference 192(r-1)^2/(d(3r-1)^2 q).
  That is a unit at both roots: p(1) = 10, p(1/3) = 8/9 and q = -23(3r-1)/2 mod p.
- Reruns: `kappa_fibre.py lane|physical`, byte-identical (14 s, 4 s).
- Own re-derivation (`own_cubic.py rand1|rand2|sym P89`, 62/62/182 s): identical output at two random profile
  points and with all 13 profiles symbolic.
  - The pivots (W30, W31, H30) are those of the lane.
  - a2 = -256/(kappa q).
  - The H41 and H42 order-2 residuals vanish identically in r.
  - The order-3 residuals are the lane's two cubics.
- **Second, earlier obstruction (referee).** On the same graph J has z^1 coefficient 0 and z^2 coefficient
  -32(29r^2 + 14r + 5)/((3r-1)(7r^2 + 4r + 1)). That is profile- and kappa-free, and a unit at both roots of p
  (mod p: 1552(3r-1)/[23(111r-29)/4]).
  - The same value comes out of my engine and of both lane engines (`review/C/lane_J_fibre.py lane|physical`).
  - So the fibre points already fail at order z^2 = O(A), with r free. J is a valid row at K0 != 0 (`REVIEW_1.md`,
    "Setting").
  - The cubic is not needed, but the two obstructions are independent.

**4. Second engine for the kappa column.** **ACCEPTED** (closes `REVIEW_1.md` open question 2).
- The lane's physical tables reproduce the stratum residuals of `REVIEW_1.md` (`kappa_screen.py`, rerun
  byte-identical, 8 s):
  - the ordinary chart: -(4/3) kappa F_b and -4 kappa F_b;
  - U = 0: -kappa F_b (3h+1)/(8d); V = 0: kappa F_b (3r+1)/(8c);
  - D_2 = 0: -2 kappa F_b.
  - These tables use fork F's `own_fin.py` on `eng.py` rows, with the lane's conversion.
- The lane's physical run also reproduces:
  - the P1 and P2 three-column minors, identical to `REVIEW_1.md`;
  - the P5 resultant gcd kappa (`REVIEW_1.md`: 4096 kappa);
  - the P6, P7 normal determinant, with c^2 coefficient 8 times the one in `REVIEW_1.md` (another normalization),
    and a kappa-proportional witness for the W31 quadratic.
- Own (`review/C/own_screen.py 5 ordinary|U0|V0|D2`, fork E rows, own conversion and solve):
  - the same residuals on all three open strata, and 0 at kappa = 0;
  - the physical J on the ordinary chart is 28 kappa F_b. The lane's frozen J, -4 kappa F_b, differs from it by
    -24(s/A) H30, as it must.
  - At a test rate point with fixed rational profiles, my frozen J equals the lane's J (both lane engines)
    coefficient for coefficient in its linear part, kappa included (`review/C/cmp_J.py`).
- **Grades now:**
  - the screening (K0 = 0 forced on U = 0, V = 0 and the open factor 4hr + h + r = 0): **ACCEPTED**;
  - P1, P2, P5, P6, P7 at K0 != 0: **ACCEPTED**. Two exporters and two solvers: in `REVIEW_1.md`, the referee's
    k0_* scripts on the frozen tables; here, the lane's `graph`/`jets` on the eng.py tables.

**5. "Why the third order decides"** (`result.md`). Correct as an explanation (verdicts 2 and 3). The remark that
the old (n, A) determinant contained 2r^2 + 11r - 3 is right (`REVIEW_1.md` verdict 12). Here the radial pivot comes
from the Laurent term instead.

## Errors and overstatements

1. **`result.md`:3, "This closes the K0 != 0 finite-forcing branch".**
   - It rests on the screening and on P1, P2, P5, P6, P7 from `REVIEW_1.md`, which were referee CLAIMs; the
     continuation only supplies their second engine.
   - True after this review (verdict 4), but the sentence should cite those inputs.
2. **`result.md`:3 and :13, "two independently constructed equation engines".**
   - The two exporters are independent (X84 lane rows; X84 referee `eng.py` rows via fork F's `own_fin.py`).
   - The chart code is shared (`kappa_chart.jets`, `leading`, `reduce_rows`), as `result.md`:13 says.
   - "Independent" applies to the rows only; the chart now has an own check (verdicts 2, 3).
3. **`kappa_proof.md`, P3/P4: "The remaining coordinate r is free, including when r - r0 has lower valuation than
   z".**
   - True for the subsystem (J, P_H30, H30; P_H41, P_H42), and that is all the proof uses.
   - For the full set of rows it is false at z^2: W31 and the unprojected H41, H42 carry an (r - r0) z^2 term
     (verdict 2).
   - One sentence saying the subsystem choice is essential would prevent a misreading.
4. **Missed simplification, not an error.** J closes the fibre points at order z^2 (verdict 3).
5. No mathematical error was found in `kappa_proof.md` or in the five scripts.

## Relation to the graph

The proposals of X83 REVIEW, X84 REVIEW..REVIEW_3 and `REVIEW_1.md` are not merged yet. The texts below amend
`REVIEW_1.md` "Relation to the graph", which itself amends X84 REVIEW_3.

1. **`REVIEW_1.md` Relation 1, the sub-item "F_0 != 0 (then m = 1/2, omega_F != 4)": replace its two K_0 != 0
   bullets ("with K_0 != 0: ... CLAIM" and "Open: K_0 != 0 at ...") by:**
   - with K_0 != 0, at every rate pair: excluded. ACCEPTED (local arguments).
     - K_0 = 0 is forced on the ordinary chart (X84) and on the open singular strata U = 0, V = 0,
       4hr + h + r = 0 (first-order residuals kappa F_b times a rate function; X86 REVIEW_1, "The K0 question";
       second engine X86 REVIEW verdict 4).
     - The open first factor 3hr - h - r - 1 = 0 is excluded at every K_0 (X86 REVIEW_1 verdict 6).
     - The nine remaining rate points:
       - (r, h) = (-1, -1/3), (-1/3, -1), (0, 0) and the two points 7r^2 + 4r + 1 = 0 of the first factor:
         excluded at second order (X86 REVIEW_1; X86 REVIEW verdict 4);
       - (-1, 0) and (0, -1): excluded at third order, by the cubic units -44/c and 352/d of the projected angular
         rows (X86 continuation, `kappa_proof.md`; X86 REVIEW verdict 2);
       - the two points 2r^2 + 11r - 3 = 0 of the first factor: excluded at third order, by the unit
         192(r-1)^2/[d(3r-1)^2(7r^2+4r+1)]; also at second order by J (X86 REVIEW verdict 3).
     - Evidence: two exporters of the rows (X84 lane, X84 referee `eng.py`), and the referee's own conversion and
       solve with the tangential rate symbolic.
   - The rest of `REVIEW_1.md` Relation 1 stands, including its inputs: X78's reduction, X84 V6, and X84 V7 for
     K_0 = 0, m >= 1/2, all accepted in outline.
2. **[a6f912ca] Missing (1).**
   - `REVIEW_1.md` Relation 2 proposed "the intermediate affine pair at p = 1, F_0 != 0, K_0 != 0, at four rate points
     (X86 REVIEW, open question 1)". Delete that item: the intermediate affine pair at p = 1 is no longer missing at
     h_F != 0.
   - What stays under (T)'s threefold half at h_F != 0:
     - dim S <= 3 (X75, CLAIM);
     - the inputs accepted in outline: X78's reduction, X84 V6 and V7, the ratios F/(VL) = 1, -1/3 (X84 REVIEW_3,
       addendum 5 Dec).
   - The other items of Missing (1) (h_F = 0, irregular polar primes, surfaces, ...) are untouched by X86.
3. **[29f45d4d] (b)**, `REVIEW_1.md` Relation 3: replace "and the intermediate affine pair at p = 1 except K_0 != 0 at
   four rate points (X84, X86)" by "and the intermediate affine pair at p = 1 (X84, X86)".
4. No fact is contradicted.

## Open questions

1. **X84 V6** (`REVIEW_1.md` open question 3): does the rational profile map (o, chi, eta)(r, h) contract no curve
   off Phi? That would make the ordinary chart unconditional on V6.
2. **X84 V7** (`REVIEW_1.md` open question 4): the bounded chart constants 3585 and 3525 need a second engine. That
   would make the equal-rate case at K0 = 0, m >= 1/2 ACCEPTED as a whole.
3. **Why does the K0 analysis always close at low order?**
   - At (-1, 0) and (0, -1), K0 != 0 moved the closure from z^2 (K0 = 0) to z^3. P1, P2, P5, P6, P7 close at second
     order, the fibre at z^2 by J.
   - In every case the Laurent term -(4/3) kappa A F is the only A-linear term no covector removes. It either forces
     K0 = 0 (open strata) or becomes the A-pivot (the four points).
   - Is there a one-paragraph lemma: on any chart where the W-covectors exist, K0 != 0 costs at most one order?
     It would replace the case analysis of the K0 question by one statement. (`REVIEW_1.md` open question 5 asks the
     related structural question about the residuals kappa F_b times a rate function.)
4. **The J obstruction on the whole first factor.** At K0 != 0, J's z^2 coefficient on the (W30, W31, P_H30) graph
   is -32(29r^2 + 14r + 5)/((3r-1) q(r)).
   - So the first factor at K0 != 0 closes at order z^2 except at r in {0, -1, 1, 1/3}, the roots of q and the roots
     of 29r^2 + 14r + 5. Only of interest if a second argument for the open first factor is wanted; it already
     closes at every K0 by the cubic.
   - Does the factor 29r^2 + 14r + 5 have a meaning?

## What it answers

**The brief** (Continuation): K0 != 0 at the four points, by a third-order test at (-1, 0), (0, -1) and a weighted
chart on the fibre, plus a second engine for the kappa terms. All done.
- The weighted chart on the fibre needed no rate transport and no scale for r - x. Once K0 != 0, the radial Laurent
  term gives A a unit pivot, and z, g ~ sqrt(A) follow from implicit solves.
- The predicted regime z^2 ~ A (`REVIEW_1.md`) is confirmed: A/z^2 = -256/(kappa q).

**The open question of `REVIEW_1.md`.** Open questions 1 and 2 there are answered. The intermediate affine pair at
p = 1 is closed at h_F != 0. That was the last coarse node of the h_F != 0 generic-position threefold tree (X84
REVIEW_3), so that tree is closed at the grades of X84 REVIEW_3, `REVIEW_1.md` and this review.

**Premise.** Right: these four points were the only K0 != 0 loci left, and K0 = 0 had been stipulated, not derived.

**What follows for (T) at h_F != 0.** The threefold half now rests only on its inputs:
- dim S <= 3, X75 verdict 9 (CLAIM). It is the input under the whole tree, and the only one at CLAIM level.
- X78's reduction to the generic position prime (accepted in outline);
- X84 V6 and V7 (accepted in outline);
- the two ratios at 1 < p < 2 (accepted in outline, X84 REVIEW_3 addendum).

Surfaces (dim S = 2) and h_F = 0 are outside this tree and unchanged.

**Hand or computer** (continuing `REVIEW_1.md`'s table):

| Locus | Closing step | Hand / computer | What the reader takes from the machine |
|---|---|---|---|
| (-1, 0), (0, -1) at K0 != 0 | three implicit solves with unit pivots, then one cubic combination (-44/c, 352/d) | hand (small) | the pivots (four numbers) and four cubic coefficients |
| fibre points at K0 != 0 | J's z^2 coefficient on the fibre graph, or the cubic difference | hand (small) | one rational function of r and its reduction mod p |
| K0 screening, second engine | one residual per stratum | hand | three residuals |

## Tools and techniques

- **The forcing term as a pivot.**
  - At K0 != 0 the Laurent term -(4/3) kappa A F is the one linear term the static covectors cannot remove.
  - Where it does not force K0 = 0, it is a unit A-pivot of the projected radial row. That turns a rank-deficient
    point into a regular weighted graph (A ~ z^2), with no blow-up.
  - Reusable wherever a single extra row has an isolated linear term. The same mechanism may appear in the pressure
    case, where p0 plays a similar role.
- **Left kernels over the field of the tangential rate** (referee).
  - Solve all raw rows with the tangential parameter r kept symbolic. Then take the combinations of the
    next-order residuals that annihilate the lower residual vector identically in r.
  - This reconstructs the right covectors without guessing them and decides "is the tangential displacement
    harmless?" mechanically.
  - It found that the full system does carry an (r - r0) z^2 term at P3 and P4, which the lane's subsystem
    correctly avoids.
- **Pitfall (referee, `review/C/log.md`).** With fork E's `own_phys.py` (all small variables of weight 1), a divided
  derivative row of the Laurent part needs truncation order >= 4. E(A^3) has degree 4. At order 3 the term
  28 kappa F_b A of J vanishes silently. Any engine that differentiates a truncated Laurent numerator has the same
  trap.

## Important

1. **K0 != 0 is excluded at all four remaining rate points (ACCEPTED). The intermediate affine pair at p = 1 is closed
   at h_F != 0 for every K0.** The graph merge should use "Relation to the graph" above in place of `REVIEW_1.md`'s
   two K_0 != 0 bullets and its proposed Missing (1) item.
2. **The kappa screening and P1, P2, P5, P6, P7 are now ACCEPTED** (`REVIEW_1.md` had them as CLAIM).
3. **Under (T)'s threefold half at h_F != 0, the weakest input is now dim S <= 3 (X75, CLAIM).** It is the natural
   next target.
4. No accepted fact is shown wrong.

## Next steps

1. **Graph merge** of X83 REVIEW, X84 REVIEW..REVIEW_3, `REVIEW_1.md` and this review. The h_F != 0 generic-position
   tree is now complete enough to merge as one unit.
2. **dim S <= 3** (X75 verdict 9): a lane that re-derives or certifies the orbit-closure dimension bound, the last
   CLAIM-level input under (T)'s threefold half at h_F != 0.
3. **Two referee-sized checks** (1-2 h each, workstation):
   - X84 V6, the profile map (o, chi, eta)(r, h) off Phi: does it contract a curve?
   - X84 V7, a second engine for the bounded-chart constants 3585, 3525.
   - With both, the h_F != 0 tree would rest on X78's reduction and dim S <= 3 only.
4. **Exploratory** (`REVIEW_1.md` Next steps 3, still open): the top-position-degree limit model, as a route to a
   proof a reader can follow for the computer-certified strata.

## Reproduction (this review)

All from the repository root, `SW_CORES=<c> SW_MEM_GB=1 swarm/sw run X86 <script> <args>`; details and times in
`review/C/log.md`.
- Lane reruns: `review/C/rerun.sh` (six transcripts, all byte-identical, 4-29 s each; `rerun_times.txt`).
- Own engine: `review/C/own_cubic.py rand1 P3|P4` (326 s), `rand1|rand2 P89` (62 s), `sym P89` (182 s),
  `rand2 P34` (218 s), `sym P34` (478 s, all profiles symbolic, peak about 110 MB);
  `review/C/lane_J_fibre.py lane|physical`; `review/C/own_screen.py 5 ordinary|U0|V0|D2`; `review/C/cmp_J.py`.
  Transcripts: `review/C/own_cubic_<profiles>_<target>.txt`, `lane_J_fibre_*.txt`, `own_screen_*.txt`,
  `cmp_J.txt`.
