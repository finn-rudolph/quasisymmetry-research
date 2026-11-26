Last updated 2026-11-26 08:41 by the prior-art checker of M96 (Claude Opus 5.5)

# M96 prior art: why the stage-10 set of (AX)(i) is empty (ledger U2 with U5)

The question is the orchestrator's (the user's wish of 26 Nov for conceptual understanding of (AX)(i)): ledger U2 and
U5 of `rounds/R11/IDEAS.md`. It asks why stage 9 fails on exceptional sets and stage 10 repairs them, and why the
stage-10 set is empty rather than small. Candidate explanations it names: an identity among the stage-10 functions,
a weight argument, a symmetry, or a near-axis reason. Evidence words as in `rules/COMMON.md`. Nothing here is
refereed. The first test's script and logs are in `swarm/M96/prior/`.

## Closest earlier attempts (by substance)

Every candidate explanation has been tried at least once. Grouped by kind:

1. **The count: why stage 10 decides.**
   - M64 (`result.md` Sec. 6). Levels 1 and 3 of the line system determine the four line functions and leave five
     free low unknowns. Stage 9 adds the five level-5 equations (a finite cover, 536 sheets). Stage 10 adds their
     five first derivatives along the line: expected dimension 3 - 5 = -2. Tested on four strata. Heuristic as a
     whole (`swarm/M64/REVIEW.md` verdict 11).
   - Stopped at: it says which stage has excess, not why that stage is empty. The equality 5 = 5 (and 6 = 6 in the
     odd sector) is unexplained (U12, merged into U2).
   - S1 (`result.md` Sec. 3.1) reads the count as Garren-Boozer's third-order overdetermination seen at one point
     (same slope; the offset is not derived; heuristic). This explains why the deciding stage is high, not the
     emptiness.
2. **A geometric mechanism.** This exists, and is the main prior art.
   - M32's (TR_9); M40 Theorems 2-3 and the "One mechanism" paragraph (`swarm/M40/theorem.md` Sec. 2-3).
     - Moving the crossing along the axis gives the odd 2-jet invariants a velocity v(y) whose components add up to
       g s (Lemma 1).
     - At an invariant jet where the stage-9 scheme has no odd tangent vector (Pi(y) = 0), no stage-10 jet exists
       when g s != 0.
   - M63 makes the whole of stage 10 the re-centring condition M(y) xi(y) = 0 (d23b8cb5; proved, ACCEPTED).
   - M65 (`result.md` Sec. 4.4, idea N1) reads (i) as "four collinearity conditions on the surface
     H = {det M = 0}" (1 + 4 = 5). This is a hand count, "not checked on the model".
   - M66 (`result.md` Sec. 5.2, Sec. 6 item 6) shows numerically, at real points, that the non-invariant stage-9
     jets Y' are the Z/2 pitchfork branch of the invariant family along H. The axis of a hypothetical solution would
     leave the symmetric jets along that branch.
   - S1 gives the physical reading of v and E_T.
   - Where the mechanism stops: on the container E_T = {v in Pi}, a curve of high degree (more than 1e4 points over
     h = 1, M79, 902f1626). There three conditions remain.
   - What the data show on E_T: nothing structural.
     - Single further rows vanish at isolated points of E_T(R) (M65 Sec. 4.5).
     - All five rows are non-zero at the two F_p-points of E_T (M73) and at 1464 certified real points (M81,
       b439afee).
3. **An identity.** Closed in every form tried.
   - No single row is a unit; the frozen tower, closure off the crossing and the odd block one stage up give no
     identity (K71; M63, X39, X40, M66, M74).
   - Certificates have supports of 844-1206 columns and denominators of degree about 1600 (X38, M69), so there is
     no small identity (`rounds/R10/STRATEGY_i.md` Sec. 3).
   - M65's N4 (a Hermitian identity in the flux frame) could only act over R. The emptiness holds over C (generic
     validity) and over F_p (censuses).
4. **A weight argument.** Closed.
   - M42: weights {1..5}^5, BKK and syzygies left the orbit O* (K41 removed).
   - STRATEGY_i Sec. 9 T1: for the best of 991 weightings, the top forms of all 19 CORE10 rows vanish on a set of
     dimension 2 (checked, CLAIM).
   - M64 Sec. 5: with k0 = 1 fixed, no weighting makes even the top-level problem homogeneous.
   - K70's Kummer substitution is a device for F4 (weights by x -> x^w), not a structure of the equations.
5. **A symmetry.** Closed.
   - M64 Sec. 5: no group action and no parameter reduction; the dependent direction is not a symmetry.
   - The mirror (K55) is already used.
   - M23's first-order involution is not a symmetry of the escape locus (S1, `involution_planes.txt`).
   - The stage-9 cover has monodromy S_536 (M68, 13abce5a): nothing splits.
