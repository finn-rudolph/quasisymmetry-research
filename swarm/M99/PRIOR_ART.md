Last updated 2026-11-26 10:25 by the prior-art check of M99 (Claude Opus 5.5)

# M99 prior-art check: U36, the residue of F5 at the wall g = 0

Question (the user, 26 Nov; ledger `rounds/R11/IDEAS.md` U36). Along E_T(R) into the wall g = 0, M63's fifth
stage-10 functional F5 has a simple pole on the class-2 ends and on the class-3 arc, and a finite limit on class 1
(b5b9aa4b). M94's hypothesis: the residue is a non-zero multiple of the 15th (AX0) condition delta. Is it true, and
why? Is there a formula? What does it say about the dichotomy, and how does it relate to F5's other special roles?

Evidence words as in `rules/COMMON.md`. Everything measured here is **numerical** (arb midpoints at 300 bits, not
intervals) on half-arcs of M81/ARCS, which are not E_T(R) as a whole.

## 1. Closest earlier attempts

- **M94** (round 11, Fable; refereed). It observed the pole and stated the hypothesis without testing it:
  `swarm/M94/result.md` Sec. 3.1 (log10 |F5| along five arcs; g F5 -> 290 on 75293-), Sec. 3.3 ("Reading
  (heuristic): F5 is the one stage-10 functional that sees the chain vector k(g) at first order, so its residue is a
  non-zero multiple of delta"), Sec. 4 (class 1: F5 -> a value that depends on c' = lim g e7_1; at 52560- 505.5 on the
  arc against -164.1 at the (AX0) jet), Sec. 10 U-b.
  - Its referee (`swarm/M94/REVIEW.md` verdicts 10, 11; Open ends 5) graded the pole as numerical and left core[17]
    unexamined. It accepted the reduction to Z_0 only as heuristic, because the reduction "uses the observed
    dichotomy and the observed pole of F5 as if they held for every sequence".
  - M94's prior-art check measured core[17]'s slope against g as a class observable (about 0 on class 2, about 1 on
    class 1: `swarm/M94/prior/gedge_classify_cl.txt`). It did not analyse the slope.
  - Nobody computed F5's derivative along the chain, the residue, or its relation to delta.
- **M63** (`swarm/M63/result.md` Sec. 4-5; f306189d). It gives:
  - F5 = 2240 h s l5o - Omega [x^3 z^3], with l5o = [x^3y^2z] + 2[xy^4z] - 2(h+2s)([x^3yz^2] - [xy^3z^2]);
  - l5 is the only functional on the z^1 rows (c = 1). By Sec. 3 these rows are the axis derivative d_l C_5 of the
    z-free stage-9 conditions;
  - the column of SB = s(x^8) is -336 g x^5 z: the chain's next link, one stage up (68342c39, Notes).
- **M96** (running, `swarm/M96/result.md` Sec. 0, 4, 6; PRIOR_ART). By its Lemma 1 (T1), the level-8 odd coordinates
  live only on the three z-free rows of stage 9, and "F5 is the only function that lives there". This is why F5 never
  enters the Cramer identities g s = sum nu_i F_i, and why F5 is "the level-8 component of xi with a constant pivot
  2240 h s". This is the odd-side face of the same block that carries the pole here (Sec. 3, item 4).
- **X40, X39, M65.**
  - X40's "F5 is no single residue" (`swarm/X40/result.md` Sec. 4) is about Smith orders at smooth crossing fibres:
    another sense of "residue", not this one.
  - X39 (7ba570a5 (c)): l5 is a d_x-lift iff (5h+4s)(g-4h+4s) = 0. That does not bear on g -> 0.
  - M65 Sec. 4.4 (a vanishing combination of F1..F5 on H) was already set aside by M94 Sec. 3.3, provisionally
    (REVIEW Errors 6).

Judged by substance: the regularity was seen twice (M94, its prior check) and explained by neither. Nothing earlier
measured the mechanism.

## 2. Cheapest decisive first test (run; 10:12-10:22, about 8 min of one core)

