# M159 review: the brief writer's first test (S3-2, the radial model)

Referee: Claude Opus 5.5, 7 Dec 2026, cores 4-7, 2 GB. I checked `BRIEF_NOTES.md` and `brief/` without relying on
the summary. Everything I ran is in `review/`.

**Independence.** My rows come from X88's lane engine `swarm/X88/raw.py`, through the X89 referee's second exporter
(`review/dump_rows.py`, 21 s). The brief writer used the X88 referee's `own.py`. The term counts match X89's rows,
and `swarm/X89/review/indep_rows.txt` already showed all 24 rows equal. The analysis code is my own
(`review/ref_check.py`, `flow_check.py`, `orbit_check.py`, `control.py`):
- The radial depth comes from the z-order in X89 `proof.md` §1, d_i + nu_i + 2 - pos - vel, not from `own.TABLE_B`.
- The mod-p runs use two other primes, 10^9+7 and 998244353, my own random points, and a general position
  (t0, c0, d0) rather than t = 1.

Every run takes a few seconds. Commands, from the repository root, with `<d>` a scratch directory:

```
swarm/sw run M159 swarm/M159/review/dump_rows.py <d>
swarm/sw run M159 swarm/M159/review/ref_check.py <d> A
swarm/sw run M159 swarm/M159/review/ref_check.py <d> B 0      # and B 1
swarm/sw run M159 swarm/M159/review/flow_check.py <d> 0       # and 1
swarm/sw run M159 swarm/M159/review/orbit_check.py <d> 0      # and 1
swarm/sw run M159 swarm/M159/review/control.py <d>
```

Outputs: `ref_partA.txt`, `ref_partB_p0.txt`, `ref_partB_p1.txt`, `flow_p0.txt`, `flow_p1.txt`, `orbit.txt`,
`control.txt`.

## Verdicts

**1. S3's two observations on X89's 24 rows. ACCEPTED** (exact over Q; second exporter, own code; `ref_partA.txt`).
- Every term has depth >= 0 and the minimum is 0, so X89's state-degree bound is sharp in every row. Depth 0 is
  profile-free and depth 1 is empty.
- First depths: hF, omG: 2; omF: 3; lGG: 4; hFF, lFG: 5; lFF, mGGG: 6; mFGG: 7; hFFF, mFFG: 8; mFFF: 9; hFFFF: 11.
- The velocity-top (h^0) layer contains no constant other than omF. After omF = 4 + 16tcdG it equals exactly
  t^nu c d f(a,u,v,eta,G). This is the stronger form of X88/M148 (K3) and contains both of the brief writer's checks:
  - the G^j part is divisible by a^(2j);
  - the G^0 part is the depth-0 part.
- Scope: the 24 rows at all profiles, delta = 1. Not checked by me or by the brief writer:
  - S3's claim for D_u, D_v, D_eta;
  - the formula "depth = dilation weight + 3 x jet weight" (only its table of values was checked).

**2. The first test fails: the profile terms are not absorbed by the state limit's four-jet ideal at p_u, p_v.
ACCEPTED as a statement at the generic position and generic profile (also at the zero profile).**
(`ref_partB_p0.txt`, `ref_partB_p1.txt`.)
- **Reproduced at two primes, both centres:**
  - dims 17, 10, 16, 17 for the full rows and for the state limit I0;
  - the monomials in I0 + m^5 are exactly (h^3, h^2 m, h m^3) + m^5;
  - P+ is not in I0 + m^5 in 24/24 rows;
  - adding a single h-layer of P+ to the state limit gives 16,10,15,16 (layer 0), 15,10,15,15 (layer 1),
    16,10,16,16 (layer 2) and 17,10,16,17 (layer 3);
  - the depth-truncation tables (depth 3 alone or depth 6 alone drop the dims; depths <= 6 together restore them)
    agree at the random, zero and omega_F = 4 profiles.
- **Why the non-membership is more than CLAIM.**
  - A mod-p rank at one F_p point is a lower bound for the generic rank over Q(C, D, profiles), given p-integral
    coefficients. Here: rank of the multiples of I0 plus P+_i is >= 54.
  - The generic rank of I0's multiples is exactly 53. It is >= 53 at the same point, and <= 53 because X89 (ACCEPTED)
    gives dims 17 at the generic position and I0 is its radial limit.
  - So P+_i is not in I0 + m^5 over Q(C, D, profiles). Hence I + m^5 is not I0 + m^5.
  - The drops of the truncated families (dims <= 15) are certified the same way.
  - The exact values (15, 10, 14, 15 and so on) and the monomial ideal are rank equalities: CLAIM (two primes).
