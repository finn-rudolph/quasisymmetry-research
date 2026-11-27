Last updated 2026-11-27 14:46 by the prior-art checker of X51 (Claude Opus 5.5)

# X51 prior art: the rest of W11ALL's g0-edge above 65521, and its transfer into M93's lift (R11 I108)

The question is R11 I108, as agreed for X51 (`rounds/R11/LANES.md`). Evidence words follow `rules/COMMON.md`. Nothing
here is refereed. Every computation is mod 65521 with one engine pair (msolve master, the workstation's admitted
build; Singular 4.4.1), so it is a CLAIM or a measurement. Scripts and logs are in `swarm/X51/prior/`. Notation: (h, g,
s) = (h0, g0, s0); O, m are the valuation ring and maximal ideal at a place above 65521; "core" means M40's EC9 core
(e3_1, e3_2, e3_3, e4_2, e4_4; 176699ef) or M60's core (s1v, nr2, nr3, ni2, ni3; the 52 polynomials of W11ALL's input).

## 0. The answer in brief

1. **The transfer is stratum by stratum (new; CLAIM, fitted mod 65521 and 65519 with the same rationals).** The two cores are related by an affine
   triangular map with constant diagonal and coefficients in Z[1/6][h, g, s]:

       s1v = s + e3_1 - e3_2,   nr2 = -e3_3 - 2hs,   ni2 = -e3_1,   ni3 = -e4_2,
       nr3 = -e4_4/3 + (16/3) e3_3^2 + (16h^2/3 + 8s^2/3 + 4gs/3 + 8hs/3 - 8hg/3 - 2/3) e3_3
             + (4s/3 + g/6 + 3h) e3_2 + (g/6 - h) e3_1 + (gs/6 - 4hgs^2/3 - 2hg^2 s/3 + 4h^2 s^2/3 + 4h^3 s/3).

   It is invertible over Z_(p)[h, g, s] for p > 3, with no h, g or s in a denominator. So for every (h, g, s) in O^3
   the M60 core is integral exactly when the EC9 core is. X45 thought that I98 "replaces the whole {v(g0) > 0} part of
   M93's inventory or nothing" (`swarm/X45/PRIOR_ART.md` Sec. 3 item 5). With this map that is no longer so:
   - M93's finite g0-edge unit (h0, s0 units, g0 in m, core integral; the gate's `unitedge_g0_k3`, out of memory at
     380 GB; I100) is M40's stratum "h, s units, core bounded". That stratum is closed except for one piece:
     kappa_6 in m with an e5_1 pole (stratum A below).
   - M40's core poles at the g0-edge (stratum B) are exactly M93's corner of the g0-edge with x-infinity.
   - So the "integration check" X48 proposed is more than bookkeeping: it needs this map, proved exactly.
2. **What is left of {v(g0) > 0}** (Sec. 2): one interior stratum at h, s units (A); the h-corner's exceptional loci
   (C1) and its low poles (C2); and three corners of other open M93 items: core poles (B, with x-infinity), s in m
   (D, with the s0-edge) and parameter infinity (E).
3. **First test on core poles: no leading-order exclusion, and more degenerate than x-infinity** (Sec. 4.2):
   - **M40's EC9 (stage 9).** At g = 0 the w-top forms have a common projective zero set of dimension >= 2 for all
     7501 primitive weights in {1..6}^5, at two (h, s). At a unit g the best weights give dimension 1.
   - **M60's stage-11 core at g0 = 0** (M93's weights (2,1,3,2,2)). The boundary has P(w)-dimension 2. In every one
     of the five charts dim J = dim (J + tau) = 2, and tau^k is not in J for any k up to 40.
   - So the core-pole corner is one dimension worse than M93's x-infinity, which is itself unpriced at three
     parameters (orders 1, 3, 3, 3, 8; the ni3-vertex unit was out of memory at 192 GB).
4. **The I105 family reaches both A and B** (Sec. 4.3). On X48's exact graph F, kappa_6 = 0 identically and e3_1, e5_1
   are free. Its end e5_1 -> infinity lies in A, and its end e3_1 -> infinity lies in B (e4_2 grows with e3_1 there).
   Every residue equation vanishes on F. **Measured for A's mild-pole part A2** (Sec. 4.3): a weaker necessary
   residue system is `[1]` on the whole (h, s) plane with W2 guarded (3 s). Without the guard, at three (h, s), it is
   exactly F's slice e5_1 = 0: e3_3 = 0, e4_4 = h^3 s, e3_1 free. So residue units close A off F, and on F A needs
   X48's order-two step in a pole chart, or quotient coordinates in which the pole costs nothing (X49, 1fe0eca7).
