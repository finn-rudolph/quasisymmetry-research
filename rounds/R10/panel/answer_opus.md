Written 2026-11-22 20:42 by the Opus panelist (Claude Opus 5.5)

# Round-10 panel, Opus: routes to (AX)(i) on D_ell

Evidence words of `rules/COMMON.md`. [checked] = measured for this answer; commands, times and logs in Sec. 7 and
`rounds/R10/panel/work_opus/`.

## 0. Summary

The container lemma [dd5bb762, proved] already makes (i) a statement on one curve, E_T: on the chart it suffices that
the two cheapest stage-10 rows, core[8] and core[5] (constant multiples of F1, F2 on X9; M63 Sec. 6, CLAIM), have no
common zero on E_T (M73, answer 3). What has stopped its use is that E_T is computed plane by plane [29d8475f; M70
Sec. 2]. But a curve is determined by one plane section. Newton's iteration turns each point of the section into a power
series in h - h1. The product of a row over all these series is a rational function of h whose roots are exactly the
h where that row vanishes on E_T. So **one complete plane section of E_T decides (i) mod p for every h0 ≠ 0** (Route 1).
That section is what M70's cluster job P31 is computing now. My measured cost is 7 to 30 core-minutes per section point
at a 31-bit prime [checked]. Route 2 certifies the real arcs of E_T over D_ell, which gives an exact-level result on
Theorem 1's real scope. Route 3 is a cheap structural gamble: M40's criterion (R) one stage up, as an identity, which
would give (i) at stage 11 with no elimination.

## 1. Route 1 (ranked first): one plane section of E_T decides every plane

**Idea.** Everything below is mod one 31-bit prime p.
1. S = E_T ∩ {h = 1}: msolve's parametrisation from P31 (job 30083790, `rounds/R10/JOBS.md` 13:48; 32 cores, 380 GB,
   48 h), split into Frobenius orbits.
2. For one point per orbit (over F_{p^k}), lift the branch along t = h - 1 to precision K with
   `swarm/M70/et_newton.py` (its 11 x 11 kernel-form system), using series over F_{p^k} (python-flint 0.9 has
   `fq_default_poly.mul_low`). E_T is smooth and transversal to h = const at both known points [29d8475f]. At a generic
   section this holds at every point (heuristic). A singular Jacobian shows up as a failed Newton step and calls for
   another plane.
3. Carry CORE10's stage-9 sheet along each branch: nr2 = -e3_3 - 2hs, ni2 = -e3_1, and Newton on three of core[0..4].
   Evaluate G_λ = core[8] + λ core[5] on the sheet.
4. Take R_λ(t), the product over all branches (norm over each orbit), mod t^K. Padé gives R_λ(h), whose roots are the h
   where G_λ vanishes on E_T.
5. If gcd(R_λ1, R_λ2, R_λ3) = 1, then core[8] and core[5] have no common zero on the part of E_T that dominates the
   h-line, so (i) holds there at every h0 ≠ 0 (CLAIM mod p; then a second prime). A common root is tested pointwise
   with all fourteen rows (seconds).
Completeness:
- (a) components of E_T inside a plane h = c are invisible from h = 1; a second section g = 1 catches them;
- (b) points with rank C' < 4 are missed by the kernel form (M70 Sec. 5 table). By count they have codimension 3 on
  X9, so finitely many are expected (heuristic), and they need their own 0-dimensional check;
- (c) h0 = 0 is ET_H0 (running; I39);
- (d) roots with g s = 0 lie outside (i).

**Why it could work.**
- The container is proved for all parameters, h0 = 0 included [dd5bb762].
- No F_i vanishes identically on either known component of E_T (M73; CLAIM mod 43, 53).
- Two functions on a curve have no common zero generically (heuristic). The census found no common zero of F1..F4 at
  any F_p-point of 21 primes [09dced9c, CLAIM].
- The lifting is exact mod p and cheap [checked]. The E_T branch through (23, 26, 11) mod 43 reaches t^16384 in 108 s
  (0.72 GB). CORE10's sheet along it takes 5.9 s, and each of the five informative rows 0.4-3.4 s. A series over
  F_{p^k} costs 2.2-5.4 times k times the F_p cost.
