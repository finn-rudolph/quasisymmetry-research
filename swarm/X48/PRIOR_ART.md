Last updated 2026-11-27 08:55 by the prior-art checker of X48 (Claude Opus 5.5)

# X48 prior art: the two residual strata of the g0-edge at 65521 (R11 I105, I104)

The question (the orchestrator and the user, 27 Nov): are X45's proposed next steps for I105 (kappa_6 = W2 = 0) and
I104 (the single e5_1 pole) sound and sufficient at 65521? What do they cover and leave? What is the structure? Is
there an identity or valuation argument instead of a big computation? One lane or two?

Evidence words as in `rules/COMMON.md`. Nothing here is refereed. Scripts and logs: `prior/` (below).

## 0. The answer in brief

**Both steps as posed are walled, by the first tests.** Each has a sound replacement that is small and structural.

1. **I105: the first-order system is consistent, so it can never be `[1]`. The obstruction is at second order.**
   The test used the exact system S of X45's two-link coordinates (Sec. 2). At 3 (h, s) pairs, two primes and 2-3
   random points of the family F each:
   - V(S0) (the residue system, no cuts) is smooth along F with fibre dimension 3: rank J = 26 of 29.
   - The first-order system J y + S1 = 0 is solvable: rank [J | S1] = 26.
   - The second order is obstructed: rank 27.
   - At (3, 7), V(S0) with kappa_6 = W2 = 0 is exactly F: the residue lies in e3_3 = 0, e4_4 = h^3 s and
     U = V = T = P5 = 0 (each guard `[1]`).
   - On three random lines of F at (3, 7), the order-2 obstruction vanishes only where the chosen pivot block is
     singular.

   **Reading.** F is a thick boundary of order 2. In the slice through a generic point the special fibre is
   F_p[g]/(g^2).
   - The sound exclusion is M85's Proposition F with theta = g and k = 2:
     - (T1f) is the order-2 obstruction mod 65521, a unit at generic points;
     - (T2f) is p-regularity of the thick quotient. Here that means F lifts to Q, and the first-order
       deformation exists as an identity over Z_(p), not only mod p.
   - Without (T2f) a mod-p order-2 obstruction excludes nothing (Sec. 2.4).
   - **Structural content:**
     - F consists of native g = 0 stage-10 jets (U = V = 0) whose W has a zero of order >= 3 at the crossing.
       M34's (AX0_M) puts their obstruction at stage 3M + 4 = 13. So no stage-10 or stage-11 residue unit sees them.
     - They deform to first order into W(0) = 2g != 0, and not to second order.
2. **I104: X45's residue system (EC9 at g = 0, P5 = 0, h s kappa_6 != 0) is a curve over the (h, s) plane, not
   `[1]`.**
   - After eliminating e3_1 by the kappa_6 pivot of P5:
     - one EC9 row vanishes identically;
     - e4_2 drops out;
     - four equations in e3_2, e3_3, e4_4, h, s remain.
   - The system has 344 points on h = 3 and 710 on a generic line, against the `[1]` at (3, 7).
   - So the planned cluster solve would have returned a non-unit.
   - The residue system was incomplete. X45 kept only the slopes of F1..F4 and dropped their constant terms, which
     carry the pole amplitude Zbar = res(g e5_1).
   - Two consequences:
     - (a) **v(e5_1) > -v(g) is already excluded by WALLPK.** There Zbar = 0, and the residue is a point of R2's
       system with e5_1 = 0 (Sec. 3).
     - (b) The simple pole v(e5_1) = -v(g) needs the full residue system Sigma: the 14 complementary stage-9 rows
       and F1..F4, each c0 + Zbar c1' (+ Zbar Pibar on the three P5 rows), with Zbar != 0. By counting it has a margin
       of about one equation (heuristic).
3. **Recommendation: launch one Astra lane, structural, I105 first, then I104.**
   - Both are one order beyond the residue in the same exact system, with the same tools.
   - Proposition F (k = 2) is the established thick-boundary tool (M83, M85, M86; X47 uses it today on (AX0)(i)).
   - Generation and tests are seconds to minutes locally. No cluster job is foreseen.

## 1. Closest earlier attempts