- **The depth >= 7 statement can be made exact.** It does not need the brief writer's mod-p absorption test
  (`flow_p0.txt`, first lines). Every term of depth >= 7 and local degree <= 4 has its local monomial in
  (h^3, h^2 m, h m^3): 4059 terms at each centre, 0 outside. This is a statement about exponents, so it holds at
  every profile and position. Depths >= 7 are therefore invisible whenever (h^3, h^2 m, h m^3) is contained in
  I0 + m^5 (CLAIM, two primes). This is the one place where "a degree argument alone" works.
- **What this establishes:** the absorption route. The four-jet ideal at p_u, p_v equals the state limit's only if
  P+ is in I0 + m^5, and that fails. A layer-by-layer filtration argument also fails, because the intermediate
  truncations change the dims.
- **What it does not establish:** that the jet algebra changes, or that no other argument works. See verdict 3.

**3. "The jet ideal moves with the profile and only its colength stays fixed"; the invariance is a "cancellation
between radial depths 3 and 6"; a hand proof needs "a profile-dependent normal form about as large as the
elimination". Rejected as stated.** The first half is true (verdict 2). "Only its colength" and the conclusion are
contradicted by the following.

- **(a) The m-adic Hilbert functions agree.** dim R/(I + m^j), j = 1..5, is [1, 4, 8, 12, 17] for the full system and
  for I0, at both centres, three profiles and two primes. These are isomorphism invariants.

- **(b) First-order triviality.** Take the depth-k layer P_k, for k = 2, 3, 4, 5. Is there one vector field xi in
  m*Der with xi(h) in (h) such that P_k,i - xi(P0_i) lies in I0 + m^5 for all 24 rows i? Yes, for each of these k.
  - The tangent space of the contact orbit has rank 25 inside the 408-dimensional space (24 rows x 17).
  - The depth-6 layer alone is not first-order trivial, and neither is P+ taken as a single first-order term.
  - Negative control (`control.txt`): random coefficients on the same supports are not first-order trivial, and they
    change the dims (to 7 or 14). So the test discriminates.

- **(c) A coordinate flow through order z^6** (`flow_p0.txt`, `flow_p1.txt`).
  - Write F(z) = sum_k z^k P_k (the radial family; z = 1 is the actual system at the position).
  - Order by order, h-preserving fields psi_2, ..., psi_6 exist such that every z^k coefficient, k <= 6, of
    F_i(x + psi(z)) lies in I0 + m^5. This holds at the random and zero profiles, at p_u and p_v, at two primes.
  - Each psi_k is a particular solution of 16-23 terms, not minimized.
  - Orders >= 7 were not continued: the depth >= 7 layers are absorbed by support, but the composite terms were not
    checked.
  - At the zero profile the order-6 equation is P_6 + psi_3.grad P_3 + (1/2) D^2 P_0[psi_3, psi_3] = -psi_6.grad P_0
    mod I0 + m^5. So **the depth-3/depth-6 "cancellation" is the second-order Taylor term of the coordinate flow that
    the depth-3 layer generates.** It is not an accidental identity among eight constants.

- **(d) One orbit** (`orbit.txt`).
  - The orbit dimension under h-preserving automorphisms of C[a,s,eta,h]/m^5 fixing the point is 25, both at I0 and
    at I(1). This holds at the random, zero and omega_F = 4 profiles, both centres, both primes.
  - The radial velocity d/dz I(z) is tangent to the orbit.
  - Then the curve z -> I(z) + m^5 lies in one orbit for generic z. I0 lies in its closure and has the same orbit
    dimension, so I0 is in that orbit. (The boundary of an orbit consists of orbits of smaller dimension; flatness
    holds because the dims are constant.)
  - Caveat: tangency alone does not discriminate. It also holds for the random controls, whose orbits have dimension
    8 and 19. The argument rests on the equal orbit dimensions together with tangency, and on (c), which is a direct
    witness.