6. **U5.**
   - M41: an F_p^3 census of the whole stage-10 system at 11 primes found no hit (ca81d136).
   - M67: the quadruple F1..F4 at 21 primes found no hit (09dced9c). Its controls behave exactly as the count
     predicts: pairs on curves, triples at isolated points seen at a third of the primes (`swarm/M67/REVIEW.md`
     verdicts 5-6).
   - M65 Sec. 6 item 5: E_10(R) is "empty by count", not forced by a sign.
7. **Literature.** Garren-Boozer and Landreman-Sengupta: third order is overdetermined (`reports/guide.tex` l. 423-435;
   `refs/near_axis_quasisymmetry.tex` l. 111, 271-283; the third-order count itself is not in `refs/`). P2's near-axis
   balance is +1, -1, -4, -8 at orders 2-5. Rodriguez-Sengupta-Bhattacharjee (arXiv:2110.13703, abstract only, S1
   Sec. 3.2) show weak QS near the axis to all orders without force balance. The repository holds nothing on the
   order at which the conditions at one point are overdetermined, beyond S1's analogy.
8. **Earlier judgement.** `rounds/R10/STRATEGY_i.md` Sec. 3: "no ledger entry, if explained, promises a proof
   mechanism". Its stop list (Sec. 5) includes "the physical dictionary beyond what S1 delivered, and I53 (the user's
   decisions)". A near-axis lane would reopen that decision; it is the user's call.

## What the question gets right, and what it gets wrong

- **"Empty, not merely small" has the contrast the wrong way round.**
  - With expected dimension -2, emptiness is what the count predicts for a system without hidden structure. A small
    non-empty set would be the codimension-2 coincidence that needs a reason.
  - Every sub-count is realised at its expected dimension: pairs on curves, triples at points, the quadruple empty
    (M67); E_T a curve; single further functions vanish at isolated points of E_T(R) (M65).
  - So the answerable form is: which part of the emptiness has a mechanism, where exactly the rest sits, and whether
    the rest is generic.
- **U5 is overtaken at stage 11.**
  - M88/W11ALL (`rounds/R11/JOBS.md`, OUT 11-26 03:34) gave UNIT for (i) at stage 11 with h0, g0, s0 symbolic, mod
    65521. That is CLAIM: one prime, unrefereed, the twin at 65519 pending.
  - Unlike a census, a UNIT says that Z_11 has no point over the algebraic closure of F_p. The alternative "non-empty
    but without rational structure" survives at stage 11 only as "every point of Z_11 is non-integral at 65521".
    That is M93's lifting question.
  - At stage 10 no three-parameter run exists: U2's premise rests on lines, one stage-11 plane and censuses.
- **What U5 says about the closing argument.** By Chebotarev, a non-empty Z over Q-bar shows F_p-points at a positive
  density of primes. The census rate measured on the known finite triple sets is a third. The data therefore fit an
  empty Z, and with the stage-11 UNIT they leave no room for "no rational structure" except bad primes. Combined
  with the certificate sizes, (i) looks true for generic reasons. It will be closed by a computation (M88's
  elimination plus M93's lift), not by a short identity. The structure found below shortens no proof (E_T is the
  hard part), but it explains most of the emptiness.

## Cheapest decisive first test (run; `prior/cramer.py`, logs `prior/cramer_p*.txt`)

**What it decides.** Whether the geometric mechanism (item 2) is an exact identity among the five stage-10 functions
F1..F5 (fact f306189d), and which of them it uses. This is the orchestrator's example (a): a combination of the
stage-10 functions in the ideal of a lower-stage locus. M65's hand count is checked at the same time.

**The method.**
- At an invariant stage-9 jet y mod p, M40's engine (through M63's `m63lib`, unchanged) gives three objects:
  - the odd linearised system M(y), of size 28 x 32;
  - M63's invariant stage-10 system Phi_6 = A z + b, with A of size 12 x 12 and rank 7;
  - the functions F_i = L_i . b, with M63's functionals L_i.
- Re-centring (d23b8cb5) gives M(y) xi = (0 on the rows of stages <= 8; (c+1) [Phi_6]_(a,b,c+1) on the stage-9 row
  x^a y^b z^c), with xi_P + xi_u11 = g s (M40 Lemma 1).
- **Test A** (rank M = 28, rigid). rho_k := x_P + x_u11 of a solution of M x = e_k. The functional
  f : Phi -> sum_k rho_k (c_k+1) [Phi_6]_k must annihilate A (because f . (A z + b) = g s for every z). So
  f = sum nu_i L_i and sum nu_i F_i = g s.