- Cost: at p = 2^31 - 1, series products are 3.2 times slower than at 43 [checked]. That gives about 7 min per
  F_p-rational section point and 15-30 min per point lying in an orbit. Totals: 30-60 core-h if D_T = |S| = 126
  (M70's lower bound per component), and 125-250 core-h if D_T = 500 (heuristic).
- The same run is a two-engine test along the curve, not only at the point. core[3] and core[4], not used in the Newton
  step, vanish mod t^16384 on the lifted sheet [checked; exact mod 43, one branch]. So M40's E_T lies on CORE10's
  stage-9 variety to that order. M65 Sec. 4.5 saw the same numerically along E_T(R).

**How it differs.**
- M70 Sec. 3 planned pointwise stage 10 on P31's plane, which decides one value of h. Here the same section, read as a
  lifting fibre (the Kronecker / Giusti-Lecerf-Salvy idea), covers all h.
- Round 8's norms (dropped at t-degree 6000; `swarm/M60/PRIOR_ART.md`) were over the 536-sheeted cover on one line.
  These are over the D_T sheets of the container, along the whole curve.
- There is no plane or three-parameter Gröbner basis of CORE10 (K63, K18), and no plane certificates (X38: about
  100 core-h per value of h0).
- M73/I41 used one branch, whose valuations are local information. Route 1 uses every branch of a complete section.

**Cheapest decisive first test.** The lifting half is measured above [checked]. What remains takes about an hour on four
cores: a full-size rehearsal on a curve whose answer is known. Take X9 over the decided line (1, -2, t) mod 65521
[0ffe66e9], and use the 536-point fibre at one t as the "section". Lift every orbit and form the norms. The norm of
core[5] must have degree 6024 (round 8's count), and gcd(R_λ1, R_λ2) must be 1, or have only roots that the other rows
exclude. From outside, P31's answer gives D_T and the orbit sizes, hence the full cost.

**What kills it.** Any of:
- neither P31 nor P43 returns a section in its 48 h, and 1b fails;
- D_T > ~5000 (more than ~1500 core-h);
- the Padé forms of R_λ do not stabilise by K = 2^17.

A common zero of all five rows on E_T does not kill the route: it locates a failure of (i) (Sec. 5).

**1b, if P31 fails: no Gröbner basis at all.**
- Seeds: F_p-rational E_T jets from plane censuses (the E_T points of M70 and M40 were found this way; M40's slice
  test; `swarm/M70/h0_census.py` as a template).
- For each seed: a branch to t^65536 (about 10 min, extrapolated from the measured doublings), then the equation
  P(h, l) = 0 of the component from an approximant (Hermite-Padé) basis. M70's dense relation finder stops at degree
  125 in 3 GB. Degrees 126-500 need a PM-basis; python-flint has no polynomial matrices, so this means a small C
  implementation.
- The roots of P(1, l) give that component's section; then steps 2-5 apply.
- Completeness is heuristic: every census E_T point at three or four primes must lie on a found component.

## 2. Route 2: certified real arcs of E_T over D_ell

**Idea.** Theorem 1 needs only real jets over D_ell [6394de0d]. By the container, (i)_R holds iff the rows have no
common zero on E_T(R) over D_ell. That is a real curve with finitely many arcs.
- Certify each arc by parametric Krawczyk with h in the box (K46; M65's `m65_core.py`, its referee's
  `swarm/M65/review/ref_iv_transport.py`).
- Enclose core[8] and core[5] over each box on CORE10's sheet, and show that some row keeps its sign.
- Find the arcs from one complete complex plane section: numerical monodromy from M65's certified jet [45dd7b17] until
  the count reaches Route 1's D_T, each point certified. Then follow the real ones.
- Turning points and arc ends (g s → 0, v → 0, infinity) need their own certified local analysis; Route 1's mod-p
  representation gives their number over C, as a count to match.

**Why it could work.** Interval arithmetic is exact level, so the result would be (i) on D_ell itself. It survives
complex common zeros off R or outside D_ell, at which a mod-p route alone cannot conclude. M65 walked one
arc numerically: h from 0.405 to 1.807, all in D_ell. The five rows keep their signs (+, +, -, +, +), except that
core[6] changes sign once near h ≈ 0.45; the other four stay 1e-8 to 1e-12 relative away from 0 (numerical, M65
Sec. 4.5). The rows are small but separated.

**How it differs.** I29 boxes the 3-dimensional D_ell without the container and cannot reach its boundary or infinity;
here only a curve is boxed. M65's walk was uncertified. K21 ("never a branch") concerned pointwise Krawczyk, which
parametric boxes replace.

**Cheapest decisive first test (about an hour).**
- Certify the point of E_T(R) where core[6] changes sign (M65 Sec. 4.5, h ≈ 0.448, (g, s) ≈ (1.270, 0.764)). It is
  presumably a regular zero of a square 15 x 15 system: E_T's 11 equations, three of core[0..4] for (s1v, s2v, nr3), and
  core[6] = 0. Then certify the signs of core[5], core[8], core[9], core[17] there. This is where U14's tiny rows bite.
- Then one parametric box along the arc from M65's certified jet: record the certified width in h and the time per
  box.

**What kills it.** Any of:
- certified width below 1e-5 in h, or more than 1 min per box: over 1e5 boxes for M65's arc alone, where M65's
  uncertified Newton already needed steps of 5e-4;
- the monodromy fill stalls below D_T (no completeness).

A certified real common zero of all five rows would mean (i) fails on D_ell: a lead, not a dead route.

## 3. Route 3 (speculative): M40's (R) one stage up, as an identity

**Idea.** Re-centring is proved at every stage [d23b8cb5, c437be02]: the stage-10 truncation y10 of an invariant
stage-11 jet has xi(y10) tangent to the stage-10 variety. The (P, u11)-part of xi is v at every stage, with
v1 + v2 = g s ≠ 0 (M70 item 1, exact). So stage 11 needs v ∈ Pi^(10)(y10), the (P, u11)-projection of the odd tangent
space at stage 10. In particular, the bifurcation direction n (kernel of M70's 6 x 6 odd core N [e5f61417]) must
prolong to stage 10 modulo the free odd directions. Suppose that, after the monomial-pivot elimination of the new odd
coordinates, some odd stage-10 row keeps only the (Pp, q11) columns, with coefficients (α, β) such that
α v1 + β v2 is a monomial times g s (for instance α = β, a monomial). Then every odd tangent vector at stage 10 has
α δP + β δu11 = 0, which v violates, so v ∉ Pi^(10) identically. (i) would then hold at stage 11 on h g s ≠ 0 without
any elimination, by an identity of the kind that proved rank C ≤ 26 [bcdabf6c].

**Why it could work.**
- At stage 9 the odd core is square (U12), which is exactly why H is a hypersurface and E_T a curve.
- At general axis jets the stage-10 obstruction has 14 functionals over 9 fibre directions [eed8cb38, exact]. At an
  invariant jet, its odd part should give nine linear conditions on the five odd stage-9 tangent directions (four free,
  plus n) (M63 I-b; heuristic count). So generically n does not prolong.
- M63's even block is triangular in the z-exponent with monomial pivots, and its two top z-rows are untouched by the
  free directions; that is why F1, F2 have constant coefficients. The odd block may have the same shape.
- Near the symmetric family, X41 finds that stage 11, not stage 10, is the first stage at which the linearised
  symmetry-breaking system is injective outside finitely many (h0, g0) (I3; CLAIM, unrefereed).

**How it differs.** (R) at stage 9 (M40; K28) is a filter that fails on E_T. At stage 10 it is useful only as an
identity, and nobody has computed the odd stage-10 block.

**Cheapest decisive first test (about an hour).** Build `Model(p, LTOP=10)` of `swarm/M40/m40_engine.py` with
(h, g, s) as parameters, in the form M70 Sec. 3 uses. Run the monomial-pivot staircase of `swarm/M70/oddcore_q.py` on
its linearised odd rows, mod one large prime first, and read off whether some row isolates (Pp, q11) with coefficients
free of level-9 data.

**What kills it.** After the elimination, every odd row that sees (Pp, q11) also sees a free, level-9 or core odd
column, i.e. the stage-10 odd core is square again. Then v ∈ Pi^(10) is a condition on a hypersurface, as at stage 9,
and nothing is gained.

## 4. (a) The most informative ledger entry: U20

U20 measures the only proved all-parameter reduction of (i).
- Its first half sets the price of Routes 1 and 2: E_T has components of degree ≥ 126, yet censuses see O(1) rational
  points per plane. The cost is linear in D_T, and E_T, though large, is a single one-dimensional object, decidable
  from one section.
- Its second half marks the one place where Theorem 2 alone can decide (I39). At h = 0 the odd staircase halves, K45
  fails, and E_T is 24 equations in 23 unknowns. h = 0 is also where X41 now sees its stage-11 norms vanish identically
  (`swarm/X41/NOTES.md`, 18:10; conditional model, unrefereed).

U2 and U12 explain why stage 10 is needed (the odd stage-9 sector is square) but give no handle; U5 and U19 are
evidence.

## 5. (b) Could (i) fail? Where to look

The case for failure is weak.
- After the container, (i) is two functions on a curve (three independent conditions by I28's count, heuristic).
  Emptiness is the generic expectation, and no mechanism forcing a common zero is known.
- By Burnside's lemma, the mean number of F_p-points of a finite Q-scheme, taken over primes, is its number of Galois
  orbits. Over the 21 census primes the triples have 0.67 (tripA) and 0.95 (tripB) points per prime in the full space
  [checked, from M67's logs]: about one orbit each. The quadruple has 0.
- An orbit of quadruple zeros escapes all 21 primes only if its Galois group has few elements with a fixed point. For a
  large orbit closed under the odd-even symmetry K55 (its fixed points then come in pairs) the chance is about
  e^-10.5 ≈ 3e-5; for a group of order 16 on 8 points it is (11/16)^21 ≈ 4e-4 (heuristic).

**Where I would look first: the escape cone D.** The rows are not generic there.
- tripB has four points (half space) at p = 67, two of them on different rational drop planes [checked, M67 logs]:
  (21, 47, 25) lies on 2h + s = 0 and (25, 19, 25) on h = s.
- A Q-rational plane contains a Galois orbit entirely or not at all. So these are two orbits, unless one membership is
  accidental mod 67 (chance about 6/p per point).
- With U19 (5 of 6 tripA hits in D), the triple zeros cluster in D (heuristic, small numbers).
- Both planes meet D_ell: 2h + s = 0 where g (g - 12h) > 0, and h = s wherever g s ≠ 0.
- Tests: Route 1 sees every common zero on E_T over F_p-bar, in D or not. Right now, in minutes: Hensel-lift tripB's
  F_67-points and reconstruct their h-coordinates by LLL, to see whether they are small orbits on these planes.

**Second place: h0 = 0 near s0 → 0** (U20; X41's identically vanishing stage-11 norms). The tests are ET_H0 and X41's
sigma11_hzero_q, both on the cluster now.

If Route 1 finds a complex common zero, a finite endgame follows: Hensel lift, LLL, Sturm for reality and membership in
D_ell, then stage 11 pointwise in its number field.

## 6. (c) What I would not do

- No more census primes for the quadruple. By the Burnside reading the census cannot see orbits with few fixed-point
  elements, while Route 1 sees all of E_T over F_p-bar.
- No plane or three-parameter F4 of CORE10 (K63) and no further plane certificates (X38): the container makes both
  unnecessary.
- No change of the cover's base. X9 has degree 815 over (nr2, h, g) and 871 over (nr2, h, s), against 536 over
  (h, g, s) [checked]. In my first attempt's log (`work_opus/bases_log.txt`), all 15 other bases that answered within
  60 s gave ≥ 815 (CLAIM, mod 65521, one point each).
- No norms over the 536-sheeted cover, and no exactness campaign over Q before the mod-p decision. Norm polynomials of
  degree about 10^4 over Q are far out of reach (heuristic).
- No Galois-descent proof through the census triples: their size is unknown, and the p = 67 data point to several
  orbits.

## 7. Checks run for this answer

All ran on cores 4-7 under `ulimit -v 2000000`. M70's scripts ran in a scratch copy (`git archive` of HEAD 67dae92
under /tmp, outside the repository), as M73 did.
1. `swarm/M70/qmodel.py 15 4`: 120 s, 0.41 GB, canonical sha256 88ab5152...eafc1 (as M70 and M73). Odd core, even core
   and composition: 106 s. `et_newton.py 43 23,26,11 16384 --Dmax 1`: Jacobian rank 11, precision 8192 at 60 s and
   16384 at 108 s, residual zero, 0.72 GB. Log `work_opus/regen_et_branch_log.txt`.
2. `work_opus/branch_core10.py` on that branch:
   - CORE10's jet at t = 0 is unique: (s1v, s2v, nr2, nr3, ni2) = (29, 10, 23, 15, 7);
   - Newton on core[0, 1, 2] for (s1v, s2v, nr3) reaches t^16384 in 5.9 s;
   - core[3] and core[4] vanish mod t^16384 (exact mod 43, one branch);
   - core[8], [5], [9], [6], [17] have valuation 0 (values 18, 29, 24, 28, 41), computed in 0.4, 0.7, 0.9, 2.3 and
     3.4 s;
   - total 18 s, 0.38 GB. Log `work_opus/branch_core10_p43_K16384.txt`.
3. `work_opus/fq_series_timing.txt`: a series product at K = 16384 takes 1.9 ms (p = 43) and 6.1 ms (p = 2^31 - 1).
   Over F_{p^k}, k = 2..128, it takes 2.2-5.4 times k times that. The run took about a minute.
4. Census tabulation from the SUMMARY and HIT lines of `rounds/R10/cluster_out/M67_CENQ/M67_*.txt` and
   `swarm/M67/prior/census_p*.txt` (job 30083364 is p = 67). Half-space hits: tripA one each at p = 37, 41, 67, 71,
   103, 107, 113; tripB at 31, 37, 43, 47, 67 (four), 71, 97.
5. `work_opus/projdeg.py 65521 1 60`: degrees 536 (0.3 s), 815 (3.0 s), 871 (2.1 s). Log
   `work_opus/bases_recheck_log.txt`.