- **Corrected statement (CLAIM: mod two primes, random points, generic position, random, zero and omega_F = 4
  profiles).** At p_u and p_v the four-jet ideal of X89's 24 rows is carried to the state limit's four-jet ideal by
  an automorphism of C[[a,s,eta,h]]/m^5 that fixes the point and preserves (h). In particular the dims of
  R/(I + h^k + m^5) agree as a consequence, not by coincidence.
  - The profile enters the four-jets at p_u, p_v only through a change of coordinates.
  - It does not follow that a short hand proof exists. Uniformly in the 13 profiles, one would have to write the
    automorphism down, or prove the orbit-dimension equality symbolically. Neither has been done or sized. X89's
    echelon has only 35 columns, so "shrink" is not obviously served.
  - The brief writer's sentence "a profile-dependent normal form about as large as the elimination" was not measured.
    It is a guess.

**4. The dictionary. ACCEPTED as readings; none is new beyond the slope reading.**
- Newton slopes at q: depth(g) = 3 and depth(k) = min(depth lFG, depth omF + depth omG) = 5 (exact, verdict 1). On
  X89's faces, P(H^4/k) at weights (z,h) = (4,5) and P(H^2, g) at weights (2,3) mean h^4 ~ k z^5 and h^2 ~ g z^3. So
  5/4 = depth(k)/4 and 3/2 = depth(g)/2. This is a consistent reading of the face weights. It does not explain why
  the faces depend only on k, resp. g (X89 open question 2 stays open).
- M148's Y = 4G/3 is X89's U. Already stated in M148 `BRIEF.md` (K3): Y = (4/3)G = (omega_F - 4)/(12tcd).
- The same boundary pair:
  - M148's isolated directions are (U1, V1, E1) = (Y, 0, Y/2) and (0, Y, -Y/2), with U1 = u/a.
  - X89's boundary at a = 1 (§4) is v = U - x, eta = x - U/2, x^2 = Ux, x = u, so (u,v,eta) = (0, U, -U/2) or
    (U, 0, U/2).
  - These are the same two points, and they collide at q iff G = 0, i.e. g = 0 at a generic position.
- M148's a = 0 types (0:0:1), (0:1:0), (0:1:-1) (M148 REVIEW l. 127) are p_v, p_u and the crossing of the conics
  eta = us and eta = -vs. Correct.
- "G is the separation of the two boundary points": it is so up to the factor 4/3. This restates [beca9ab9].
- "G is not a shear" (`shear.txt`): true, but the brief writer's test (only eta -> eta - lam G a^2) is weaker than the
  fact. The reason is one line: for G != 0 the boundary at a != 0 (ideal (3) of M148 K3) is two reduced points, and
  for G = 0 it is one double point. These schemes are not isomorphic, so no G-dependent change of coordinates removes
  G.

**5. Observation (C): X89's finite family excludes non-dominant threefolds whose position surface reaches t = infinity
in a good direction. Accepted in outline** (the argument is correct; it is not written as a proof).
- **The argument.**
  - S is invariant, so the 24 rows (orders 0-2, charged derivatives) vanish on S.
  - An affine point of S over a point b of B lies in V(I : h), which lies in Z = V(J), because J is contained in
    I : h.
  - The formal branch of the closure of B at (z = 0, C0, D0) maps into Spec A, A = C[[C - C0, D - D0, z]]. Its generic
    point has z != 0 and dominates B, so the fibre of S there is still a curve.
  - Z is finite over A (X89 §2, stated at C, D variable), so it has finite fibres. Contradiction.
- **Scope and points to add.**
  - **B a surface is the only case.** By [bd5c8b3e] (I), dim S <= 2 dim B. A threefold whose image is a curve or a
    point would have dim S <= 2 < 3, so it cannot occur, and the omission of such B is justified.
  - **Good directions.** The good directions form a non-empty Zariski-open set of (C0, D0) in (C*)^2: they contain
    (3,5) and (2,3), and fibre dimension is semicontinuous in the projective family at z = 0. The set is
    profile-independent, because the corrected closed fibre is profile-free.
  - **Monomial top part.** B reaches t = infinity in a direction (1 : C0 : D0) with C0 D0 != 0 iff the top form of
    B's equation in the (1,1,1) grading is not a monomial. In that case its directions at infinity form a curve in
    the torus of the plane at infinity. That curve contains a good direction unless it is a component of the bad
    locus. So the brief writer's residual ("monomial top part, or directions in the bad locus") is right.
  - **What it adds.** Dominance [5d4db2d5] is already ACCEPTED twice (X78, M148). (C) is at most the start of a third
    proof, and its residual contains the hard cases (cd ~ t^k, k != 2), as the brief writer says.