5. **Recommendation: launch an Astra structural lane on the transfer, A and C1 only, cores 0-3** (Sec. 9):
   - Leave B, C2b, D, E to their parent items in M93 and price them only.
   - Odds about 50 % for the transfer with A, about 25 % with C1 as well.
   - Effect on M93: if A closes and the map is proved, I100's unit is retired and the g0-edge is closed up to its
     corners with x-infinity, the s0-edge and parameter infinity. The lift moves from about 5 % to about 6-8 %, not
     more. The pointwise route has no handle at core infinity (item 3), and x-infinity and the s0-edge still dominate
     the price.

## 1. Closest earlier attempts

| Who | What | Outcome | Files |
|---|---|---|---|
| X45 (exploration) | the g0-edge by valuations in M40's model: bounded stratum, two-link coordinates, residue units, ordinary h-corner, h0-edge transfer | bounded low jet with h, s units closed except kappa_6 = W2 = 0 (00066630, 1adf35ab); ordinary h-corner closed; integral raw h0-edge to d8c90967 (20033f92); core poles "out of reach in the tested charts"; FIBRE (branch count at (3,7)) stopped at 58 GB | `swarm/X45/result.md` D2, `strata.md` R3-R5, `REVIEW.md` verdicts 3-12 |
| X48 (structural) | I105 (kappa_6 = W2 = 0) and I104 (the single e5_1 pole) | both closed at 65521 (00f9e6e1 from d5eeb896): exact graph F, exact first-order identity, order-two units, K0 pencil, twice-normalized Hensel; Sigma unit with only h s kappa_6 inverted | `swarm/X48/theorem.md`, `REVIEW.md` |
| M93 (prior art and gate) | the boundary inventory of the three-parameter lift in M60's core | five x-infinity charts (orders 1, 3, 3, 3, 8), the edges g0, h0, s0 at finite core (orders 3, 4, 8), 20-40 units, about 5 %. Gate: nr2 k = 3 in 79 s; g0 k = 3 out of memory at 380 GB (plain) and 128 GB (zg^4); s0 and ni3 k = 8 out of memory at 128 and 192 GB, plain 380 GB retries without an OUT row | `swarm/M93/PRIOR_ART.md` Sec. 4, 7; `rounds/R11/JOBS.md` M93/GATE |
| X49 (Astra, (AX0)(i) lift) | raw (h, s) corner of model J | a free top-level direction broke the graph argument; exact quotient coordinates made top-level poles cost nothing (1fe0eca7) | `swarm/X49/REVIEW.md` verdicts 1-4 |
| X47 ((AX0)(i) lift) | jet infinity of model J over the torus | closed with weights (5, 1, 4), (T1) k = 6, a 64-element basis over Q; walls by integral ratios | `swarm/X47/REVIEW.md` verdict 4; K84 |
| X50 | valuative criterion | the reachable centres on an exact chart are V(I : (p theta)^oo) (029cccaf) | `swarm/X50/REVIEW.md` |
| M70 | EC9 and its matching to CORE10 | nr2 = -e3_3 - 2hs, ni2 = -e3_1 at 14 slices (CLAIM); the other three coordinates never identified | `swarm/M70/REVIEW.md` verdict 3 |

Nobody had identified s1v, nr3, ni3 in M40's coordinates, or measured the core-pole corner.

## 2. The partition of {v(g0) > 0} in M40's coordinates

Every point of the raw conditions with h g s != 0 has an M40 representative over its field, with the same (h, g, s)
(X45 verdict 1). At a place above 65521 with g in m, the cases are listed below. "Low jet" means the 14 coordinates of
levels 3-5. On h, s units, a bounded core makes the whole low jet bounded except e5_1, whose pivot is -768 h^2 s^2 g
(X45 `core_low.txt`). On h in m, the denominators of e4_0, e4_1, e4_3 and e5_* (monomials with h) can fail too.

