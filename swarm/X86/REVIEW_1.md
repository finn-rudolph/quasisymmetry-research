# Review of X86: the intermediate affine pair at p = 1, h_F != 0 (5 Dec 08:27-10:20)

Referee (Opus), 5 Dec. Read: `BRIEF.md`, `result.md`, `NOTES.md`, `lower.md`, `equal.md`, `finite.md`, `ordinary.md`
line by line; the scripts they cite and their transcripts; X84 `intermediate.md` and `REVIEW_3.md` (open questions,
next steps, verdict 6). Cores 0-7, at most 3 GB. Three parts were checked by forks of this referee (same rules,
separate cores, 1 GB each): E the equal rates (`lower.md`, `equal.md`), F the singular finite-forcing charts
(`finite.md`), O the ordinary finite-forcing chart (`ordinary.md`). Their scripts and logs are in `review/E/`,
`review/F/`, `review/O/` (each has a `log.md`); the referee read their reports and spot-checked their files. The K0
question asked by the coordinator is the referee's own work, in `review/K/`. Nothing is committed by the review; the
graph is unchanged.

**Summary.**

- **Every locus of X84 REVIEW_3 open questions 1 and 2 is excluded, under the hypotheses written there.**
  - All 17 cited transcript pairs and every other decisive script rerun byte-identically.
  - Each decisive coefficient or certificate now also comes out of a second engine: X84's referee rows
    `review/eng.py`, with own charts using the physical derivative E = tD and importing no lane chart code. The
    exceptions are the open second factor and the exceptional fibre, which were checked only at sample rates and
    on the lane's candidate list (verdicts 11, 12).
  - Equal rates (question 1, F_0 = 0):
    - the lower interval and its m = 1/3 tie: **ACCEPTED**;
    - K0 != 0 at 1/2 <= m < 2/3: **ACCEPTED**;
    - K0 = 0, m >= 1/2: the double-direction step is ACCEPTED; the whole case is **accepted in outline**, because it
      still uses X84's bounded and simple-root exclusions (accepted in outline).
  - Ordinary finite forcing (2(a), K0 = 0): **ACCEPTED** (local argument; inputs X84 V6 and X78 accepted in outline).
  - Singular finite forcing (2(b), 2(c), K0 = 0): **ACCEPTED**, except the open second factor and the exceptional
    fibre of the first factor, which are **accepted in outline**.
- **The K0 gap the lane flags is real, but narrow.**
  - At F_0 != 0, K0 = 0 is derived only on the ordinary W chart (X84 `intermediate.md`:62). REVIEW_3 stipulated it
    for all of question 2, and `finite.md` sets kappa = K0/(4 - o) to 0 in every singular chart except the open
    first factor.
  - A first-order screening with kappa free (this review) forces K0 = 0 on every open singular stratum: U = 0,
    V = 0 and the open second factor. The open first factor never depended on K0.
  - K0 != 0 survives the first order only at nine rate points. Second-order tests here exclude five of them
    (P1, P2, P5, P6, P7).
  - **Open: K0 != 0 at (r, h) = (-1, 0), (0, -1) and on the exceptional fibre 2r^2 + 11r - 3 = 0 of the first
    factor.** On the fibre, K0 != 0 opens a regime z ~ sqrt(A) that the K0 = 0 argument never had to consider.
- **Frontier on the h_F != 0 tree.** The intermediate pair, the last coarse node, is closed at K0 = 0 at every rate,
  and at K0 != 0 at every rate except four fixed points. Also still standing under (T)'s threefold half: the two
  ratios of REVIEW_3 open question 3 (checked separately) and dim S <= 3.