**6. Incidental.**
- The Hilbert function (1, 3, 3) of hT_6 (`hmodule.txt`): CLAIM, not rechecked. It is consistent with (a): the full
  and state-limit four-jets have the same m-adic Hilbert function.

## Errors and overstatements

- `BRIEF_NOTES.md` §First test, item 2, first bullet: "In every row, P+ has local order 1".
  - False for rows 15-17 (H22, all three orders): there it is 2 (`ref_partB_p0.txt`).
  - In the same sentence h*a, h*s, h*eta are listed as "order 1"; they have order 2.
- Item 2, last bullet: "Each h-layer of P+ added alone changes the dims". Layers 0, 1, 2 do; layer 3 does not
  (17, 10, 16, 17).
- Item 2, third bullet: "the four-jet ideal moves with the profile, and only its colength stays fixed". The second
  half is wrong in substance. The Hilbert functions agree, and (CLAIM) the two ideals lie in one orbit of
  h-preserving coordinate changes (verdict 3).
- Item 3 and "Likely failure point": the invariance is "a non-linear cancellation among depths 2-6" involving "eight
  constants".
  - It is the Taylor expansion of a coordinate flow (verdict 3c). The depth-6 layer is fixed by the depth-3 layer up
    to the tangent space of the orbit.
  - "omega_F enters non-linearly: its first order breaks the jet and its second order repairs it" describes the
    truncation, not the system.
- "Likely failure point": "a hand proof would need a profile-dependent normal form about as large as the elimination
  it replaces". Not measured; heuristic at best.
- "Likely failure point": "The hope 'the threefold half = a profile-free model plus g and k' is false at the level of
  the local algebras at p_u, p_v". Contradicted (CLAIM): through the four-jet, the local algebras at p_u, p_v with
  their h-filtration are profile-free up to isomorphism.
- "Part 1 is exact ... the rest is ... CLAIM-level". Too modest for the non-memberships and the dimension drops: these
  are rank lower bounds and so generic statements (verdict 2).

## Relation to the graph

- Verdicts 1 and 4 restate or confirm accepted facts: [beca9ab9], M148 (K3), X89 §4-5. Nothing to add beyond S3's
  observation 1, if the graph merge wants it as evidence on [866bc8b6] or on S3's strategy:

  > [exact | ACCEPTED] (M159 brief writer, M159 REVIEW verdict 1). In X89's radial grading the 24 rows of
  > [866bc8b6] have depth >= 0 with depth 0 profile-free and depth 1 empty. The constants first appear at depths
  > hF, omG 2; omF 3; lGG 4; hFF, lFG 5; lFF, mGGG 6; mFGG 7; hFFF, mFFG 8; mFFF 9; hFFFF 11. The velocity-top layer
  > is t^nu c d f(a,u,v,eta,G) with G = (omega_F - 4)/(16tcd) and a^(2j) dividing the G^j part. Checked with two
  > exporters (X88 raw.py, X88 referee own.py) and independent code; all profiles; delta = 1.

- Verdicts 2 and 3 are new, but they concern a method, not a fact of the equilibrium problem. Proposed open
  fact, or evidence on X89 open question 1:

  > [CLAIM] (M159 REVIEW verdicts 2-3). At the conic branch points p_u, p_v, the four-jet ideal I + m^5 of X89's 24
  > rows at the generic position is not the state limit's I0 + m^5 (generic profile; rank lower bound, effectively
  > exact). It is carried to I0 + m^5 by an automorphism of C[[a,s,eta,h]]/m^5 that fixes the point and preserves
  > (h). Evidence, mod two primes at random points, random, zero and omega_F = 4 profiles: equal orbit dimensions
  > (25), tangency, and an explicit order-by-order coordinate flow through z^6. Terms of radial depth >= 7 have
  > local monomials in (h^3, h^2 m, h m^3) (exact, all profiles).

- Verdict 5: a remark under [5d4db2d5]. It is not a new proof.

## What it answers

- The first test answers S3's question as posed: no degree argument alone gives the profile-free four-jet lengths,
  with one exception, the depths >= 7, which go by support.
- **The negative result closes only the absorption route, not the "explain" programme at p_u, p_v.** The mechanism is
  equisingularity rather than degree: the radial deformation of the four-jet is (CLAIM) trivial by h-preserving
  coordinate changes. This is a satisfying answer to the "why" of X89 open question 1, at the claim level.