| Stratum | Hypotheses (g in m throughout) | Status at 65521 | M93 item (through the map of Sec. 0) |
|---|---|---|---|
| bounded, kappa_6 unit | h, s units, low jet in O | closed: 00066630 (b), with Z_0 98b7cf3a and WALLPK 1adf35ab | finite g0-edge |
| bounded, kappa_6 in m, W2 unit | same | closed: 00066630 (c), KU/KP 1adf35ab | finite g0-edge |
| bounded, kappa_6, W2 in m (I105) | same | closed: 00f9e6e1 (a), d5eeb896 | finite g0-edge |
| single e5_1 pole, kappa_6 unit (I104) | h, s units, core in O, e5_1 not | closed: 00f9e6e1 (b), Sigma (d5eeb896) | finite g0-edge |
| **A**: single e5_1 pole, kappa_6 in m | h, s units, core in O, e5_1 not | open | finite g0-edge |
| ordinary h-corner | h in m, s unit, low jet in O, s kappa_6 (24 e3_3 - 1)(32 e3_3 - 1)(4 e3_3 s - 3 e3_0) unit | closed: 00066630 (d), 1adf35ab (R4) | finite g0 x h0 corner |
| **C1**: h-corner exceptional loci | h in m, s unit, low jet in O, that product in m | open | finite g0 x h0 corner |
| **C2a**: h-corner, low pole with core bounded | h in m, s unit, core in O, a pole through an h-denominator (e4_0, e4_1, e4_3, e5_*) | open (not listed in I108; implicit in X45 R4) | finite g0 x h0 corner |
| **C2b**: h-corner, core pole | h in m, s unit, core pole | open | g0 x h0 x x-infinity |
| **B**: core pole | h, s units, a pole in the core | open | g0 x x-infinity |
| **D**: s in m | any h | open | g0 x s0 corner |
| **E**: parameter infinity | v(h) < 0 or v(s) < 0 | open | g0 x parameter infinity |

At the h-corner's residue, kappa_6 s = -60 e3_3 (8 e3_3 - 1) (X45 R4). So C1's loci are residue values e3_3 in
{0, 1/8, 1/24, 1/32} and the line 4 e3_3 s = 3 e3_0. Each is small at the residue. What is open there is the rank and
the high-jet integrality, not the residue system.

Everything closed is one prime and rests on Z_0 (98b7cf3a, CLAIM at two primes). The M40 model carries the stage-10
witness (stage 9 and F1..F5), not stage 11. That sufficed at g = 0, where the residue systems are empty. For a corner
whose residue systems are not empty with stage-10 data, the model can stall where W11ALL would not. (i) at stage 10 is
proved only off a proper closed set (fc3ae9bc).

## 3. What is new

1. The map between the two cores (Sec. 0 item 1; Sec. 4.1). It makes the transfer stratum by stratum and retires the
   "all or nothing" reading of X45's prior art. With it, M93's finite g0-edge unit is covered except A. Its corners
   B, C2b, D and E are M93's own corners, so they can be done in M60's coordinates with x-infinity, the s0-edge and
   parameter infinity.
2. The core-pole corner has no exclusion at leading order in either model, and its leading boundary is one dimension
   larger than at a unit g (Sec. 4.2).
3. The I105 family F has its ends in A (e5_1) and in B (e3_1) (Sec. 4.3). That is a concrete first target in each.
4. Two structural facts, measured: M40's stage-9 model has no grading at all, so no scaling chart for E (Sec. 4.4).
   M60's core pivots carry g0 from a3v on (a3v by g0, up to s7v by g0^5). The g0 = 0 fibre of either core is
   therefore partly an artefact of division, as X45 suspected for M60.

## 4. Cheapest decisive first test (run, 14:13-14:45, cores 0-3, all through `swarm/sw run X51`)

### 4.1 The dictionary (decisive for the transfer)

