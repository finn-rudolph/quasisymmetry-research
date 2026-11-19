# Panel answer (Claude Fable)

Written 2026-11-18 19:40 (workstation time). Evidence words as in `rules/COMMON.md`. "[checked]" = measured for this
answer (each at most 5 min, cores 16-19, under 2 GB, mod p) with scratch scripts on top of `swarm/M31/qexp.py`,
`slices.py` and scratch copies of M32's `gx7_export_sym.py`, `gx10_lin.py`. Nothing here is refereed.

## 0. Four facts that set the ranking

- **F1. The unknowns are not the problem.** At a slice, msolve reaches `[1]` for (i) in degree <= 10 in the 5 core
  unknowns; largest matrix 845 x 1067; the stage-10 conditions of degree 11, 12 are not used [checked, (1,6,1)]. All
  the cost of the failed runs is the dependence on the parameters.
- **F2. The stage-9 covers are as generic as possible.** Frobenius cycle types of the stage-9 fibre at 40 (30) primes
  near 10^6 [checked]: (i) at (3,5,7): degree 536, transitive, cycles of prime length 439, 307, 433, odd elements,
  hence Galois group S_536 (Jordan). (ii-a) at (3,5), non-symmetric part: degree 338, prime cycles 181, 229, 331:
  S_338. So: irreducible, no tower, no hidden involution, no rational sheet. ((ii-b) was easy because its
  non-symmetric branch is ONE rational sheet.)
- **F3. Size of any elimination certificate.** By F1, F2 I expect it to carry a norm over 536 (338) conjugate sheets:
  degree 10^3-10^4 in the parameters (M32's estimate 536 x 34). F4 for (i) is in degree 21 of 9 variables (1.4e7
  monomials; 2.1e8 at degree 30). Over Q, (ii-b) with one sheet already cost 7.9 MB and 16000-digit coefficients.
  My reading: (i) with three symbolic parameters is out of reach of Gröbner bases in any variables, and an
  elimination certificate over Q for (i) or (ii-a) will not exist in practice. The final goal needs structure or a
  different finite statement; "mod p for all parameters" is realistic at most for (ii-a).