- **X45** (`swarm/X45/`; REVIEW verdicts 3-9). The bounded-stratum lemma 00066630 and the residue units 1adf35ab.
  - R1 (kappa_6 in m) splits into KU and KP; both are `[1]` with W2 inverted.
  - At kappa_6 = W2 = 0 the projected systems vanish on e3_3 = 0, e4_4 = h^3 s (`r1_affine.txt`). At (3, 7) the
    unguarded systems are positive-dimensional (`r1_sample.txt`).
  - X45's price for this stratum: "a transverse lifting or closure test". The strict contractions (FIBRE) stopped at
    58 GB without a length.
  - R3 (single pole): X45 proved v(P5) >= v(g) by valuations (`strata.md` R3, referee verdict 9, accepted in
    outline). It computed the slopes (`slope.py`), and found the (3, 7) sample `[1]` (8e9eb1d2) and the plane
    unfinished (2cb5063a, 45 s).
  - What X45 did not do: any order beyond the residue on F; the constant terms of F1..F4 in R3.
- **M94, M97, M99** (68342c39, 0d44ccda, b5b9aa4b, 13108f34, 319e2825).
  - The shear chain k0, k1 and its U35 footprints, exact over Q since X45 (verdict 13).
  - The real ends: class 3 is the single-pole class (e5_1 ~ 1/g, e6_2 ~ 1/g^2, e7_1 ~ 1/g^3). One of 70 half-arcs
    ends there.
  - On class 3, F1..F4 tend to finite non-zero limits, and F5 has a simple pole (b5b9aa4b). Those limits are
    Sigma's constant terms c0 + Zbar c1' (Sec. 3). So the real arcs already show the information X45's test dropped.
- **M34** (17156c4e, f24e9594): (AX0_M), a zero of order M of W on the symmetry line, is decided at stage 3M + 4 (on
  slices). It explains I105's family (Sec. 2.3).
- **The thick-boundary framework.** M83's Corollary T and Lemma N; M85's Proposition F and Lemma G'' (theorem.md
  l. 29-110); M86's Theorem L (0ccb5a02). X47 is applying it right now to (AX0)(i) over Q: order-k (T1f) mod p plus
  (T2f) by p-regularity, through Koszul syzygies of a regular sequence (`swarm/X47/theorem.md`, "The finite g-edge"
  and the h-edge sections). K84 states the general route. X45 added the pointwise variant, which needs no (T2)
  where the boundary is reduced. I105 is the first place where X45's pointwise route meets a thick boundary.
- **Attempts ledger and IDEAS.** The (AX)(i) line in `knowledge/attempts.md` (X45); I98, I83, I99, I104 and I105 in
  `rounds/R11/IDEAS.md`. No other attempt at either stratum.

## 2. I105: the stratum kappa_6, W2 in m (bounded lows, h, s units, g in m)

### 2.1 The exact system (`prior/i105_first_order.py`)

In X45's coordinates (theorem.md, "The two-link coordinates"): the 14 low coordinates, b (the 12 short columns),
V = 30 g e7_1 + kappa_6 e6_2, U = g e6_2, and T (with g T = U P5). The equations are polynomial and integral at
65521, and equivalent to stage 9 plus F1..F5 on g != 0:
- 28 rows f(b) + U D + V [row (9,(4,0,1))], with D = (dk1 f - kappa_6 [LAST]) / g;
- F_i(b) + V B_i - U J_i / 30 for i <= 4;
- H(b) + V B5 - U J5 / 30 - beta T / 30;
- g T - U P5.

Write S = S0 + g S1 + O(g^2). The equivalence uses only E5(0,1,0) + 4 P3 = 4 g X (exact) and the stage-5 row.

### 2.2 What was measured (`prior/i105_first_order.txt`; exact mod p at random F_p points)

**The family.**
- At (3, 7), (11, -5) and (2741, 50133) mod 65521, and at (3, 7) mod 65519: S0 with the cuts e3_3, e4_4 - h^3 s,
  kappa_6, W2, U (or P5) eliminates 26 of 29 unknowns with constant pivots and leaves nothing.
- So F is a graph over (e8_3, e6_4, e7_0) at each (h, s): an affine 3-space. The branches U = 0 and P5 = 0 give the
  same F.
- Without the cuts (S0 with kappa_6 = W2 = 0 only, at (3, 7)): e3_3, e4_4 - h^3 s, U, P5, V and T each vanish on the
  whole set (guard `[1]` in 0 s each). The residue set of the stratum at (3, 7) is exactly F.