- **Method.** `dict_probe.py` and `dict_fit.py`; log `prior/dict.txt`.
  - At a point (h, g, s) mod 65521, solve both stage-9 systems with msolve `-P 1`, with L = nr2 + 7 ni2 =
    -e3_3 - 2hs - 7 e3_1 as the last variable: EC9 (5 equations), and M60's eleven polynomials of stage <= 9 from M88's
    `core3_65521.pkl` (labels 8 and 9).
  - Both give a 536-point fibre with the **same eliminant**, and nr2, ni2 match M70's identification.
  - In F_p[L]/(w), each M60 core coordinate is then a combination of the 21 monomials of degree <= 2 in the EC9
    core: an exact fit on all 536 points, at every point tried.
  - The coefficients, interpolated on the grid {1..4}^3 in (h, g, s) (degree <= 3 in each variable), reconstruct to
    the small rationals of Sec. 0. They agree at three random points.
  - The same run at 65519 (M60's core `core3_65519.pkl`) gives the same rationals.
- **Reading.** CLAIM: two primes, fitted on stage-9 solution sets, not derived. The map should be derived from the
  definitions over Q: the raw core coordinates are line Taylor coefficients of the same jet (M64's 892a2711, qexp
  8da8c3b8, M70's `crosscheck.py`). Only then can the lift use it at a characteristic-0 point.

### 4.2 Core poles at g -> 0 (decisive for B)

A K-point with g in m, h s units and a core pole gives, after scaling by its largest weighted pole, a nonzero common
zero of the w-top forms of every row over the residue field (at g = 0 when the rows are read at the residue). An
empty top system for one w would close B.

- **M40.** `corepole_scan.py`; log `prior/corepole_scan.txt`. EC9 at (h, s) = (12345, 34567) and (40503, 2711).
  - At g = 0, all 7501 primitive w in {1..6}^5 give projective dimension 2 or 3. The best w include (1,2,1,1,3).
  - At a unit g, the best w ((1,2,1,4,3), (2,2,1,1,3), ...) give dimension 1, as M93 found in M60's core.
  - With w = (1,1,1,1,1) every top form is e3_3^k times a linear form (`corepole_top.py`): e3_3 dominates.
- **M60.** M93's `binf.py` on the stage-11 core at (12345, 0, 34567), w = (2,1,3,2,2); log `prior/binf_g0.txt`.
  - The top forms give P(w)-dimension 2.
  - In all five charts dim J = dim (J + tau) = 2, and the least k with tau^k in J exceeds 40. The boundary
    V(J + tau) is 2-dimensional in every chart, as is the affine g0 = 0 fibre at finite core (M93's `pedge.txt`).
  - At a unit g the same weights give a curve (M93, `binf_points.txt`).
- **Reading.**
  - Stage 9 alone was not expected to exclude B (its fibres are not empty). The stage-11 measurement is the decisive
    one: at the corner, the leading boundary is a surface, one dimension more than at a unit g.
  - Closing B needs leading-coordinate charts with the relative orders of g and the pole (two boundary divisors),
    stage-10 or stage-11 rows, and probably blow-ups at the vertex where x-infinity's components meet (M93's ni3
    vertex, order 8).
  - That is x-infinity's problem with one more divisor. It belongs with M93's B4 and should not be attacked first at
    the corner.

### 4.3 Where the I105 family ends

X48's exact graph F (`swarm/X48/i105_exact.txt`) has free coordinates e3_1, e5_1, e6_4 over (h, s).
- **kappa_6 vanishes on F.** e3_0 = -h^3/3, e3_2 = -h^2 s and e3_3 = 0 give kappa_6 = -120(3a - c + (h - s)L) = 0
  identically.
- **The low coordinates other than e5_1 do not depend on e5_1.** The e5_1-end of F (e5_1 -> infinity, core bounded)
  is therefore in A. There e5_1 enters the high coordinates linearly (e6_3, e7_2, e7_3, e8_*).
- **The e3_1-end is in B.** e4_2 = -(5h^2/3 + 1) e3_1 + ... grows with e3_1.
- **The order-two coefficients grow on F.** X48's order-two Taylor coefficients have degree 2-3 in e5_1 and 6-8 in
  e3_1 (`i105_order2_norm.txt`; the degree tuple is (e3_1, e5_1, e6_4)).
- **Reading (argued, not computed).** With an e5_1 pole and kappa_6 in m, the slopes satisfy c1 = u P5 + g c11 exactly
  (X48, I104), so z P5 is integral. There are two subcases:
  - **A2**, Zbar = res(g z) = 0: the residue satisfies X45's bounded residue system at e5_1 = 0, with kappa_6 = 0,
    P5 = 0, and rows (9,041) and F4 combined through Pi' = res(z P5). F's slice e5_1 = 0 solves it.
  - **A1**, Zbar != 0: the fifth row's z-slope must vanish (Zbar H_{1,0} = 0 replaces I104's equation for Pi).
  - Residue units can therefore close A only off F. On F, A needs X48's order-two step again, in a chart for the
    pole.
- **Measured: A2** (`a2_probe.py`, `a2_plane.py`; logs `prior/a2_probe.txt`, `prior/a2_plane.txt`).
  - The test system is X45's `wall.build` residue system at e5_1 = 0 with kappa_6 = P5 = 0, and both u-rows
    ((9,(0,4,1)) and F4) dropped. Dropping both is weaker than the combination, so the system is still necessary.
    It has 32 rows, 9 after the unit pivots, in (e3_1, e3_3, e4_4, h, s).
  - With h s and W2 guarded: `[1]` on the whole plane (msolve `-l 44`, 3.1 s), and `[1]` at (h, s) = (3, 7),
    (12345, 34567), (40503, 2711).
  - Unguarded at those three points: the reduced basis is e3_3, e4_4 - h^3 s, so the residue set is F's slice, with
    e3_1 free.
  - Reading: A2 with W2 a unit is empty at 65521, given the derivation above (CLAIM, one engine; the derivation is
    argued, not checked). What A2 leaves is F at e5_1 = 0, plus whatever the vertical graphs over 4h^2 + 1 = 0
    contribute (not visible at random points). A1 is not tested.

### 4.4 Structure checks

- **No grading.** `grading_ec9.py`: the exponent differences of EC9's core and all 23 elimination equations (73495
  vectors) leave only the trivial kernel, the free coordinates e8_0 and e8_2. M40's stage-9 model has no weighted
  homogeneity in (h, g, s) and the jets. Parameter infinity (E) therefore has no scaling chart; it needs a genuine
  compactification of parameters and jets.