**Script.** `swarm/M99/prior/res5.py`, which uses M94's `jetF.py` (QModel, Jet9). Outputs:
`swarm/M99/prior/res5_<arc>.txt` for 75293-, 63876-, 24712+, 38791+ (class 2), 52560-, 50437+, 29225+ (class 1)
and 36387- (class 3). Run as `AX0=1 swarm/sw run M99 swarm/M99/prior/res5.py <idx>:<dir>:650 300`.

**Idea.** Phi_6 is affine in the levels >= 6 (a degree count as in M94's Fact 1: two factors of level >= 6 leave
level 0 for the third). So F5 = F5_0(y_lo; g) + L5(y_lo; g) . y_hi, with level 9 solved by the same least squares
as in `jetF.py`; the "affine check" column of the outputs confirms this below 1e-71. Along an end
y_hi = a(g) k(g) + O(1), with k(g) = k0 - (30 g/kappa_6) k1 + O(g) and A(g) k(g) = O(g^2) (0d44ccda). At each arc
point the script computes:
- v = argmin |A v| with v[e7_1] = 1 (this is k(g) + O(g^2));
- m_i(g) = (1/g) L_i . v for i = 1..5, and the first-order change (1/g) d_v of each of the nine z-type rows of Phi_6;
- L5(y_lo; 0) . k0 at the arc's low jet and at a random low jet;
- the 15th (AX0) condition in a canonical normalisation. w2 := lim A k(g)/g^2; lambda15 is the left kernel vector of
  A(y_lo; 0) orthogonal to the other fourteen with lambda15 . w2 = 1; delta := lambda15 . F_0(y_lo; h, 0, s). (The
  first-order vector A_1 k0 lies in the column space of A_0, since A_0 k1 = kappa_6 e_(x^4 z), so the 15th direction
  is fixed only at second order.) With this normalisation Proposition P reads C := lim g^2 e7_1 = -delta.

**What it measured** (numerical, 300-bit midpoints; values at the smallest |g| reached):

| end (class) | |g| | C = g^2 e7_1 | -delta | g F5 | -m5 delta | m5 | 2240 h s R_321 |
|---|---|---|---|---|---|---|---|
| 75293- (2) | 9.2e-6 | +0.021032 | +0.021031 | -291.876 | -291.890 | -13879 | -13879 |
| 63876- (2) | 4.9e-5 | +0.028991 | +0.029002 | +9.700 | +9.39 (m5(0) ~ 334: +9.70) | +324 -> ~334 | |
| 24712+ (2) | 2.5e-5 | -322.135 | -322.156 | -4.2820e7 | -4.2810e7 | +132885 | +132912 |
| 38791+ (2) | 1.6e-4 | -129.345 | -129.321 | +8.450e5 | +8.473e5 | -6552 | |
| 52560- (1) | 1.7e-5 | (delta ~ g) | | | | -2040 -> -2001 | -2003 |
| 50437+ (1) | 9.9e-6 | (delta ~ g) | | | | +29625 -> ~28500 | |
| 29225+ (1) | 9.6e-6 | (delta ~ g) | | | | +6920 | |

1. **The leading chain vector k0 is invisible to F5 at g = 0, identically.** |L5(y_lo; 0) . k0| / |d F5 / d e7_1|
   is at most 1.4e-71 at every point of every arc, at the arc's low jet and at a random low jet. Row by row
   (inferred from item 2: d_v [row] = O(g^2) on the other eight rows), at g = 0 k0 moves only the row x^5 z of Phi_6
   among the nine z-type rows. That is SB's row, which every l_i annihilates.
2. **At first order the chain moves exactly one row that a functional reads.** (1/g) d_v [row] tends to a non-zero
   constant on x^3 y^2 z only, and to 0 like g on xy^4z, x^3yz^2, xy^3z^2, x^3z^3, xy^2z^3, xyz^4, xz^5 (three arcs
   printed at every g). On x^5 z it grows like 1/g, but no functional reads that row. So m5 = 2240 h s R_321 + O(g)
   (agreement to 1e-5 at 75293-, 2e-4 at 24712+), and m1..m4 = O(g) on all seven ends. The last point is U35's
   regularity, seen here as a by-product.