- For "shrink", it is not yet an advantage. A proof along these lines needs, uniformly in 13 profiles, either an
  explicit automorphism or a symbolic orbit-dimension equality. Both are untested in size, and X89's echelon is
  small (35 columns).
- **Premise.** S3's first test asked the right first question. The brief writer was right not to launch S3-2
  unchanged. The recommendation should change, though: the route is not dead, and its natural form is a coordinate
  flow.

## Tools and techniques

- **Contact-orbit tests for jet ideals.**
  - First-order triviality: is (P_k,i)_i in {(xi(P0_i))_i} + I0 + m^5?
  - An order-by-order Taylor flow, using the z-independence of I0, so that ideal equality is checked coefficient by
    coefficient.
  - The orbit-dimension plus tangency argument.
  - They run in seconds mod p (`review/ref_check.py`, `flow_check.py`, `orbit_check.py`). They apply wherever the
    project compares a degenerate limit with the generic member at a fixed point: q, the t = 0 cones, M160's
    fewer-row jets. They come with a negative control.
- **Rank lower bounds at one F_p point** certify generic non-membership and drops of dimension. Several "mod p,
  CLAIM-level" negative statements in the project are in fact effectively exact.

## Important

- No accepted fact is affected.
- The brief writer's stated reason for not launching S3-2 ("profile-freeness only by a non-linear cancellation; a hand
  proof needs a normal form as large as the elimination") is not supported. The cancellation is the second-order
  term of a coordinate flow (CLAIM).
- The orchestrator should not record "the radial model fails at p_u, p_v" as a finding. The correct finding is: the
  absorption route fails, and the profile acts on the four-jets at p_u, p_v by an h-preserving coordinate change
  (CLAIM).

## Next steps

1. **A small test before any lane (about 1 h, Opus).** Compute the first-order fields psi_2 (constants hF, omG) and
   psi_3 (omF and delta) symbolically over Q(C, D, profiles).
   - Normalize them modulo the stabilizer, e.g. by a fixed complement of the 25-dimensional image.
   - Check whether they are simple, for example a shift of eta by a multiple of h, or a reparametrization of the conic
     branch.
   - If psi_2 and psi_3 are short and recognizable, an "explain" text for X89 open question 1 is in reach: the
     profile terms at p_u, p_v are an infinitesimal coordinate change, so the jets are those of the state limit. In
     that case run S3-2, restricted to p_u, p_v, q, as a write-up lane.
   - If they are not, the route still explains, but it does not shrink. Fold the readings into X89-a, as the brief
     writer proposes.
2. **The same orbit test at q** (X89 open question 2). Is the local algebra at q, through the relevant jet, a
   coordinate change of a model depending only on g and k? A first-order triviality test of the depth layers modulo
   the g- and k-directions would answer it in minutes.
3. Observation (C): keep it as a remark; no lane. Dominance is already proved twice.
4. The brief writer's alternatives A (X89-a with M160) and B (M148-a's conceptual part) stand. A should include the
   corrected reading of verdict 3, not the "cancellation" reading.

## Addendum 2026-12-07: the brief writer's follow-ups (Next steps 1-2)

This addendum checks the rewritten `BRIEF_NOTES.md` (commit c4904c3) and the scripts behind it: `brief/fields.py`,
`natural_fields.py`, `flow_q.py`, `q_split.py`. My new scripts and logs are in `review/`:
- `sparse_fields.py`, with outputs `sparse_v.txt` and `sparse_u.txt` (80 s per centre);
- `hF_shift.py`, with output `hF_shift.txt` (seconds).

Both use my raw.py rows, my own code, general positions and mod-p arithmetic.