- **Where g enters M60's pivots.** `m60_pivots.py` (`prior/structure.txt`): a2v by s, s2v by h s, a3v by h g s^2,
  ..., s7v by h^10 g^5 s^6.

Compute: about 12 minutes of runs in all, each under 2.5 GB.

## 5. Expected failure mode

- **A.**
  - The F slice, with e5_1 a pole instead of a residue coordinate. X48's tangent (n*, R) and order-two numerators
    depend on e5_1 polynomially. In the pole chart the Hensel parameter changes (g, or 1/z, or g z).
  - The rank divisor R does not involve e5_1, so its loci carry over. The leading coefficients in e5_1 may still
    vanish on new walls.
  - The likely stop is a second positive-dimensional family at order two, which needs one more normalization, as
    X48's 16 directions did.
  - Mitigation: try quotient coordinates first. b, V, U are affine in z with integral B0, B1, and the rows see z only
    through g z, z P5 and the slope column. If those combinations are integral coordinates, the pole may cost
    nothing, as the level-8 pole did in X49.
- **C1.** At 24 e3_3 = 1 and 32 e3_3 = 1 the 12-minor drops rank, so the divided coordinates must carry one more
  kernel amplitude. At 4 e3_3 s = 3 e3_0, h eta and the F4 slope separate. At kappa_6 in m, k(g) is unavailable and
  the kappa_6-free two-link construction must include X45's direction q. Each is an X48-sized rank problem at a
  two-parameter corner (h, g in m), with the relative orders of h, g, kappa_6 and the extra free direction e7_5 at
  h = 0.
- **The map.** It can fail only if the fitted identities hold on the generic fibre but not on a vertical component
  over special (h, g, s). A derivation from the definitions settles that.

## 6. Price and odds per stratum (heuristic)