**The ranks.** At every tested point:
- rank J = 26, with J the Jacobian of S0, relative or with h, s columns;
- rank [J | S1] = 26, so the first order is consistent;
- the slice (h, s and the three free coordinates fixed, the 26 others as power series in g) is obstructed at
  order 2: rank 27.

This held at 3 (h, s) pairs x 2 branches x 2-3 points at 65521, and at (3, 7) at 65519.

**The order-2 obstruction along lines.**
- On three random lines of F at (3, 7): the eight non-pivot residuals times det(J_I)^3 are polynomials of degree
  20-21 (verified at 20 extra points).
- Their gcd has degree 10, and every factor of it divides det(J_I) (degree 6). That is an artefact of the pivot rows.
- So the genuine zero set Z2 of the order-2 obstruction misses a random line: codimension >= 2 in the fibre
  (CLAIM-level measurement).

### 2.3 Structure

**What F is.** On F, U = V = T = 0, so the residue is a native g = 0 jet: y = b, with no escape amplitude. It has
F1 = ... = F5 = 0 and W = W_x = W_xx = 0 at the crossing (W(0) = 2g, 15 W_x = kappa_6, W2). So F is the family of
native stage-10 jets with a zero of order >= 3 of W on the symmetry line, an (AX0_3)-type locus.
- Heuristic: M34 needs stage 13 for M = 3, so such jets survive stages 10-12. That is why every residue equation at
  stage 10 vanishes on F, and why the stage-11 nominal data (discarded in X45's passage to the M40 stage-10 witness)
  would not help at the residue either.

**What the measurement says about V(S) near F.**
- Its tangent space has a g-direction: the first-order deformation into W(0) = 2g != 0 exists.
- V(S) is not a family over g: the order-2 obstruction is nonzero. Mod p, g is nilpotent of order exactly 2 along F
  generically.
- So F is a thick (multiplicity 2) piece of the boundary g = 0. A residue unit can never see it, and the first-order
  `[1]` that I105 asked for cannot exist.
- Why the first order is free (a symmetry? the constant term of W?) is unexplained. An identity explaining it would
  also give the exact first-order statement that (T2f) needs.

### 2.4 The sound exclusion, and why the mod-p order-2 test alone is not enough

Take a point over O (place above 65521) with g = gamma in m \ 0, residue xbar in F, and set the slice through its own
(h, s, e8_3, e6_4, e7_0) in O.
- The 26 pivot equations give the other coordinates as power series in g over O (Hensel). The eight other
  equations become phi_j(g) in O[[g]] with phi_j(gamma) = 0.
- Mod m, phi_j = c_j g^2 + ..., with some c_j a unit (T1f at order 2).
- If phi_j(0) and phi_j'(0) are merely in m, phi_j has two roots in m and gamma may be one of them (Weierstrass).
  Mod-p data cannot exclude that.
- If phi_j(0) = phi_j'(0) = 0 exactly, then phi_j = g^2 . unit and gamma = 0, a contradiction. This holds when:
  - **F lifts:** V(S0) is smooth over Z_(p) along F, and the eight non-pivot equations vanish identically on the
    graph of the 26 over Q;
  - **the first-order deformation exists over Z_(p):** J y1 + S1 = 0 identically on F_Q, with p-unit denominators.

This is Proposition F with theta = g, k = 2: (T2f) is exactly these two identities, as p-regularity of the graded
pieces of I + (g^2).
- That the first-order consistency holds at random points mod 65521 and mod 65519 makes the identity over Q near
  certain. It is still a CLAIM.
- It needs a proof: symbolic over Q on the 3-parameter graph, or a structural reason. This is X45 D1's kind of
  identity, not a big computation.

### 2.5 What it covers and what it leaves

**Covers.** Every point of the stratum whose residue is a point of F where:
- the order-2 obstruction is nonzero mod 65521;
- J has rank 26;
- the chart's pivots are units.
One-prime CLAIM for (T1f); exact for (T2f) once proved.

**Leaves.**
- Z2 (codim >= 2 per fibre at (3, 7); possibly empty);
- the rank-drop locus of J on F (expected empty: a determinantal locus of codim about 9);
- the (h, s) where the chart's pivots vanish;
- F on the whole plane: the cover statement "residue in F" was shown at (3, 7) only and needs the plane. These are
  the same guard tests with h, s symbolic: X45's KU/KP inputs with guards e3_3, e4_4 - h^3 s, U, P5, V, T.

On Z2 the same step recurses at order 3. On X47's h-edge such cascades closed at orders 2-4.

## 3. I104: the single e5_1 pole (unit-h s EC9 chart, kappa_6 a unit)

### 3.1 X45's test is a curve (`prior/i104_line.py`, `prior/i104_line.txt`; exact mod 65521, msolve `-l 2`)

The test: EC9's five core rows at g = 0 and P5 = 0, guard h s kappa_6; then e3_1 = -P5|_(e3_1 = 0) / (16387 kappa_6).
- One EC9 row vanishes identically: kappa^k times that row lies in (P5) at g = 0.
- e4_2 no longer occurs.
- Results:
  - (3, 7): `[1]` (484d8241), as X45 found.
  - Line h = 3: 344 points with h s kappa_6 != 0 (a71b3ad3, 0.3 s).
  - Line h = 3 + 5t, s = 7 + 11t: 710 points (017b96ab, 1.8 s).
- So over the plane the system is a curve C in (e3_2, e3_3, e4_4, h, s), times a free e4_2 line. The (3, 7) unit is a
  generic point off C.
- The plane test proposed in I104 ("price on a line, then one exact cluster solve") would have answered with a basis,
  not `[1]`.

### 3.2 The full residue system

X45: (b, V, U) = B0 + z B1 with z = e5_1. Every remaining equation (14 stage-9 rows, F1..F4, H) is c0 + z c1 with c0,
c1 integral; v(e5_1) >= -v(g) on the bounded core.

**Case Zbar := res(g z) = 0** (this includes -v(g) < v(z) < 0):
- Every residue equation is c0(xbar) = 0. On the three P5 rows, z c1 = (g z)(P5/g) u + (g z) c1'' is in m.
- c0 is the equation at e5_1 = 0 with (b, V, U) = B0. So the residue is a point of R2's system (stage 9 and F1..F4
  at g = 0, P5 = 0, h s kappa_6 != 0), restricted to e5_1 = 0.