- **F4. Probes without gain** [checked on the lines (1,6,s0) and (h0,6,0) in M31's core form, 100-280 s each]:
  stage 11 (45 instead of 20 conditions in the same 5 unknowns); weighted-degree F4 (substituting v -> v^w); msolve's
  F4SAT (`-S`; rejects p = 65521, works at p = 2^30 + 3 on slices); the gauge nr2 = 1 instead of k = 1 (unit without
  saturation, but 20 times slower on a slice). Slices on the planes g0 + 8j(2 h0 + s0) = 0 (pivots of the
  fraction-free elimination; j = 1, 2, 3 tried) behave like generic ones: these guards are artefacts. Bi-weighted
  Macaulay matrices of the stage-10 core keep corank 180-330 (I read this as zeros at toric infinity at stage 10).

## 1. Census of the whole parameter space over small fields  (goal (a), as "every F_q-rational parameter point")

- **Idea.** A slice costs 47 s with `qslib.engines.axis` (works at p = 13, 31 [checked]), about 3 s in M31's
  `slices.py` (over Q; pivots need care mod small p). Visit ALL points: (i) 9.7e5 points for the 15 primes 7..61
  (8.2e4 for p <= 31); (ii-a) 1.0e6 points for the 51 primes 7..251. An exceptional component of dimension d has
  about p^d points; an isolated Galois orbit one F_p-point per prime on average (Chebotarev); chance hits are about
  p^-3 per prime or fewer (p^3 rational stage-9 jets, at least 6 further conditions).
- **Why here.** Slices and lines cannot see codimension >= 1 (K20; that is how (AXG'_9) passed M32's tests), and
  complex loci such as 4 h^2 + 1 = 0 (K8) have F_p-points for p = 1 mod 4: a census shows them as planes of hits.
  Nobody knows whether the three-parameter ideal IS the unit ideal; if it is not, the queued 48 h reruns cannot
  succeed. Add: (i) on ten lines not parallel to the s-axis (M25's s-line took 191 s); slices at h0 = ±i/2, ±i.
- **First test (1 h on 20 cores).** All of F_13^2, F_17^2 for (ii-a); the 1872 points of F_13^3 with g0 s0 != 0 for (i).
- **Failure mode.** Bad small primes (false hits): confirm every hit over F_{p^2} and at a second prime. "No hit" is a
  CLAIM, never a proof.
- **Deliverable.** A map of where (AX) can fail (to guard, or to decide at stage 11), or the first evidence that
  covers codimension 1-3. About 10^3-10^4 core-hours.

## 2. One mechanism for (i) and (ii-a): rigidity against breaking sigma  (goal (c); second engine for (ii-a))

- **Idea.** M32: stage 10 over an invariant stage-9 jet needs the odd linearisation M to kill the re-centring vector r
  along the axis, and d(P + u11)(r) = g s. For s = 0 the vector r is not zero: du11 = -dP = s1'(0) = -kappa''/kappa
  (M32 Lemma 2 (b)), and d_z S_xx(x0) is, up to sign, the component of u0'' along B (cf. M26 Prop. 33), i.e. 2 nr2.
  So where M is invertible, (i) is "sigma_LS'(x0) = 0" (M32 Sec. 2) and the main target of (ii-a) is "kappa''(x0) = 0",
  by the same first-order argument. (M32 `result.md` Sec. 4 expected third order for (ii-a); I think this overlooks
  du11. To be refereed.) Re-centring along the binormal should give the other component of u0''.
- **[checked]** (h,g,s) = (1,6,0), p = 32003: 7 invariant equations in 7 even unknowns, M is 8 x 8 (columns include
  dP, du11), det M has 49834 terms, and (invariant equations, det M) is exactly a linear ideal (e3_2, e3_3, e4_4) of
  dimension 4, which I read as the symmetric jets. So det M != 0 at every non-symmetric invariant stage-9 jet there:
  nr2 = 0 at stage 10 from stage-9 data, by an engine independent of M25/M27/M31 (1 min).
- **Why plausible / picture to test.** By Lyapunov-Schmidt with the Z/2 symmetry, a branch of non-invariant jets leaves
  V_9 along D = {det M = 0} (pitchfork t (lambda + c t^2) = 0): dimension 3, image of codimension 2 in second-jet
  space, like M36's Y'. Conjecture: Y' is this branch. Then a stage-10 jet needs a point of D at which r is the
  pitchfork direction: 5-6 conditions on a surface.
- **First test (1 h).** (a) Check du11/dl = -kappa''/kappa = -2 nr2 (signs, normalisation) on M36's jets with
  `swarm/M37/axis.py`. (b) Repeat the s = 0 test on five slices. (c) Follow det M along a real path of invariant
  jets (M36's `jetlib`); at a sign change continue in the kernel direction and compare with Y' (invariant d^3/W^2).
- **Failure mode.** A gauge term in the identification; D has real points (likely), so no all-parameter statement
  follows by itself; it does not say WHY M is invertible.
- **Deliverable.** One statement for (i) and (ii-a); the meaning of (ii-a); the only place where a counterexample can
  sit (D), as a target for the census, for exact slices and for M38-type searches. Remark: "s = 0" has no meaning of
  its own (first-order near-axis solutions have sigma_LS'(0) != 0); only the mechanism can be explained.

## 3. Make "generic" a theorem  (goal (a) for generic parameters, over Q)

- **Idea.** Not even "(i) holds off a proper algebraic set" is proved (M31 Sec. 6). It follows from one exact slice
  (exists: (1,-2,3/2)) and ONE lemma: the generic degree of the stage-9 cover is 536, i.e. no sheet is at infinity
  over that slice. (Then the 536 Hensel lifts are all generic points, and none satisfies stage 10.) Same for (ii-a)
  with 338; (ii-b) as it stands.
- **Why here.** BKK gives 628; the 92 missing roots sit on faces of simple polytopes: a core polynomial of degree d
  has its support in {A.e <= 2d, B.e <= d+1}, A = (2,3,2,3,2), B = (2,4,1,3,2) on (s1,s2,nr2,nr3,ni2), and nearly
  fills it [checked at (1,6,1): terms/lattice points 42/43, 64/64, 135/135, 190/190, 254/256, 329/345, 449/450].
- **First test (1 h).** Facial systems of the five stage-9 polynomials for the facets A, B and their intersection, at
  two slices (msolve, torus solutions with multiplicity): do they account for 92, independently of the slice?
- **Failure mode.** Multiplicities at infinity that depend on the parameters: then only "degree >= 536".
- **Deliverable.** Theorem 1 for all fields whose crossing data avoid a proper real-algebraic set (not explicit): the
  first unconditional statement, exact over Q; and the compactness that any open-set or interval result needs.

## 4. (ii-a) with (h0, g0) symbolic mod p: one benchmark with a stop rule  (goal (b))

- **Idea.** Two parameters, 338 sheets: the only part where "all parameters, mod p" is realistic. The cost is the
  saturation against the 5-dimensional symmetric component (AXP2b, one parameter: 6-10 h, 172-200 GB; a slice: 1 s).
  Replace Rabinowitsch by msolve `-S` (F4SAT, never used in this project; last polynomial = nr2 x guards, p = 2^30 + 3).
- **First test (1 h).** AXP2b, target nr2, with `-S`: success = `[1]` within the hour. **Failure mode.** F4SAT walks
  through all degrees up to those of the generators (<= 30 after fraction-free elimination; my 100 s probe on g0 = 6
  was in degree 19 at 2 GB). Then stop: no further formulation work. **Deliverable.** (ii-a) for all (h0, g0) mod p.

## 5. (long shot) Is transversal rigidity a real phenomenon?

If test 2 (c), run on 10^3 real parameter points, finds NO real zero of det M on invariant jets with g != 0 and
(sigma_LS', kappa'') != 0, then (i) and (ii-a) for real parameters would follow from a stage-9 positivity statement
(complex exceptions allowed, as in K8), and the proof to look for is a Bochner-type identity for the odd linearised
system. **Failure mode (likely):** a sign change; then Y' is attached to V_9 over real parameters and this is dead.
**Deliverable if alive:** a statement a human could prove.

## What I would not try

- Longer or larger runs of (i) with three symbolic parameters, other variable orders for it, or the planes
  g0 + 8j(2 h0 + s0) = 0 as separate two-parameter jobs (F3, F4). An exact-Q lift for (i) or (ii-a) (F3).
- Hand elimination or a rational parametrisation of the core (F2: the Galois groups are full).
- Homotopy continuation or real numerical searches as evidence (396 of 535 points; K25). Interval proofs on parameter
  boxes before approach 3: the unknowns are unbounded, zeros at infinity persist (F4), and s0 -> 0 is not compact.
- Stage 11, weights or re-gauging on their own (F4), unless the benchmark of approach 4 says otherwise.
- Positivstellensatz or CAD certificates (larger than the certificates of F3).