**A1. Depths 2 and 3 are first-order coordinate changes, exactly over Q at (1,3,5), (1,2,3), (2,3,7), at p_u and
p_v. ACCEPTED at those points.**
- I reran `fields.py <own.py rows> u` in 6 s. All 24 layer/order cases are trivial, as in the committed output.
- The rref is over Q, so these are exact statements at those points.
- The generic statement remains CLAIM, but it is now supported by two independent routes: exact at three rational
  points (the brief writer's code), and mod p at general positions (verdict 3, my code).

**A2. h_F's field is a single position-free term: -(1/2) h^2 d_eta at p_v and +(1/2) h^2 d_eta at p_u. ACCEPTED as
CLAIM-level evidence for the generic statement.**
- The brief writer's check is exact at three rational positions.
- My independent check (`hF_shift.txt`) holds at six general positions, two primes, my rows. In all 24 rows,
  P2^{hF} - (eps/2) h^2 d_eta P0 lies in I0 + m^5 with eps = +1 at p_v and -1 at p_u. The opposite sign fails.
- The representative is not unique. The same class is carried by a single h^2 d_a, h^2 d_s or h^2 d_h. The h^2 d_h
  coefficient depends on the position: 2/45, 2/29, 1/27 in the brief writer's second ordering.
- "Position-free" is a property of the eta-representative. Read so, the statement is right: in affine terms the eta
  coordinate at the two branch points is shifted by -+h_F/2.

**A3. "The omega_G and omega_F fields are not short". Downgraded: CLAIM for "no short monomial form in the chart
coordinates", unproved beyond that.**
- **The brief writer's evidence shows little.** Its normal form is the expansion of the class in a fixed basis of the
  25-dimensional quotient (the 25 earliest independent fields).
  - A generic class has about 25 terms in any such basis, whatever its nature. So 22-25 terms says nothing.
  - The 15-25 digit coefficients are values at a point of rational functions of (C, D), normalized by pivots. They
    say little about the degree of those functions.
  - The 14 natural fields test is a genuine but narrow negative.
- **What I checked instead** (`sparse_fields.py`): the minimum number of monomial fields (m d_j, deg m <= 4,
  h-preserving; 146 have a nonzero image) whose images span the class. The search is exhaustive up to 4 fields and
  passed a self-test on random 2-, 3- and 4-field classes.
- **Result, at both centres:**
  - h_F needs 1 field.
  - omega_G, the g-part of depth 3, and the depth-3 layer at omega_F = 4 each need at least 5.
  - None of them is in the span of the position derivatives d_t P0, d_c P0, d_d P0, which lie in the orbit tangent.
    So "omega_G acts as a shift of position" is excluded.
- **Scope.**
  - "Not short" is now established for monomial fields in the chart coordinates (a, s, eta, h), up to 4 terms,
    mod p at a random point (CLAIM).
  - It does not exclude a short form in other coordinates, for example ones adapted to the conic through the branch
    point.
  - It does not exclude a natural non-monomial field, for example one induced by the velocity-leading part of D or
    by the derivative of the state limit in the dilation. That would be the expected source if one exists.
- **The brief notes' formulation should say:** "no representative with <= 4 monomial fields in the chart
  coordinates; no natural field found". The current wording, "the others are not short", should not be used.

**A4. q: the reading is right.**
- **The data agree with X89, which is exact:**
  - the state-limit five-jet at q has dims [9, 2, 4, 6];
  - the actual rows at g = k = 0 have [3, 2, 3, 3], i.e. X89 §6's local algebra K[x,h]/(x,h)^2, of lengths 3, 2, 3;
  - for g != 0 the point q is not on V(I), because the two boundary points (U,0), (0,U) separate ([beca9ab9]).
- **What follows:**
  - The family at q is non-flat: its length drops from 7 to 0 or 1, as in X89 §5.
  - A point-fixing (or point-moving) flow from the state limit must obstruct somewhere. The obstructions at z^2 (by
    h_F alone, by omega_G alone) are forced, so they carry no information about open question 2.
  - `flow_q.py` compares with the state limit, not with a (g,k)-model, so "relative flow" in the notes is a misnomer.
- The brief writer's conclusion is right: this does not decide open question 2. That needs a comparison relative to
  a model with the same (g, k).
- A more natural form of that comparison: contact equivalence of the scalar pair (F, D_*) in (z, h) from X89 §4-5,
  over the (g, k)-family. Its Newton faces are what open question 2 asks about.

**A5. Does "fold into X89-a, no S3-2 lane" stand? Yes.**
- At p_u, p_v the explanation is one sentence plus a CLAIM. The profile acts on the four-jets by an h-preserving
  coordinate flow. h_F acts by the eta-shift -+h_F/2. Depths >= 7 go by degree.
- Shrinking is not served. No short form is known for the omega_G and omega_F fields, and X89's echelon is small.
- At q the method does not apply.
- **Conditions for X89-a:**
  - the flow statement and the h_F shift are labelled CLAIM;
  - A3 is worded as above;
  - the two research questions stay as stated: the omega_G and omega_F fields, possibly induced by D's
    velocity-leading part; a (g,k)-relative comparison at q, best done on the scalar pair (F, D_*).