- WALLPK (1adf35ab, CLAIM) says that system is empty. **This sub-class is closed at 65521 with no new computation**
  (argument here; needs the referee).

**Case Zbar != 0** (v(e5_1) = -v(g) exactly):
- The residue equations are c0 + Zbar c1' = 0 on the 13 stage-9 rows and F1, F2, whose slope vanishes at g = 0 after
  the early-row eliminations (X45's e3_0, e4_3, e4_0 pivots -48s, 192s, 442368s^2), with c1' = c1/g.
- On (9,(0,4,1)), F3 and F4 (slopes a multiple of P5 or zero mod 65521, X45 `low_pole_identity.txt`) they are
  c0 + Zbar (u Pibar + c1''), with Pibar = res(P5/g).
- P5 = 0, and Zbar = res(N) / (-768 h^2 s^2) from EC9's e5_1 row.
- Counting (heuristic): the stage-9 part leaves the 2-dimensional set C x (e4_2). F1, F2 give two conditions; F3, F4
  give one more after Pibar. That is one more condition than unknowns, so `[1]` is expected with a margin of about
  one.
- The class-3 real ends (b5b9aa4b: F1..F4 finite and non-zero) are consistent with that.
- Needed: c1' to first order in g. That is the third link of the shear chain (e5_1 direction; U/z -> -kappa_6/30,
  g^2 t/z -> kappa_6^2/900, X45 `slope_proof.txt`), i.e. M_S^(-1) to first order in g.
  - Either a Bareiss elimination truncated mod g^2 (at fixed (h, s) mod p first);
  - or 15 x 15 bordered minors over det M_S, whose g^0 part is a unit constant times h^3 s^3.
- An identity for the third link's first-order footprints, in the style of U35, could shrink Sigma further.

### 3.3 Covers and leaves

**Covers.** The single e5_1 pole with kappa_6, h, s units. **Leaves.**
- core poles (charts, as X45 priced);
- kappa_6 in m with a pole (X45: U/z loses its unit there);
- the corners and parameter infinity.

## 4. Expected failure modes