| Stratum | Method | Price | Odds |
|---|---|---|---|
| Transfer: the map exact over Q, and the partition as one implication | derivation from definitions (raw coordinates as line coefficients of the M40 jet) or an exact ideal check; the table of Sec. 2 as a lemma | 1-3 h, local | 85 % |
| A | quotient coordinates; the exact A2 and A1 residue systems from X48's Sigma construction with kappa_6 in m (minutes each; A2 with W2 a unit already `[1]` in a weaker form, Sec. 4.3); on F's slice and the vertical graphs, X48's order-two machinery in the pole chart | one Astra session of 4-8 h; 2-5 cluster jobs of minutes to hours, at most about 64 GB (Z2PLANE took 51 GB) | 55 % |
| C1 | four rank and slope charts at h = g = 0 (X45 `corner.py`, `corner_rank.py`; X47's walls, K84), their intersections; c4630cbc on the bounded part | one session; cluster jobs of tens of GB | 40 % |
| C2a | first-pole charts at the h-corner through the h-pivots (X49's step 1 is the model) | one session after C1 | 25 % |
| B, C2b | leading-coordinate charts with two divisors; stage-11 rows or a stage-11 extension of M40; x-infinity first | with M93's x-infinity, unpriced (order 8 at the vertex out of memory at 192 GB) | under 10 % in this lane |
| D | M101's e7_0 section, s-adic charts from level 3 (e3_0 has pivot 24 s); the symmetric family L at s0 = 0 | with M93's s0-edge (order 8, out of memory at 192 GB) | under 5 % in this lane |
| E | a joint compactification of (h, s) and the jets; no grading exists | unpriced | under 10 % in this lane |

The lane as briefed:
- the transfer with A: about 50 %;
- with C1 as well: about 25 %.

A lane that also tried B, D and E here would spend most of its time on items that M93 must do anyway in a larger
setting.

## 7. Effect on M93's lift price

- **The edge.** The g0-edge's gate unit (order 3) had no answer: 380 GB plain, 128 GB at zg^4. I100 proposes another
  380 GB run. (The s0-edge's order-8 unit had none either.) With the map proved and A closed:
  - the pointwise route replaces that unit and its (T2) over Q;
  - I100 can be retired;
  - the g0-edge is closed at 65521 up to corners shared with M93's other items (B, C2b, D, E).
  - The h0-edge has its integral raw part already (20033f92). So two of the three parameter edges would have
    pointwise partial closures.
- **What stays.** M93's dominant costs are untouched:
  - the five x-infinity charts with the ni3 vertex (order 8; zg^4 out of memory at 192 GB, the plain 380 GB run
    without an OUT row);
  - the s0-edge (order 8, the same story) with the genuine family L;
  - the h0-edge's raw poles;
  - parameter infinity;
  - the corners;
  - (T2) bases over Q with three parameters for every unit of order >= 3.
  - The first test (Sec. 4.2) shows that the pointwise route has no handle at core infinity yet.
- **Estimate:** from about 5 % to about 6-8 %; if A fails, unchanged.
- **The lever.** What would move the lift is the pointwise route at x-infinity with g a unit: a chart whose leading
  system reduces to a residue system with a unit divided minor. Ask that next, after X51 or instead of B here.

## 8. Required reading (for the lane)

- **Facts in full** (`swarm/sw facts show <id>`): 00066630, 1adf35ab, 00f9e6e1, d5eeb896, 98b7cf3a, 176699ef,
  0ff527cf, 20033f92, 029cccaf, 1fe0eca7, c4630cbc, 68342c39, 13108f34.
- **Topic:** `swarm/sw facts render --topic AX` (the (AX)(i) group).
- **Knowledge:** K84 (`knowledge/methods.md`, the whole entry, above all the X45, X48 and X49 bullets and "Walls
  where a pivot vanishes"); K45; K70; K86.
- **Lane files:**
  - X45: `theorem.md`, `strata.md` (R3, R4, R5), `REVIEW.md` verdicts 3, 4, 9, 10;
  - X48: `theorem.md` (I104 and the first-order lift), `k0.md`, `rank.md`, `REVIEW.md`;
  - X49: `REVIEW.md` verdicts 1-4 (quotient coordinates);
  - M93: `PRIOR_ART.md` Sec. 1, 4, 7;
  - this file and `prior/`.
- **Code to reuse:**
  - X45 `rows_q.py` (cache `swarm/X45/scratch/rowsQ.pkl`), `audit.py`, `wall.py`, `double.py`, `corner.py`,
    `corner_rank.py`, `hsmall.py`;
  - X48 `i104_sigma.py`, `i104_solve.py`, `i105_exact.py`, `i105_order2.py`;
  - EC9: `swarm/M79/scratch/tmp/evencore_q.pkl`;
  - M60's core: `swarm/M88/scratch/gen3/core3_65521.pkl` (mod p only).

## 9. Recommendation

**Launch X51 as an Astra (Codex) structural lane, cores 0-3, on the transfer, then A, then C1** (brief:
`MISSION.md`). Price B, C2b, D and E without trying to close them. Stop as `MISSION.md` says.

What the brief changed against the question:
- **The transfer.** The question treated it as bookkeeping. It needs a map between the two cores, which the first
  test found (fitted) and the lane must prove. The map turns the answer to "is M93's g0-edge item covered?" into:
  yes except A, and its corners are M93's own corners.
- **B, D and E.** They are dropped as closure targets. B is x-infinity with one more divisor and a leading boundary
  one dimension larger. D is the s0-edge's corner and E has no scaling chart. Each belongs with its parent M93 item.
  Closing them at the g0 corner first would do the larger problem in a worse chart.
- **C2a added.** The h-corner with a bounded core but a pole through an h-pivot is open and not on I108's list.
- **A first.** It is the only open piece of M93's finite g0-edge unit. The first test already closed its mild-pole
  part with W2 a unit (in a weaker, still necessary form), and left exactly the I105 family's slice, so A is now a
  well-posed X48-type problem.