- **Test B** (rank M = 27, on H). The left null vector lambda of M gives a combination mu . F that must vanish.
- **Test C** (on H). w kills pi(n), where Pi = <pi(n)>. Then f' : Phi -> w . pi(x) must annihilate A and give
  f' . b = sigma := w . v, M40's (R_A) function. On E_T, sigma = 0.

**Results.** Exact mod p, one engine (M40's), unrefereed: CLAIM. About 65 s per slice. Peak resident memory
0.9 GB.

- **Rigid layer: "Cramer identity" g s = nu_1 F1 + nu_2 F2 + nu_3 F3 + nu_4 F4.**
  - Coverage: every tested orbit, 14 orbits and 107 jets on four slices: (3, 5, 7) mod 65521, (2, -3, 5) mod 65519,
    and the rigid orbits of (23, 26, 11) mod 43 and (1, 3, 39) mod 53, extension-field orbits included.
  - f . A = 0 holds on all 12 columns.
  - **nu_5 = 0 at every orbit: the jet-dependent fifth function plays no part.**
  - The reason, seen at the four rational orbits of (3, 5, 7) and (2, -3, 5): rho vanishes on the three z-free
    stage-9 odd rows x^5, x^3 y^2, x y^4. These are the only rows that feed the z^1 monomials, and only F5 contains
    those. Also rho(x^3 y z) = rho(x y^3 z) at all four; not followed up.
- **Layer on H.** At the two known E_T jets ((23, 26, 11) mod 43 and (1, 3, 39) mod 53, M70/M73):
  - rank C = 26, rank M = 27, dim Pi = 1, v in Pi, one left null vector;
  - mu . F = 0 with mu = (5, 10, 12, 9, 0) and (5, -24, 4, 2, 0): one combination of F1..F4 vanishes on H, as M65
    counted;
  - Test C: f' annihilates A; f' . b = sigma = 0; nu' lies in span(F1..F4) (nu'_5 = 0 for every representative
    mod mu) and is independent of mu.
  - So on E_T two independent combinations of F1..F4 vanish, and only two combinations of F1..F4 plus F5 remain.
  - Not tested: the value identity sigma = nu' . F at points of H outside E_T (none was available). It is a
    prediction.

**What it means.**
- The re-centring mechanism, written as algebra, is a stratified Cramer rule carried by the four constant-coefficient
  functions F1..F4. X39 (7ba570a5) shows that these are the d_x-lifts of the stage-9 functionals; F5 (with Omega(y))
  is not one.
  - Off H: det M . g s is a combination of F1..F4. The multipliers come from adj M (a polynomial identity on the
    cover modulo the stage-9 ideal; prediction from the points).
  - On H: one combination of F1..F4 vanishes identically, and sigma is another.
  - On E_T: two combinations of F1..F4 and F5 are left: three functions on a curve.
- Consequences, if the layers hold for all jets:
  - (a) {F1 = F2 = F3 = F4 = 0} lies in E_T u {g s = 0}. This explains M67's quadruple census off E_T; on E_T the
    quadruple is two conditions on a curve, expected empty with margin 1.
  - (b) (i) at stage 10 is exactly "three functions have no common zero on the curve E_T", with margin 2.
  - (c) The emptiness has a mechanism everywhere except on E_T. There it is, as far as anything shows, generic.
- What is argued and what is only observed:
  - For the seven level-9 columns of A, the rigid layer follows from d23b8cb5 and M40 Lemma 1 by the linear algebra
    above. M(y) does not involve the level-9 coordinates. That argument is mine and unrefereed.
  - That f also annihilates the five free fibre columns (levels 7-8, K45) is observed. It would follow if the
    solution operator's (P, u11)-row does not depend on the free coordinates, as F does not.
  - The absence of F5 and the layer on H are observed at points only.

## What is new compared with the earlier attempts

- **Not new:** the mechanism itself (M40, M63, M65, M66, S1).
- **New:**
  - the mechanism as explicit identities among F1..F5;
  - the observation that F5 never enters the first two layers, and the localisation of the z-free rows that causes
    it;
  - M65's "1 + 4" made exact at the two E_T jets, plus a second vanishing combination there;
  - the consequence that the quadruple census is explained off E_T.
- **Open, and the real question for a lane:** does the mechanism have a third layer on E_T, or is the residue
  generic? A third layer could come from the pitchfork's next order or from stage 11's re-centring on E_T.

## Expected failure mode

- **On E_T the residue is probably generic** (margin 2; nothing structural in M65, M73, M81). A lane will then end
  with:
  - the first two layers proved;
  - "generic on E_T" at evidence level.

  That is an acceptable outcome for an exploration lane, not a decision.
- **E_T is hard to reach.**
  - Exact points exist only at small primes (two known), plus M81's 1464 certified real points and arcs.
  - Planes and lines of E_T are walled (M70, M79).
  - Points of H outside E_T must be found on lines mod p (one condition on the cover over a line: cheap, K63).