- **Hand or computer** (the user's question): see the table in "What it answers".
  - Half of the loci close on one coefficient or a few scalar equations a reader can check once the coefficient is
    granted.
  - The generic strata close only through eliminations over number fields of degree 8 to 30: the ordinary chart, the
    zero velocities, the open second factor and the exceptional fibre.
  - The common reason is overdetermination at the top position degree.

## Verdicts

Setting throughout: p = 1, the intermediate affine pair at a prime over the generic point of t = 0 with independent
position residues c, d (X78's reduction, accepted in outline), U = res(tDc), V = res(tDd), r = 16U - 1, h = 16V - 1,
F_b = (1 - rh)/16, every complex profile, h_F free (h_F = 0 included).

### Equal rates, F_0 = 0, U = V = 1/8 (fork E)

**1. The lower interval** (`lower.md`, first part). **ACCEPTED** (local argument).
- Scope: 0 < m < 1/2, every omega_F (4 included), every K0.
- Conclusion: only m = 1/3 survives, with K0 != 0 and tx^3 -> -1/(8 K0).
- Own engine (`review/E/own_coeffs.py`, 7 s) re-derived every coefficient used:
  - the covector denominators;
  - the zero A coefficients of the corrected rows for every pair of rates;
  - no pure (n, z) term in J;
  - on the W30 graph at the equal rate: corrected H has z^2 coefficient 0 and T coefficient -1/6; corrected J/A has
    z^2 coefficient -64; J_T vanishes; the vz coefficient is 0;
  - the moment identities (`own_moments.py`).
- The estimates, including the split on whether |k| dominates and the step to |z|^2 <= O(max(|T|, |S|)), were
  checked line by line.

**2. The m = 1/3 tie** (`lower.md`, second part). **ACCEPTED** (local argument).
- The following check: z^2/T = -5/64, v = O(sqrt B), and the three leading relations y = -64 Z^2/5,
  K0 = 5/(512 Z^2), omega_F = 4 - 5q(q - 8)/2048.
- Own engine (`own_tie.py`, positions (2, 3) and (3, 5), all profiles symbolic):
  - W31 at u^5 equals G;
  - the H41 combination vanishes through u^8;
  - at u^9 it gives exactly 8Z^3(c + d)/(5cd) at those points.
- A nonzero value at a rational position point excludes vanishing at the independent positions.

**3. K0 != 0 at 1/2 <= m < 2/3** (`equal.md`, first part; omega_F = 4). **ACCEPTED.**
- Own engine (`own_static.py`): the W30 pivot, and W31 and H30 vanish through degree 2 on the graph.
- Their cubics are -96c^2 b0^2(8b0 + k)/((c - d)(c + d)) and -128c^2 b0^2(8b0 + k)/(3(c - d)).
- The divisibility by z b0^2 is structural: two exact static families, z = 0 and b0 = 0.
- The valuation step covers m = 1/2 and unbounded (r - 1)/A, z/A.
- Fork E's physical chart also confirms the input that matters for the K0 question: the T^-1 part of H30 is exactly
  -(4/3) K0 A^3/T, with K0 = 2 l_FG + omega_F omega_G, and W30, W31, W11, H41, H42 have none.

**4. The double direction, K0 = 0, m >= 1/2** (`equal.md`, second part). **The step is ACCEPTED; the whole equal-rate
case at K0 = 0, m >= 1/2 is accepted in outline.**
- The moment identity 3H30' + W31 + C3''' = 0 is confirmed independently.
- Own engine (`own_double.py`, flint, positions (2, 3) and (3, 7)): the physical J = 3E H30 + W31 has nothing below
  weight 4, and its weight-4 part is exactly -64 A z^2, which is X84's -64Az^2/3 times 3. X84's Gamma also comes out
  exactly, so Gamma now has a second engine.
- Still resting on X84 REVIEW_3 V7 (accepted in outline): the bounded chart, whose constants 3585/3525 have no second
  engine, and the simple-root exclusion.

### Ordinary finite forcing (fork O)

**5. The ordinary chart at F_0 != 0, K0 = 0** (`ordinary.md`). **ACCEPTED** (local argument).
- Scope: m = 1/2, o != 4, off (r+1)(h+1)(rh-1)(3rh-r-h-1)(4rh+r+h).
- The guard list is complete: the (n, z) determinant of W30, W31 is -(h+1)(r+1)(4hr+h+r)(3hr-h-r-1)/(65536c^3d^2).
- K0 = 0 is derived on this chart (X84; reproduced in `review/K/probe_ordinary_kap.txt`: H30 residual
  -(4/3) kappa F_b, J residual -4 kappa F_b).
- Reruns: all nine byte-identical, 4-31 s each.
- The transport equation R_1 f_r + S_1 f_h + (U d_c + V d_d) g = 0 was re-derived (EU = z - 2AU + 2T(c+d)U, Ec = U,
  EA = O(A^2)), and w_1 = z_1(h, r) is exact.
- The mod-65521 determinant witness is sound: the defining polynomial has the root 53235, every denominator is a unit
  and the monic cofactor stays monic.
- Own engine (`review/O/own_f.py`, `own_T.py`): the angular constants f and the transports T_H, T_c_sum,
  T_d_difference agree exactly with the lane's at four rate pairs.
- Neither C_0 nor the D_eH30 transport is needed. With C_+ or C_- alone the witness residues are 62301 and 54561, and
  on the minor gcd(T_H, T_c_sum) = 1 (`alt_equations.txt`).
- Inputs: X84 V6 (rates are complex scalars off Phi), accepted in outline; X78's reduction, accepted in outline.

### Singular finite forcing at K0 = 0 (fork F)

Fork F's own engine (`review/F/own_fin.py`) uses eng.py rows, the referee ring of X84's review and the physical
E = tD. Its laurent.txt shows that W30, W31, H41, H42 have no T^-1 terms, and that H40 (Laurent term set to 0 by the
lane) is used by no decisive script. All 15 decisive lane scripts rerun byte-identically (`rerun_times.txt`).

| # | Locus (`finite.md` lines) | Grade | Own evidence | Missing |
|---|---|---|---|---|
| 6 | Open first factor 3hr - h - r - 1 = 0, **any K0** (5-19) | ACCEPTED | r = 2, 3, -1/2 with K0 = 135/14, -6/5, 212/49: A_1 = 0; H41, H42 zero through z^2; z^3 equal to lines 14-16 | identical vanishing in unrestricted rates only in the lane |
| 7 | Row change to (H30, J), (W30, H30); z_1 (21-27) | ACCEPTED | det(H30, J) = h(h+1)/(192c^2d) at h = 2; z_1 at U = 0, V = 0 and four rates of the second factor | - |
| 8 | U = 0 and V = 0 (29-56) | ACCEPTED | angular equations proportional to the lane's at sample (h, o); same degree-10 ideal without D_H2 (Singular and sympy); own transverse det at (2, 3) coprime to q in Q[h]/(q); negative control V0swap fails as the lane reports | angular equations compared at sample points only |
| 9 | Points (-1, 0), (0, -1) (46) | ACCEPTED | projected H30 has no linear part; z^2 coefficients -16/3, -64/3 | - |
| 10 | Intersections 7r^2 + 4r + 1 = 0 (46-50) | ACCEPTED | W31 z coefficient 0 and z^2 coefficient -8(r-1)^2/((3r-1)^2(ch+dr)) at r = 2, 3, -1/2 | not evaluated at the complex roots (lane's `first_points` only) |
| 11 | Open second factor 4hr + h + r = 0 (44, 58) | accepted in outline | lane parametrization annihilates own constant terms at r = 2, -3, 1/2, 5; det nonzero | own rank test over Q(r) and pole ideal |
| 12 | Exceptional fibre 2r^2 + 11r - 3 = 0 (60-76) | accepted in outline | in Q[w]/(q8): graph holds with Z0(w), constant terms vanish, all 3-row dets coprime to q8; dropped denominators lose no w (`exc_dens.txt`) | completeness of the degree-8 list rests on the lane's limit equations |
| 13 | Origin r = h = 0 (78-95) | ACCEPTED | Z0 = 19/32 and the same three equations; incompatible by hand (62o = 1307, and 384o^2 - 5512o + 15439 != 0 there) | nearby-rate regularity only in the lane's `origin_symbols.py` |
| 14 | Spatial-degree lemma (52-54) | ACCEPTED | scaling argument; own top degrees -2 (H30), -3 (W30, W31, J), -4 (H41, H42), top parts carry only eta, chi, 4 - o | - |

All of 7-13 use H30 as a pivot or as a row, so they hold at K0 = 0 only. Only 6 holds for every K0.

### The scope statement and the structure claim

**15. Scope statement** (`result.md`:5). **Correct and necessary.** The K0 hypothesis of the singular charts is not
justified by any prior argument. See "The K0 question" for how much of it the referee could remove.

**16. "The listed frontier has no lifted descendant"** (`result.md`, Structure). This holds at K0 = 0 at the grades
above. At K0 != 0 it fails at four rate points (below). The heuristic about position-scalar combinations is graded
**heuristic**, as the lane says.

## The K0 question

**Setting.**
- At F_0 != 0, T = (4 - o)A^2/F, so the radial row is H30 = H30^reg - (4/3) K0 A^3/T = H30^reg - (4/3) kappa A F,
  with kappa = K0/(4 - o).
- The lane engine carries kappa through H30, its frozen derivative and J (`affine_graph.py`:30-36, 155-160).
- The frozen derivative of the full H30 differs from the physical one by a multiple of the full H30, so J stays a
  constraint at K0 != 0.
- Fork E confirms the form of the Laurent term in its own physical chart, and that no other row used has one.

**Is the gap real? Yes.**
- X84 `intermediate.md`:62 derives K0 = 0 from the radial row at order A on the ordinary W graph. There the regular
  part has zero A coefficient.
- The singular strata are the zeros of the W determinant (h+1)(r+1)(4hr+h+r)(3hr-h-r-1). There the W graph does not
  exist and the argument does not apply.
- REVIEW_3 states "(m = 1/2, omega_F != 4, K_0 = 0)" as the hypothesis of open question 2. Its Relation 1 proposal
  ("F_0 != 0 (then m = 1/2, omega_F != 4, K_0 = 0, ...)") reads as if K0 = 0 followed; that must not be merged as
  written (see Errors).
- `finite.md` puts `kap: 0` into every singular chart script except the open first factor: `angular.py`,
  `covectors.py`, `first_points.py`, `first_exceptional.py`, `origin_chart.py`, `origin_symbols.py`,
  `transverse_coeff.py`, `at_origin.py`, and the K0 = 0 runs of `half_probe.py` / `level4.py`.

**First-order screening** (referee; lane engine with kappa free; `review/K/probe_*_kap.txt`, `consts.txt`, 2-4 s each).
- Where two rows form a unit pivot in (n, z), the graph is regular in A at all nearby rates, and every row vanishes
  at A = 0 (checked: all constants are 0, `consts.txt`).
- The order-A residual of every other row is kappa F_b times a rational function of the rates. At kappa = 0 it
  vanishes identically, since all rows agree there with the ordinary first displacement.
- Where that function is nonzero at the residue rates, the residual is a unit times A, so K0 = 0. Rate corrections
  do not matter.

| Stratum | Pivots in (n, z) | Order-A residual | Consequence |
|---|---|---|---|
| ordinary | W30, W31 | H30: -(4/3) kappa F_b; J: -4 kappa F_b | K0 = 0 (X84) |
| U = 0, h not 0, -1 | H30, J; det h(h+1)/(192c^2d) | W30: -kappa(h+1)(3h+1)/(128d); all rows proportional | K0 = 0 unless h = -1/3 (the lane's remark, reproduced) |
| V = 0, r not 0, -1 | H30, J; det -r(r+1)/(192c^2d) | W30: kappa(r+1)(3r+1)/(128c); all rows proportional | K0 = 0 unless r = -1/3 (new) |
| 4hr + h + r = 0 | W30, H30; det r(r+1)(3r+1)(d(4r+1) - c)(7r^2+4r+1)/(24576c^3d^2(4r+1)^3) | every row 0 except J: -kappa(r^2+4r+1)/(8(4r+1)) = -2 kappa F_b | K0 = 0 on the whole open factor (r^2+4r+1 = 0 on it means F_b = 0) (new) |
| 3hr - h - r - 1 = 0, open | (n, A) by W30, W31, clock z | rows used carry no Laurent term | any K0 (lane) |

**What is left after the first order:** nine rate points.

| Point | Where |
|---|---|
| P1 = (-1, -1/3) | U = 0 meets the second factor |
| P2 = (-1/3, -1) | V = 0 meets the second factor |
| P3 = (-1, 0), P4 = (0, -1) | rank one; the lane's (W30, J) chart in (n, A), clock z |
| P5 = (0, 0) | the origin |
| P6, P7 | 7r^2 + 4r + 1 = 0 on the first factor |
| P8, P9 | 2r^2 + 11r - 3 = 0 on the first factor, the exceptional fibre |

At each point the K0 != 0 residual is kappa times a linear form in the rate displacement delta. So delta competes
with the normal displacement, which the K0 = 0 arguments never had to face: there the projected rows have no linear
term at any nearby rate.

**Higher-order tests** (referee, same engine; scripts and transcripts in `review/K/`).

- **P1, P2: excluded** (`k0_p12.py`, 587 s for both).
  - Chart: pivots H30, J, clock A, rates r0 + e u, h0 + e s.
  - Each of W30, W31, I, B, DW30, DW31, DH30, H41, H42 has order-A residual kappa e (a_i u + b_i s) and order-A^2
    residual q_i.
  - delta >> A is impossible: the W30 and W31 forms are independent (determinant kappa^2/(6144cd) at P1, the mirror
    value at P2).
  - delta = O(A) needs every 3x3 minor of [a | b | q] to vanish identically in c, d. The (W30, W31, DW30) minor is
    -kappa^3 (8c^2 kappa + 48cd kappa - 18c - 144 d^2 kappa + 25d)/(1179648 c^2 d^2) at P1 and
    -kappa^3 (144 c^2 kappa - 48 cd kappa - 25c - 8 d^2 kappa + 18d)/(...) at P2. Both are nonzero for kappa != 0.
  - 44 of the 84 minors are nonzero at each point.
- **P5, the origin: excluded** (`k0_origin.py`, 4 s).
  - H30 solves n (pivot 1/(192cd)). Kappa enters the W-projected H41, H42 only through n's A coefficient, which
    comes from H30's A coefficient -(8cd kappa - c - d + h_F omega_G)/(96cd).
  - The z^2 coefficient of projected H42 is unchanged, so z = O(A) still. The projected rows have no linear part at
    any nearby rate, so there is no delta competition.
  - The two quadratics in Z = res(z/A) have resultant -4096 c kappa (884736 c^3d^3 kappa^3 - ... - 156 d^3). Its
    (c, d) coefficients have gcd 4096 kappa.
- **P6, P7: excluded** (`k0_fast.py review P67`, 203 s; x a root of 7x^2 + 4x + 1).
  - Chart: pivots W30, H30 in (n, A), clock z. The pivot determinant mod 7x^2 + 4x + 1 has c^2 coefficient
    kappa (204624x + 129360)/117649, so it is a unit.
  - Along g = 0 every order-z residual vanishes for all r. Off g = 0 only J has a g-slope,
    16 kappa (2779cx - 175c + 4273dx + 1763d)/(...), so g >> z is impossible.
  - For g = O(z), W31's z^2 coefficient, -96(1904c kappa x + 1456c kappa - 3776 d kappa x - 1504 d kappa + 897x +
    23)/(...), must vanish. Its position-free part 897x + 23 is not 0.
- **P3, P4: not excluded at second order** (`k0_fast.py review P3|P4`, 30 s each).
  - Chart: pivots W30, J in (n, A), clock z.
  - Through order z^2 every row except projected H30 vanishes, even at displaced rates.
  - Projected H30 gives one relation, -(kappa/9)(delta_r + 4 delta_h) z + (16/3)(16 d kappa - 1) z^2 + ... = 0 at P3
    (mirror at P4: -(2 kappa/9)(4 delta_r + delta_h), 64(16c kappa - 1)/3). With delta ~ z this is solvable.
  - At K0 = 0 the same coefficient -16/3 closed the point; at K0 != 0 one rate combination absorbs it.
  - A third-order test with delta ~ z is needed. The referee's attempt, `k0_p34_order3.py review P3` (graph to
    order z^3 with e, u, s symbolic), did not finish within the review (stopped after about 35 min at 1.1 GB).
    A faster route: specialize u, s to the relation first, or work in flint throughout as `k0_fast.py` does.
- **P8, P9: open.**
  - With kappa != 0 the projected radial row reads -(4/3) kappa F_b A + q_zz z^2 + ..., with
    q_zz = 64(r-1)^2/(3(3r-1)(7r^2+4r+1)) != 0. So z^2 ~ A, that is v(z) = v(A)/2. At K0 = 0, z = O(A).
  - Then W31 on the W30 graph forces g = 3hr - h - r - 1 ~ z if its static z^2 coefficient is nonzero.
  - The rate transport E r = 16(z - 2UA) + ... makes the leading coefficient of r - x non-constant, as on X84's
    exact equal-rate family.
  - This needs a weighted chart with z, g, r - x ~ sqrt(A) and the nonradial projected rows at order A^(3/2), where
    z^3, zA and the rate terms meet.

**Grades.**
- The screening (K0 = 0 on the open singular strata) and the exclusions of P1, P2, P5, P6, P7 at K0 != 0 are
  **CLAIM**: the referee's own computations, with exact arithmetic but the lane's engine, now carrying the kappa column.
- What supports them independently:
  - the Laurent term's form and its absence from the other rows, in fork E's and fork F's own engines;
  - X84's ordinary-chart residual -(4/3) kappa F_b, reproduced in the same engine.
- What is missing for ACCEPTED: a second engine for the kappa column. Fork F's `own_fin.py` has the Laurent
  conversion and could run the three stratum residuals in well under an hour.

## Errors and overstatements

1. **X84 `REVIEW_3.md`, Relation 1 (proposed graph text) and open question 2.** "F_0 != 0 (then m = 1/2,
   omega_F != 4, K_0 = 0, ...)" states K_0 = 0 as a consequence of F_0 != 0. It is derived only on the ordinary
   chart (X84 `intermediate.md`:62). Correct statement: "F_0 != 0 forces m = 1/2 and omega_F != 4; K_0 = 0 on the
   ordinary chart and on the open singular strata (X86 REVIEW), not shown at four rate points". The graph merge must
   use the text in "Relation to the graph" below.
2. **`result.md`:3 and the table row "2(b), 2(c)".** Both are correct with the hypothesis "with K0 = 0" stated in the
   same paragraph, but the table row does not repeat it. The row holds at K0 = 0 except for the open first factor.
3. **`lower.md`, the tie paragraph.** It cites `lower_tie.py` for G. The transcript that shows G is
   `lower_tie_bounded_review.txt` / `_lane.txt`, which is tracked but not linked (fork E).
4. **`lower.md`, J/A formula and short-symbol constants.** The constants -11/2 and -1/2 are frozen-chart values. The
   physical chart gives -3/2 and 7/2, with the same z^2/T = -5/64 (fork E). The result does not change; the file
   should say which chart.
5. **`lower.md`, last sentence ("excludes the equal-rate locus for every 0 < m < 1"), and `equal.md` ("settles the
   equal-rate case at K0 = 0, m >= 1/2").** These hold only with X84's bounded and simple-root exclusions, which are
   accepted in outline. The text says "accepted in outline" once, in `equal.md`, but the headline in `result.md` does
   not.
6. **`result.md`, row 2(a), "the transported radial equation gives a unit gcd".** This is the transport of D_eH30.
   Either nonradial transport also gives gcd 1 (fork O). Wording only.
7. No mathematical error was found in any of the four proof files.

## Relation to the graph

The proposals of X83 REVIEW and X84 REVIEW, REVIEW_2, REVIEW_3 are not merged yet. The texts below amend X84
REVIEW_3 "Relation to the graph".

1. **REVIEW_3 Relation 1 (entry 3, generic-position configurations), replace its item "p = 1, 0 < m < 1" by:**
   - p = 1, 0 < m < 1: both positions affine with 16UV = U + V - F_0 (ACCEPTED, X84 REVIEW_3 verdict 3). Excluded:
     - F_0 = 0, r = 16U - 1 != 1, every 0 < m < 1: ACCEPTED (X84 REVIEW_3 verdict 6, V1-V5).
     - F_0 = 0, r = 1 (equal rates):
       - 0 < m < 1/2 at every omega_F and K_0, and K_0 != 0 at 1/2 <= m < 2/3: ACCEPTED (X86 REVIEW verdicts 1-3);
       - K_0 = 0, m >= 1/2: accepted in outline (X86 verdict 4 with X84 REVIEW_3 V7).
     - F_0 != 0 (then m = 1/2, omega_F != 4):
       - with K_0 = 0, at every rate pair: ACCEPTED on the ordinary chart (X86 verdict 5; uses X84 V6, accepted in
         outline). On the singular strata ACCEPTED, except the open factor 4hr + h + r = 0 and the exceptional
         fibre 2r^2 + 11r - 3 = 0 of 3hr - h - r - 1 = 0, accepted in outline (X86 verdicts 6-14).
       - with K_0 != 0: K_0 = 0 is forced on the ordinary chart (X84) and on the open singular strata; at the
         rate points (r, h) = (-1, -1/3), (-1/3, -1), (0, 0) and the two points 7r^2 + 4r + 1 = 0 on
         3hr - h - r - 1 = 0 it is excluded at second order. CLAIM (X86 REVIEW, "The K0 question"; referee
         computation in the lane's engine).
       - Open: K_0 != 0 at (r, h) = (-1, 0), (0, -1) and at the two points 2r^2 + 11r - 3 = 0 on
         3hr - h - r - 1 = 0.
     - Uses X78's reduction to the generic position prime (accepted in outline).
2. **[a6f912ca] Missing (1)**, as proposed in REVIEW_3 Relation 2: replace "the intermediate affine pair at p = 1 on
   r = 1 and on F_0 != 0 (X84 REVIEW_3, open questions 1-2)" by "the intermediate affine pair at p = 1, F_0 != 0,
   K_0 != 0, at four rate points (X86 REVIEW, open question 1)". The rest stands (dim S <= 3 is X75's CLAIM; the
   ratios F/(VL) = 1, -1/3 per the X84 ratio check).
3. **[29f45d4d] (b)**, as proposed in REVIEW_3 Relation 3: add "and the intermediate affine pair at p = 1 except
   K_0 != 0 at four rate points (X84, X86)".
4. No fact is contradicted.

## Open questions

1. **K0 != 0 at finite forcing, four rate points.**
   - (r, h) = (-1, 0) and (0, -1): through order z^2 only the projected radial row constrains, and it fixes one rate
     combination. Does the z^3 layer, with delta ~ z and the rate transport, close them?
   - The exceptional fibre 2r^2 + 11r - 3 = 0, h = (r+1)/(3r-1): K0 != 0 forces z^2 ~ A. Does the weighted chart
     z, g, r - x ~ sqrt(A) close at order A^(3/2)?
2. **Second engine for the kappa column.** The three stratum residuals -kappa F_b (3h+1)/(8d),
   kappa F_b (3r+1)/(8c) and -2 kappa F_b, and the P1, P2, P5-P7 tests.
3. **X84 V6 upgrade** (fork O): show that the rational profile map (o, chi, eta)(r, h) contracts no curve off Phi.
   That would make the ordinary chart unconditional on V6.
4. **X84 V7's bounded chart** (constants 3585, 3525): a second engine would make the equal-rate case at K0 = 0
   ACCEPTED as a whole.
5. **Is there a reason the residual is always kappa F_b times a rate function?** On the ordinary chart, U = 0,
   V = 0 and the second factor the forcing residual is -(4/3) kappa F_b, -4 kappa F_b, -kappa F_b (3h+1)/(8d),
   kappa F_b (3r+1)/(8c) and -2 kappa F_b. A structural explanation would make the screening a one-line lemma.

## What it answers

**The brief.** Lane 1 of REVIEW_3 Next steps (loci 1(a), 1(b), 2(b), 2(c)): all done. The lane also did the two
"hard" loci of lane 2 (2(a) and 1(c)), in 113 min, with the stop rule applied: every algebraic rate was carried one
transverse layer beyond its creation. The premise was right: these are exactly the loci (T) needs at h_F != 0. The
one thing the brief (and REVIEW_3) got wrong is the K0 = 0 stipulation, which the lane caught.

**P3's test on the h_F != 0 tree.** The last coarse node is closed except K0 != 0 at four fixed rate points. Those
are fine, local loci with an explicit next computation each.

**What follows for (T) at h_F != 0.** Given the grades above, (T)'s threefold half at h_F != 0 reduces to:
- K0 != 0 at the four rate points (open question 1);
- the ratios F/(VL) = 1, -1/3 at 1 < p < 2 (REVIEW_3 open question 3; separate check);
- the inputs dim S <= 3 (X75, CLAIM), X78's reduction, X84 V6 and V7 (accepted in outline).

**Hand or computer** (the user's question). "Hand" means the last step is a short argument a reader can check, given
the coefficients it uses. Those coefficients always come out of long series computations: no locus is hand-readable
from the equations up.

| Locus | Closing step | Hand / computer | What the reader must take from the machine |
|---|---|---|---|
| 1(a) lower interval | valuation comparison of corrected H (T coefficient -1/6) and corrected J/A (z^2 coefficient -64) | hand | about six low-order coefficients on the W30 graph |
| 1(a) tie m = 1/3 | three leading relations, then the u^9 unit 8Z^3(c+d)/(5cd) after cancellation through u^8 | computer | the vanishing through u^8 and the 16-term u^9 polynomial |
| 1(b) K0 != 0, 1/2 <= m < 2/3 | H30^reg = o(A) against v(A^3/T) <= v(A) | hand | the unit cubic of W31/(z b0^2); divisibility explained by two exact families |
| 1(c) double direction | the moment identity kills every static term of J; its weight-4 part -64Az^2/3 | hand | the -64 coefficient (identity checkable: static rows of 5, 7, 8 terms); X84's 3585/3525 |
| 2(a) ordinary chart | degree-35 resultant gcd, degree-30 number field, mod-p determinant witness, length-30 minor scheme | computer | all of it |
| U = 0, V = 0 | degree-10 angular ideal, rank test in Q[h]/(q) at (2, 3) | computer | angular coefficients, lex basis, quotient arithmetic |
| open first factor (any K0) | difference of the two cubic coefficients is a unit | hand | the two cubic coefficients, and vanishing of lower ones in unrestricted rates |
| (-1, 0), (0, -1) | one unit z^2 coefficient (-16/3, -64/3) | hand | that coefficient |
| 7r^2 + 4r + 1 = 0 | one unit z^2 coefficient | hand | that coefficient and the pivot |
| open second factor | (o, eta, chi) rational in r, rank tests over Q(r), unit pole ideal | computer | all three |
| exceptional fibre | blow-up, degree-8 lex basis, determinants coprime to it | computer | limit coefficients, lex basis, quotient arithmetic |
| origin | three scalar equations; 62o = 1307 against a quadratic | hand | the three coefficients |
| K0 screening (this review) | one residual per stratum, kappa F_b times a rate function | hand | three residuals |
| K0 at P1, P2 / P5 / P6, P7 (this review) | a 3x3 minor / a resultant of two quadratics / one position-free constant | hand (small) | the minors' entries |

Count: 9 of 14 closing steps are hand-readable; the 5 computer-certified ones are exactly the loci that are curves
or the whole plane of rates (the ordinary chart, U = 0, V = 0, the second factor) or that need a blow-up (the
exceptional fibre, the tie at m = 1/3).

**The common pattern.**
- Every closure uses two facts.
  - *Independent positions.* The residues c, d are algebraically independent over the complex constants (rates,
    profiles, kappa). So every coefficient of every monomial c^i d^j of a row must vanish separately, and one row
    gives several scalar equations.
  - *Few profile scalars at the top position degree.* At the top homogeneous degree in the positions (the scaling
    (c, d, A, T, z) -> (s c, s d, A/s, T/s^2, z/s)), the seven rows C3, W11, H30, W30, W31, H41, H42 carry only three
    profile combinations: o = omega_F, eta = l_FF + h_F(omega_G^2 + l_GG) and chi = beta(omega_G^3 + 3 omega_G l_GG +
    m_GGG) (verdict 14).
- Each locus then becomes a fixed, overdetermined algebraic system in at most two rates and three profile scalars.
  It closes in one of three ways:
  - one equation has no solution: a single unit coefficient, at the points and intersections and on the open first
    factor;
  - a few equations are incompatible: the origin, the equal-rate tie;
  - the solutions are finite and fail a rank-3 transverse test one order higher: the number-field loci.
- The static degeneracies themselves always come from exact families: the affine family z = 0, the exponential base
  b0 = 0, and the moment identity. The obstruction comes from the physical centre (A, T) entering at the next order
  (fork E).
- **How far from a conceptual proof.**
  - The hand-readable half already reads as "one coefficient of the centre term is nonzero".
  - The computer half needs, for a conceptual replacement, an explanation of why the top-degree system has no
    transverse solutions. That would mean a statement about the scaling-limit model, in which positions are large
    and only (o, eta, chi) survive, not about the full rows.
  - The lane's heuristic points the same way. If that limit model can be written down in closed form (its rows are
    the top homogeneous parts, a finite object), the generic strata might close by an argument on that model alone.
  - Nobody has tried this; it is the most promising route to a proof a reader can follow (Next steps 3).

## Tools and techniques

- **Projection by unrestricted static covectors.**
  - Subtract a_i W30 + b_i W31, with a_i, b_i rational in the full rates, so that a row has no linear term in
    (n, z, A) at every nearby rate.
  - This makes arbitrary rate corrections harmless and is what closes most singular points at K0 = 0.
  - It is also exactly what fails at K0 != 0: the forcing kappa A F is a linear term no covector removes. Hence the
    delta competition at the rank-one points.
- **Top position degree (spatial scaling).** It reduces the profile dependence of all seven rows to (o, eta, chi),
  so every transverse test is finite-dimensional. Reusable for the pressure case (AX_p) wherever positions are
  independent.
- **Transport of an angular constant.** R_1 f_r + S_1 f_h + (U d_c + V d_d) g = 0 tests a full transverse layer
  without knowing higher rate corrections. Reusable on any chart whose constant coefficient is position-independent.
- **A mod-p determinant witness for a number-field resultant.** The defining polynomial has a root mod p, every
  denominator is a unit, and the cofactor stays monic; then a nonzero residue certifies a nonzero characteristic-0
  resultant. Cheap and sound.
- **Exact static identities** (3H30' + W31 + C3''' = 0; divisibility by z b0^2 from two exact families) remove
  whole static directions at once, where weighted expansions would need many orders.
- **The kappa screening** (this review): with kappa as an extra column, one residual per stratum decides where K0
  can be nonzero. All residuals seen are kappa F_b times a rate function.

## Important

1. **The K0 = 0 hypothesis of X84 REVIEW_3 open question 2 is not a theorem.** Do not merge REVIEW_3's Relation 1
   text "F_0 != 0 (then ... K_0 = 0 ...)". Use Relation 1 above. After this review K0 != 0 is open only at four
   fixed rate points, (-1, 0), (0, -1) and the exceptional fibre 2r^2 + 11r - 3 = 0 of the first factor. The
   exclusions elsewhere are a referee CLAIM in the lane's engine.
2. **Everything else in X86 stands:** ACCEPTED, or accepted in outline where it rests on X84 V6/V7 or on the lane's
   symbolic-in-rate computations (open second factor, exceptional fibre).
3. **The equal-rate locus (question 1) is closed for every K0** (accepted in outline as a whole):
   - m < 1/2: every K0 (verdicts 1, 2);
   - 1/2 <= m < 2/3: K0 != 0 is excluded (verdict 3);
   - m >= 2/3: K0 != 0 is excluded by X84's radial valuation;
   - K0 = 0, m >= 1/2: verdict 4, with X84 V7.

## Next steps

1. **One short lane (2-3 h, workstation; Astra or Opus): K0 != 0 at the four points.**
   - (-1, 0) and (0, -1): the z^3 layer with delta ~ z (`review/K/k0_p34_order3.py` is a start), then the transport
     of the radial relation.
   - The exceptional fibre: a weighted chart z, g, r - x ~ sqrt(A), nonradial rows at order A^(3/2).
   - Also: a second engine for the kappa screening (fork F's `own_fin.py` has the Laurent conversion).
   - This lane closes the intermediate node completely.
2. **Graph merge:** X84 REVIEW, REVIEW_2, REVIEW_3 and this review together, with Relation 1 above replacing
   REVIEW_3's.
3. **Exploratory, toward a proof a reader can follow:** write down the top-position-degree limit of the seven rows
   (a finite system in o, eta, chi, the rates and the scaled normals) and test whether the generic strata (ordinary,
   U = 0, V = 0, second factor) can be excluded on it by an argument rather than by elimination. Worth one
   exploratory lane after 1.
4. **After the node:** dim S <= 3 (X75 verdict 9) is the input under (T)'s threefold half that most needs an upgrade;
   then X84 V6 and V7.

## Reproduction (this review)

All runs: `SW_CORES=<cores> SW_MEM_GB=1 swarm/sw run X86 <script> <args>` from the repository root, peak memory
140-560 MB.

- Forks E, F, O: `review/E/log.md`, `review/F/log.md` (`rerun_times.txt`), `review/O/log.md`. Referee rerun of
  `origin_chart.py review`: `review/origin_chart_rerun.txt` (18 s, identical).
- Referee:
  - the lane's `half_probe.py` with kappa free: `swarm/X86/half_probe.py review U0|V0|second|ordinary 1
    keys=W30,W31,H30,J,I,B,DW30,DW31,DH30,H41,H42` -> `probe_*_kap.txt` (2-4 s);
  - `review/K/consts.py` -> `consts.txt`;
  - `review/K/k0_points.py` (10 s), `k0_p12.py` (587 s), `k0_origin.py` (4 s);
  - `k0_fast.py review P3|P4|P67` (30 s, 30 s, 203 s), `k0_p34_order3.py review P3` (unfinished, stopped).
  - `k0_p34.py` and `k0_p67.py` are slower first versions of `k0_fast.py`, stopped by the referee; their partial
    output is `k0_p67_slow_incomplete.txt`.

## Addendum 2026-12-05: verdicts 11 and 12 (X84 REVIEW_3 Addendum 2, Next steps)

Late referee (Opus, API credits), cores 12-15, 2 GB.
- Two helpers did the computations, both on cores 14-15 at 1 GB: a fork of this referee for verdict 11, a sub-agent
  for verdict 12. Scripts and transcripts are in `review/L/`: `RUN.sh` for verdict 11, `exc_RUN.sh` for verdict 12.
- The referee read the transcripts and reran the decisive chains: `exc_lim.py P1 2 3`, `exc_elim.py` and `trans.py`.
  All reproduced (times excepted; 220 s).
- Engine: fork F's `review/F/own_fin.py`, unchanged (X84 referee rows `eng.py`, physical E = tD). The Q(r)
  arithmetic is own (`qr.py`).
- No lane chart code is used. The lane's formulas enter only as data to compare with, except the covectors, which are
  re-derived below. The graph is unchanged.

**Covectors** (`cov.py`, 7 s): the own static linear parts are computed symbolically in U, V, c, d. Rows: W30, W31,
H30, H41, H42, DW30, DW31, DH30, DH41, DH42, with the D rows from the physical E. They equal `covectors.txt` exactly and
are free of the profiles.

**Verdict 11: the open second factor 4hr + h + r = 0, K_0 = 0. Accepted in outline -> ACCEPTED** (local argument).
- **Angular equations** (`ang.py`, `ang_solve.py`; 13-56 s each):
  - Setting: r symbolic, h = -r/(4r+1); o, eta, chi symbolic; W30, H30 solved for (n, z) with clock A.
  - Positions are set to (2,3), (3,5) and (1,4). Each is a specialization of the position-coefficient equations, so
    the 19 equations obtained are necessary conditions.
  - The pivot determinant is proportional to r(r+1)(3r+1)(d(4r+1) - c)(7r^2+4r+1)/(4r+1)^3. Its position roots
    12r + 1, 10r + 1, 16r + 3 differ between the samples, so each is covered by the other samples.
  - Order 5 gives the same equations as order 4.
  - A second profile set (b = 2/3, omG = 3/5, lGG = -4/7, the other profiles changed) gives identical equations, 21 of
    21. So they depend on the profiles only through (o, eta, chi).
- **The radial equation fixes o:**
  - H2 = -r^2(4r+1)^2 [16(7r^2+4r+1)^2(13r^4+32r^3+24r^2+8r+1) o - N_o(r)].
  - The own o(r) equals the lane's (`second_params.txt`).
  - r is a complex scalar: as a polynomial in r, H2/r^2 has leading coefficient proportional to 10192 o - 39085 and
    constant term proportional to 16 o + 325, which never vanish together.
- **eta and chi:** with o = o(r), the 18 nonradial equations are affine in (eta, chi). Their unique solution is the
  lane's eta(r), chi(r). The lane's parametrization annihilates every own equation identically in r (`ang_solve.txt`).
- **Exceptional rates** (own list, `ang_poles.txt`). The gcd of the 2 x 2 (eta, chi) minors is proportional to
  r^2(4r+1)^3(7r^2+4r+1)^6(39r^2+356r+89)(13r^4+...)^2.
  - 13r^4 + ...: the o coefficient of H2 vanishes but its o-free part does not, so there is no solution. Singular on all
    own equations, with guards and denominators inverted, gives [1].
  - 39r^2 + 356r + 89: the (eta, chi) columns have rank 1 and the augmented matrix rank 2, so the system is
    inconsistent. Singular gives [1], as `second_param_poles.txt`.
  - The guards are handled elsewhere:
    - r = -1 and r = -1/3, i.e. U = 0 and V = 0: verdict 8;
    - 7r^2 + 4r + 1: verdict 10;
    - r = 0, the origin: verdict 13;
    - r^2 + 4r + 1, i.e. F_b = 0, so F_0 = 0: X84 REVIEW_3 verdict 6;
    - 4r + 1: not on the curve;
    - o = 4: excluded by hypothesis.
- **Rank test over Q(r)** (`trans.py`, 201 s):
  - Own top homogeneous rows, DH41 from the physical E, with the parametrization substituted.
  - The angular constant terms vanish identically in r, at all three shifts and at both positions.
  - At (2,3), after the guards are removed and the position-pivot factor kept, the determinants have degree 59
    (P_H, P41, P42) and 61 (P_H, P41, P_DH41). Their gcd is 12r + 1, the (2,3) pivot root.
  - Adding (P_H, P41, P42) at (3,5) brings the gcd to degree 0.
  - This is `second_transverse_review.txt` exactly (59, 1, 0).
  - The step to the top homogeneous field is verdict 14 (ACCEPTED).
- No error in `finite.md` lines 44 and 58.

**Verdict 12: the exceptional fibre 2r^2 + 11r - 3 = 0 of 3hr - h - r - 1 = 0, K_0 = 0. Accepted in outline -> ACCEPTED**
(local argument).
- **Own limit equations** (`exc_lim.py`, 169-337 s per run):
  - Top homogeneous part, arithmetic in Q[x]/(p); every divisor is asserted invertible mod p.
  - Chart: g = dg A with dg symbolic, Z = Z0(w) with w symbolic. Unknowns: N = n/A and the full rate r, with
    h = (1+r+g)/(3r-1). W30/A and W31/A are solved for (N, r).
  - The N pivot and the 2 x 2 Jacobian are nonzero constants of Q(x) at every sample, free of w, o, eta, chi and dg.
  - The dg w coefficient of r_1 is 1: this is the lane's r = x + g w.
  - The limit equations do not depend on dg.
- **Structure.** Each position gives 8 equations: the A^2 coefficient of H30 and the A^3 coefficients of DH30, H41,
  H42, DW30, DW31, DH41 and DH42.
  - H30: quadratic in w with a nonzero leading coefficient in Q(x), linear in eta and o, free of chi. It is
    Q(x)-proportional to the lane's.
  - DH30: in the Q(x)-span of the lane's DH30 and H30 (a normalization difference).
  - The six nonradial rows: cubic in w, linear in chi and o.
  - o != 4 is the only guard; no 1/(4 - o) survives.
- **Elimination** (`exc_elim.py`; Singular via `qslib.singular.run` in Q[chi, eta, o, w, x, zi] with p(x) and
  zi(o - 4) - 1; 2 s):
  - At each of (2,3), (3,5) and (1,4), and with all three together: dimension 0, vdim 8.
  - Each lane basis polynomial reduces to 0 in the own ideal and conversely, so the two ideals are equal: q8, and x, o,
    eta, chi over it (`first_exceptional_lex.txt`).
  - The lane ideal is radical (radical vdim 8), so there are exactly 8 points.
  - At (2,3), H30, DH30, H41 and DH41 alone already give the same ideal.
  - The second profile set gives identical equations.
- **Transversality.** Fork F's `own_exc.py` showed the 8 points fail every 3-row transverse test in Q[w]/(q8). With it,
  the fibre is closed in the own engine.
- **Regularity in (g, A)** of H30/A^2 and of the nonradial rows over A^3 (`finite.md` lines 70-72; this is what makes
  the limit valid at every relative order of g and A):
  - exact at first order for all rates: the (n, z, A) linear part of every row depends on those of W30 and W31,
    identically (`exc_cov_P1.txt`, `exc_cov_P2.txt`);
  - near the fibre: through total order 5 for H30 and 4 for the nonradial rows (dg degrees in `exc_lim_*.txt`);
  - away from the fibre: at 8 sample rate pairs (`exc_ord_*.txt`).
  - To all orders it is the lane's density argument from the ordinary-chart identities at 1, A, T, A^2. Those
    identities are X84 REVIEW_3 verdict 6, V1 (ACCEPTED), and they are also re-derived exactly in all rates in X84
    `review/c6/affine_exact.txt` (X84 REVIEW_3 addendum 3). The argument was read and holds.

**Effect.**
- Verdicts 11 and 12 are ACCEPTED.
- X84 REVIEW_3 Addendum 2 made X84 V6 and V7 ACCEPTED, which makes verdicts 4 and 5 here ACCEPTED, inputs included.
  So every verdict of this review and of `REVIEW.md` is now ACCEPTED (local arguments).
- The intermediate affine pair at p = 1, h_F != 0 is excluded at every rate pair and every K_0: ACCEPTED. It rests only
  on X78's reduction to the generic position prime (accepted in outline).
- **For the merge**, the p = 1 item of X84 REVIEW_3 Relation 1 (as amended by Relation 1 here and by `REVIEW.md`
  Relation 1) becomes:
  - p = 1, 0 < m < 1: both positions are affine with 16UV = U + V - F_0 (ACCEPTED, X84 REVIEW_3 verdict 3).
  - The configuration is excluded at every complex profile, every K_0 and every rate pair. ACCEPTED (local arguments):
    - F_0 = 0, r != 1: X84 REVIEW_3 verdict 6, V1-V5;
    - F_0 = 0, r = 1: X86 `REVIEW_1.md` verdicts 1-4 (verdict 4 with X84 REVIEW_3 V7, Addendum 2);
    - F_0 != 0 (then m = 1/2, omega_F != 4), K_0 = 0: the ordinary chart by X86 `REVIEW_1.md` verdict 5 (with X84 V6,
      X84 REVIEW_3 Addendum 2); the singular strata by verdicts 6-14 (11 and 12 by this addendum);
    - F_0 != 0, K_0 != 0: X86 `REVIEW.md` Relation 1 (K_0 = 0 forced off nine rate points; the nine points excluded).
  - It uses X78's reduction to the generic position prime (accepted in outline).
- `REVIEW.md` Relation 1, last bullet: the inputs are now X78's reduction only.
- `REVIEW.md` Relation 2, "What stays", the inputs accepted in outline become:
  - X78's reduction;
  - the surface exclusion's inputs (X84 `REVIEW.md` verdict 1);
  - the ratios F/(VL) = 1/4, 1, -1/3 at 1 < p < 2 (X84 REVIEW_3 verdict 5, addenda 1 and 3).

  dim S <= 3 (X75) stays the one CLAIM.

**Reproduction.** From the repository root, `bash swarm/X86/review/L/RUN.sh` (7 runs, about 6 min) and
`bash swarm/X86/review/L/exc_RUN.sh` (12 runs, about 12 min), all within 1 GB. The `.pkl` files are regenerable:
`ang.py` and `ang_solve.py` write them.