3. **Residue formula (class 2).** g F5 -> C m5 = -m5 delta, with m5 = 2240 h s rho and
   rho := lim (1/g) d_(k(g)) [x^3 y^2 z] Phi_6. It holds on all four class-2 ends: to 5e-5 at 75293-, 2e-4 at
   24712+, 3e-3 at 38791+ (|g| = 1.6e-4), and at 63876- once m5(g) is extrapolated to g = 0. C = -delta holds to
   6e-5..4e-4 (Proposition P with the canonical normalisation).
4. **The same constant on class 1.** F5 -> F5(y0) + m5 c' with c' = lim g e7_1 (y0 the (AX0) jet at the end):
   (F5_arc - F5(y0)) / (c' m5(g)) = 0.967, 0.982 at |g| = 3.0e-5, 1.7e-5 on 52560- (1 - ratio about 1.1e3 |g|), and
   0.906, 0.961 at 3.2e-5, 9.9e-6 on 50437+ (slower, as F4 there, REVIEW Errors 5). At 29225+ the (AX0) Newton from
   the last point did not converge, so there is no comparison.
5. **The pole is in l5o, not in Omega.** g 2240 h s l5o carries the whole residue. g Omega [x^3 z^3] -> 0 like g
   (Omega and [x^3 z^3] stay bounded). F5's jet-dependent coefficient Omega/(2240 h s) plays no role at the wall.
6. **Class 3 is not covered.** On 36387- (three good points, |g| >= 1e-3) the low jet itself diverges (e5_1 ~ 1/g).
   F5 is quadratic in the level-5 coordinates, so the affine reading fails (g F5 = -2e4 against C m5 = 1.6e8).
   Simple pole with a three-link chain means two orders cancel: unexplained.

## 3. What it means

1. **M94's hypothesis is true at the four class-2 ends measured, with an explicit multiple.** Normalise k by
   e7_1 = 1 and delta by lambda15 . w2 = 1. Then

       Res_{g=0} F5 = -2240 h s rho delta,        rho = lim_{g->0} (1/g) d_(k(g)) [x^3 y^2 z] Phi_6,

   and "a multiple of delta" is Proposition P (C = -delta). The content is the factor rho:
   - **why** the pole is simple (k0 is invisible to all five l_i at g = 0; it moves only SB's row x^5 z);
   - **why only F5 sees it**: the first-order footprint of the chain on the read rows is the single row x^3 y^2 z, and
     only l5 reads z^1 rows;
   - **non-zero** at all seven ends (no reason known; rho is a function on the boundary of the cover, presumably
     rational with denominator kappa_6, from k1's coefficient 30 g/kappa_6).
   So the observation "F5 has a pole exactly at the non-(AX0) ends" holds off {rho = 0}, not exactly. A class-2 end
   with rho = 0 would have F5 finite.
2. **The dichotomy, restated through F5 (numerical).** Near the wall,
   F5 = 2240 h s rho (g e7_1) + (bounded, continuous), and F1..F4 are continuous. F5 is the only stage-10
   function that measures the escape speed g e7_1: it is infinite on class 2 (delta != 0) and affine in c' on class 1.
   Two readings:
   - Bounded-low-jet stage-10 jets cannot approach a class-2 end with rho != 0.
   - At a class-1 end, F5 = 0 is solved by c' = -F5(y0)/(2240 h s rho), so stage 10 at the wall is F1 = .. = F4 = 0 on
     (AX0)'s stage-9 jets. That is Z_0 (I82).
   This makes M94's reduction (REVIEW verdict 11: "uses the observed pole of F5 as if ...") explicit: the reduction
   holds where rho != 0, and {rho = 0} is the exceptional set to check. "Stage 10 sees the wall at leading order only
   through F5" is right, and more sharply only through the row x^3 y^2 z (x^5 z also sees it, but no functional
   reads x^5 z: SB absorbs it at g != 0, with pivot -336 g).
3. **F5's special role elsewhere.**
   - Omega/(2240 h s) is irrelevant here: the pole sits in l5o.
   - F5 is the only functional on the z^1 rows. In M63's reading these are the axis derivative of the z-free stage-9
     rows; in M96's (T1), the block of the level-8 odd coordinates, which is why F5 never enters the Cramer
     identities.
   - The chain's first-order footprint lands in that same z^1 layer (x^5 z, x^3 y^2 z). So one block structure
     explains both observations: F5's absence off the wall (M96) and F5's pole at the wall (here). This is a reading
     to be proved, not a proof.
4. **What is not explained.** Why the first-order footprint of k(g) vanishes on the z^2..z^5 rows and on xy^4z.
   - A hand count makes most of it plausible (heuristic). A shear x^n e_y changes u.grad F by x^n d_y F (M94 Fact 2),
     and Delta lowers the x-degree by at most 2. So k0 (n = 6) reaches only x-degree >= 4, i.e. among invariant
     z-type rows only x^5 z: this would be item 1 above. k1 (n = 5) reaches x-degree >= 3: x^5 z, x^3y^2z, x^3yz^2,
     x^3z^3. l1, l2 (x-degree 1) are blind by the count.
   - What the count does not give: the vanishing on x^3yz^2 and x^3z^3, which are read by l3, l4 and l5o's z^2 part.
     That is U35's open part, and it is the same computation as the "why" of U36.

## 4. Expected failure mode (for any follow-up)

- The confinement to x^3 y^2 z may be a cancellation among the k0', k1 and e8_3 terms with no short reason. Then
  the lane ends with an exact identity (a symbolic column computation) but no hand proof.
- Exactness: the k0-identity and the row confinement are numerical identities at about 50 points. They are
  polynomial statements over Q(y_lo, h, s) (rational in kappa_6) and can be made exact by a symbolic column
  computation (M63's `e7_indep.py` one generation further, the step U35 names). That costs hours, not days.
- Class 3 needs a three-link chain with a quadratic term in level 5. It may need the chain chart of I83.
- rho has no closed form yet. If it is an unstructured rational function, "rho != 0" is a hypersurface condition
  that needs a census, like everything else on this cover.

## 5. Required reading (for a follow-up lane)

- `swarm/sw facts show` 68342c39, 0d44ccda, b5b9aa4b, 9c93afb9, f306189d, c6e4bc52, 584ee5f0; K91.
- `swarm/M94/theorem.md` (all), `swarm/M94/result.md` Sec. 1-4, `swarm/M94/REVIEW.md` verdicts 4-7, 10-11.
- `swarm/M63/result.md` Sec. 2-5 (triangularity, the free-block table, l5, Omega).
- `swarm/M96/result.md` Sec. 0, 4, 6 and Lemma 1 (T1) in `swarm/M96/theorem.md` (when M96 has handed back).
- This file and `swarm/M99/prior/res5_*.txt`.

## 6. Recommendation

- **U36 is answered at the numerical level, with a formula and a mechanism (Sec. 3). No lane for U36 alone.** Its
  findings should go to a short referee. Two cheap reruns are the referee's natural check: `res5.py` on one class-2
  and one class-1 arc, and an independent evaluation of rho at one end, e.g. F5 along a re-solved stage-9 family.
- **What remains is one question, shared with U35:** why the first-order footprint of the shear chain at stage 10 is
  confined to the z^1 rows x^5 z and x^3 y^2 z (and why class 3 still gives a simple pole). An explanation would
  settle U35 (l1..l4 blind) and the "why" of U36 together, and would make the wall reduction to Z_0 exact off
  {rho = 0}.
- **If the user wants that explained,** a small exploration lane is the right kind. I agree with the orchestrator on
  "exploration", but for the merged question, not for U36 alone. Model Fable (explanatory). Launch it after M97
  reports, because M97 examines U35's footing; the brief in `MISSION.md` is written for that merged lane.
- **What the brief changed against the question:**
  - "Is the residue a multiple of delta?" is answered: yes, -2240 h s rho delta.
  - The brief asks instead why the chain's first-order footprint sits in one row (with U35), for an exact version of
    items 1-2 of Sec. 2, a closed form for rho, and class 3.
  - The relation to M96 is kept as a reading to test, not a task: M96's block is its own lane's.
- **Worth explaining?** Yes, modestly. The formula already shows how stage 10 sees the wall (through one row and one
  function, which fixes the escape speed). That is the conceptual content the user asked for. The remaining "why"
  matters mainly as the footing of I82 (M97) and the I83 chart. If M97 makes U35 moot (for instance by showing Z_0
  needs no regularity statement), the merged lane drops to a cheap symbolic check inside whichever lane takes I83.