- **Risk of restating** M40/M65/M66 instead of adding proofs and tests. The brief requires proofs of the layers and
  a measured answer on E_T.
- **The proofs need care.**
  - nu_5 = 0 should follow from a triangular structure of M in the z-exponent: the odd analogue of d23b8cb5 (a),
    where the z-free rows are met by the top-level coordinates.
  - The polynomial identity needs care with the four odd directions that enter no condition (rank C = 26, bcdabf6c).

## Overlap with running checks

- **M93** (lifting the mod-p UNIT): none. This lane decides nothing.
- **M94** (I56/U28, edge asymptotics of the stage-10 rows on E_T(R)): same object (the rows on E_T). Different
  question: here the algebraic identities over C/F_p, there sizes and edges over R.
  - The lane must not study row sizes or the limits g, s, h -> 0.
  - A third-layer identity on E_T, if found, could explain U28 (rows ~ g^2/|h|). Results should go through the
    orchestrator.
- **M95** (I27, closure at singular crossing fibres): H is where two components of the general stage-9 variety cross
  (X9 and the pitchfork branch Y'), a kind of singular point. But M95's fibres are M68's branch locus B and h0 = 0,
  s0 = 0, not H. No overlap in the test; the lane should not take up closure questions.

## Required reading for a lane

- **Facts:** f306189d, d23b8cb5, ae63ff29, dd5bb762, bcdabf6c, 7ba570a5, 09dced9c, ca81d136, 2126543d.
- **Knowledge entries:** K28, K45, K63, K66, K71.
- **Files:**
  - `swarm/M40/theorem.md` Sec. 0-3, 5;
  - `swarm/M63/result.md` Sec. 2-5;
  - `swarm/M65/result.md` Sec. 4.4-4.5, 7 (N1, N4, O4);
  - `swarm/M66/result.md` Sec. 5.2 and Sec. 6 item 6;
  - `swarm/M64/result.md` Sec. 6;
  - `swarm/M67/REVIEW.md` verdicts 5-6;
  - `swarm/S1/result.md` Sec. 1-3;
  - `rounds/R10/STRATEGY_i.md` Sec. 1, 3, 5, 9;
  - this file and `swarm/M96/prior/`.

## Recommendation

**Launch, as an exploration lane (the orchestrator's proposal, which I agree with), on Fable, with the question
re-aimed:**
- prove the two Cramer layers;
- test the H layer off E_T;
- decide at evidence level whether E_T has a third layer;
- write the explanation of stage 10 with each claim graded.

Brief: `swarm/M96/MISSION.md`. Fable, because this is an explanatory and structural lane (`rules/ORCH.md`, Models).
Opus is the fallback.

**What the brief changed against the question:**
- **Dropped:**
  - searches for weights, gradings, symmetries and small global identities (closed: items 3-5);
  - "why empty, not small" as posed (emptiness is the count's expectation; see above);
  - the near-axis and periodicity route (S1's P1, I53), which the user set aside on 23 Nov and which STRATEGY_i
    lists under "stop doing". If the user wants it back, it is a separate lane.
- **Reduced:** U5 to a reading. It is answered at stage 11 by W11ALL, up to M93's lift; nothing for the lane to run.
- **Narrowed:** U12 (why stage 9 is square) to its odd half. The square odd system is exactly what makes the first
  Cramer layer exist. The even half (5 = 5) is optional, and only with a concrete idea.

**Optional cluster job (the orchestrator's decision; the lane does not need it).** U2's premise at stage 10, mod p:
- What: CORE10 with h0, g0, s0 symbolic and guards h0 g0 s0, in a K70-weighted order. Find the vector on lines
  first, as M88 did for stage 11.
- How: msolve master under `swarm/M84/cluster/msolve_ckpt.sbatch` with OMP_WAIT_POLICY=PASSIVE, both primes, 32
  cores, 380 GB, 48 h segments.
- Calibration first: the plane h0 = 3 cut from the same core. No CORE10 plane has ever run in a weighted order.
- Price unknown: the stage-11 run took 14 h and 161 GB, and stage 10's certificates have about twice the degree.
- Reading:
  - UNIT: Z_10 is empty over F_p-bar, and U2's premise holds mod p.
  - Not UNIT: a stage-10 exceptional set exists mod p where stage 11 is empty. That would be the codimension-2
    coincidence the count does not expect, and the place to look for structure.
- Theorem 1 no longer needs stage 10 (W11ALL).

## Usage

- Wall time about 41 minutes, 08:00-08:41: reading, then about a dozen runs of 60-75 s each on cores 16-19 through
  `swarm/sw run M96` (the final logs come from four light runs in parallel).
- Peak resident memory 0.9 GB per run.
- No cluster job, no commit.