- **I105.** (T2f) could fail over Z_(p) (identities only mod p). That is unlikely after two primes, but the proof is
  the lane's first deliverable. Z2 or the pivot loci could cascade, as X47's walls 1/24 and 1/32 did; they needed
  orders 2-4. The chart may need changing at special (h, s). The cover statement on the plane may show further
  components of V(S0) with kappa_6 = W2 = 0 at special (h, s).
- **I104.** The margin of Sigma is thin, so a non-unit is possible. That would leave finitely many curves for an
  order-2 step. Building c1' symbolically may be heavy over Q: do it mod p at fixed (h, s) first, then on the plane.

## 5. Cheapest decisive first tests (run; at most 15 minutes of computation in all, cores 0-3)

| Test | Result | File |
|---|---|---|
| I104 at (3, 7), line h = 3, generic line | `[1]`; 344 points; 710 points: a curve, not `[1]` | `prior/i104_line.txt` |
| I105 rank test, 3 (h, s), 65521; (3, 7), 65519 | F smooth (rank 26 of 29, dim 3); order 1 consistent; order 2 obstructed | `prior/i105_first_order.txt` |
| I105 cover at (3, 7) | kappa_6 = W2 = 0 forces e3_3 = 0, e4_4 = h^3 s, U = V = T = P5 = 0 | same |
| I105 obstruction on 3 lines | zero set inside the pivot artefact: Z2 codim >= 2 per fibre | same |

The exact system S is cached in `scratch/i105_S.pkl` (sha256 1c4756ff..., regenerable from X45's `rowsQ.pkl` by the
script).

## 6. Required reading

- `rules/LANE.md` ("Cluster requests"), `rules/COMMON.md`.
- X45: `theorem.md` (all), `strata.md` (R1, R3), `REVIEW.md` (verdicts 3-9, Errors 3), the scripts `audit.py`,
  `wall.py`, `double.py`, `slope.py`, `core_low.py`, `low_pole_plane.py`, `wzero.py`, `r1_affine.py`.
- Facts: 00066630, 1adf35ab, 98b7cf3a, 13108f34, 68342c39, 0d44ccda, b5b9aa4b, 17156c4e (and M34
  `swarm/M34/theorem.md` Sec. 5), 0ff527cf; `swarm/sw facts render --topic` for the g0-edge facts.
- Proposition F and Lemma G'': `swarm/M85/theorem.md` l. 1-110. X47's applications: `swarm/X47/theorem.md`, the
  sections "The finite g-edge", "Follow-up on the strict finite h-edge", "Exact order-four flatness closes the
  simple-root h chart". Read X47 only; X47 is running, and its files are not to be edited.
- K84, K45 (`knowledge/INDEX.md` and `methods.md`); `knowledge/attempts.md`, the (AX)(i) entries for X45 and M93.
- This check: `prior/i105_first_order.py` and `.txt`, `prior/i104_line.py` and `.txt`.

## 7. Recommendation

**Launch one lane (Astra/Codex, structural, cores 0-3), I105 first, then I104.**
- Both are "one order past the residue" in the same exact system, with the same tools. Splitting would duplicate
  the infrastructure.
- I105 is the last piece of X45's bounded stratum (h, s units). Closing it makes the bounded-low part of the g0-edge
  complete at 65521 up to named loci.
- I104 closes one of the pole classes; core poles stay open either way.
- Neither closes the g0-edge. The core poles, the h-corner's exceptional loci, s in m and parameter infinity remain
  (X45 `result.md` D2).

**Changed against the question.**
- (1) I105's "a `[1]` of the first-order system" is replaced by Proposition F at k = 2: the order-2 obstruction mod p
  as (T1f), and the exact first-order identity and F's lift as (T2f). The residues of kappa_6/g and of the next W
  coefficient need not be separate unknowns: they are components of the first-order vector y1 in S.
- (2) I104's "`[1]` of EC9 + P5" is replaced by:
  - the WALLPK reduction for Zbar = 0;
  - Sigma for the simple pole.
- (3) The order is set: I105 before I104.

**Odds (heuristic).**
- I105, generic part (T1f mod 65521 symbolic on F; T2f exact): about 75%, about a day.
- I105 with every exceptional locus closed: about 35%.
- I104 (Sigma `[1]` or reduced to finitely many curves): about 55%.
- Price: local computation; at most one or two cluster requests of tens of GB, if the symbolic two-parameter forms
  exceed the workstation.
