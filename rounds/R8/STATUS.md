Last updated 2026-11-19 09:31 by the orchestrator (Claude Opus 5.5)

# STATUS (round 8): what is proved, claimed, open

Terse, for agents. Carried forward from round 7 (sources: `reports/guide.tex` of 16 Nov, `swarm/ORCH/referee_round3.md`,
`rounds/R1-R7/JOBS.md`, lane `result.md` / `REVIEW.md`). Words as in `rules/COMMON.md` (evidence levels) and the
guide's glossary (`reports/guide.tex`, App. A). "mod p" = unit ideal at 65521 and 32003/32009 unless said otherwise.
No proof here has been read by a human.

## Goal

`PROBLEM_STATEMENT.md`. Neither a solution nor a nonexistence proof is known.

## Main implications (proved = refereed ACCEPTED or accepted in outline)

| Statement | Hypotheses -> conclusion | Status | Source |
|---|---|---|---|
| Theorem 1 (elliptic axis) | vacuum, stellarator-symmetric, nested tori, elliptic axis, (AX) -> no QS field (witness Killing) | implication proved in outline (M25 line ODEs in outline) | M27 `theorem.md` Lemma F + Thm A; M26 |
| Theorem B (degenerate axis) | vacuum, stell.-sym., degenerate axis, (P_G)+(U)+(S)+(S0)+(R*) -> no QS field | implication ACCEPTED | M26 `stellarator_vacuum.tex` |
| Theorem A0 (W simple zero on the line at the crossing) | (AX0) **at stage 10** -> as Theorem B in that case (M34 states stage 9, where (AX0) fails; the proof is the same); orders M <= 5 with h(x0) != 0: (AX0_M) | proved in outline | M34 `theorem.md`; referee_round3 M34 |
| Theorem A_p (pressure) | stell.-sym. MHS with C(p) != 0, elliptic axis (definite transverse Hessian of p), (AX_p) -> axisymmetric | implication ACCEPTED (Lemma F_p ACCEPTED; pressure line system M35 Prop. 1 in outline; M26 pressure section in outline) | M35 `theorem.md` Sec. 4-5, `swarm/M35/REVIEW.md` |
| Theorem G (general vacuum, elliptic axis) | (AXG'_L) at axis points -> Killing | reduction ACCEPTED in outline | M32 `theorem.md` |
| Theorem G* (closed axes) | weaker pointwise hypothesis (A*_L) suffices | correct; fails at L <= 9 via the invariant family | M37 `result.md` |
| Near-symmetry rigidity | QS fields near regular symmetric points (vacuum, MHS) are symmetric; global: Solov'ev family, generic tokamak-like equilibria | proved (refereed) | X15, X18, X25, X26 `theorem.md` |
| Theorems Q, K2 | orbits on parallel planes / concentric spheres; orbits of trigonometric degree <= 2 -> axisymmetric | proved | M28 `theorem.md` |
| One-torus test (M28 G7), linear | at an axisymmetric flux torus (R > 0, grad psi != 0), mode k != 0: the linearised one-torus system {(E1)-(E4), d_psi(E1), d_psi(E2)} is a regular 5-dim ODE along the poloidal circuit, kernel = ker(M_k - 1); up-down symmetry -> det(M_k - 1) real up to a phase (kernels in codimension one). Solov'ev: injective on generic tori (c = 2, 2 <= k <= 9; hence no mode-k V(B) element on any shell, no axis needed); exceptional tori with a non-Killing kernel (k = 2, s* = 0.04697407367...: numerical to 1e-31, three engines; 25 more float64), none extends to the second neighbourhood (float64; Conjecture R2). Not a route to Q5 (K-new) | Lemmas 1-4 ACCEPTED; rest numerical / CLAIM | M45 `theorem.md`, `result.md`, `REVIEW.md` |

## (W) on closed-line surfaces (side question, user 18 Nov; not the Boozer form)

| Statement | Hypotheses -> conclusion | Status | Source |
|---|---|---|---|
| Corner of L2's closed-line (W) branch | straight-axis axisymmetric MHS base with B_phi = 0 and closed lines, B0 non-constant with a critical point on the axis segment; first-order deformation into MHS + (W) with closed lines, flux label psi at eps = 0, bending type (m = 1, A0 != 0) -> none through order r^5 | ACCEPTED (computer-assisted: normal form re-derived symbolically by the referee; Nullstellensatz certificates over Q, flint + Singular, fault-injected) | M44 `theorem.md` Props. 1-2, `REVIEW.md` |
| Same at an inflection point of B0^(-1/2) | g'' not identically 0 | CLAIM: [1] at 65521, 32003, 1073741789 | M44 `theorem.md` Sec. 4 |
| Open | profiles with g'g'' != 0 throughout (10 slices mod p); constant B0; B_phi != 0 bases; leading m = 1 term with A0 = 0 or m >= 2; branch at finite c_a (M7 planar S4: undecided in float64, not a floor) | open | M44 `result.md` Sec. 2, `REVIEW.md` |

## Finite statements

| Statement | Exact over Q | mod p / numerical | Missing |
|---|---|---|---|
| (AX)(ii-b) | all (h0, g0) with g0 (16 h0 + g0) != 0, stage 9 (M31, two checkers) | all (h0, g0), two primes | line 16 h0 + g0 = 0: s1 = 0. M31 LD: lift B verified (target D_B, degree 427, not a power of h0); lift D done, its check and gcd with D_B running (29623469, 24 h; the 6 h attempt timed out); C, E gave nothing in 11.5 h |
| (AX)(ii-a) | chart nr2 = 0 on h0 = 0: nr2 = 0 => ni2 = 0 for all g0 != 0, stage 10 (X37 certificate, ACCEPTED); g0 = -8 h0 != 0: nr2 = nr3 = 0 => ni2 = 0, stage 9 (X37) | second target: nr2 = 0 => ni2 = 0 for ALL (h0, g0), g0 != 0, stage 10, two primes (X37; referee reran both primes, M35 engine on two slices and on h0 = 0); first target nr2: 79 exact rational slices at stage 10 (M31) and 21 further slices, line 8 h0 + g0 = 0 (AXP2b, stage 10), point (0, 6); independent engine (M40, pointwise stage 10 at every chart-B point): chart nr2 = 0, ni2 != 0 is non-empty at stage 9 on 6 lines (a curve E_q, degree 336 on g0 = 6) and empty at stage 10 there, two primes; census (M41, stage 10): nr2, ni2 in the radical at every F_p-point with g0 != 0 of F_p^2 at the 25 primes 37-157, and of the lines h0 = 0, 16 h0 + g0 = 0, g0 = h0, g0 = 3 h0 at the 32 primes 211-397: E_10 has no F_p-point there; on h0 = 0 stage 9 fails at finitely many g0 (hits at 8 of 15 primes), all unit at stage 10 (K7); on h0 = 0 over the closure (M41 CEN3, chart u = g0^2): stage-9 eliminant of degree 1316 in u, stage 10 with it appended unit at 65521 and 32003, so E_10 (nr2; ni2 by X37's chart B) does not meet h0 = 0 (CLAIM, two primes, two engines: `qslib.engines.axis` agrees at both; `rounds/R8/cluster_out/M41_CEN3/`) | first target nr2 (no jet with nr2 != 0) with (h0, g0) symbolic: X37 AX11R (stage 11, h0 g0 != 0, job 29607521); on h0 = 0: decided mod two primes by two engines (M41 CEN3; AXP2h had no answer in 7.8 h), over Q open; over Q for h0 != 0. With AX11R, (ii-a) holds at nominal stage <= 11 |
| (AX)(i) | one point (h, g, s) = (1, -2, 3/2), in X29's model and in the M31 model (M43 Prop 1: certificate 1 = sum a_i g_i, flint + Singular checkers, rerun by the referee) | 34 slices; census (M41, stage 10): unit at every F_p-point with g0 s0 != 0 of F_p^3 at the 11 primes 31-73 (guard loci h0 = 0, s0 = -2 h0 included); line (h0, g0) = (1, -2), all s0 != 0, stage 10 (unsplit CORE10 + guard): `[1]` at 65521 and 65519, M50's core at both primes (second writer: referee); calibrated controls on that line (stage-9 chart B: 1837 points; stage 9 + core[5]: 6024 points) (`swarm/M51/REVIEW.md`) | (h0, g0, s0) symbolic (M25 AX, M27 AXP1: undecided after 24 h; reruns cancelled 18 Nov); CORE10 by direct F4 (M51): chart Q = 0 decides lines, but no plane in 3 GB (h0 = 3: F4 degree-14 wall, also after the referee's rescaling); the unsplit core (chart Q != 0) fails on a coordinate line; no cluster job (K18); guard locus h0 = 0 (AXh0; M51's h0 = 0 core, 41 equations in 12 unknowns: degree-12 wall at 3 GB); s0 = -2h0, 8h0 = g0 and 16h0 + g0 = 0 are not guards of CORE10 (pivots constant x h0^a g0^b s0^c) and need no separate run once CORE10 is decided (AXm2h: no answer in 22 h in M25's form); generic validity over Q: PROVED (computer-assisted; (c) on two engines, see below): (AX)(i) at stage 10 holds for all complex (h0, g0, s0) outside a proper Zariski-closed subset Z of A^3 defined over Q (Z contains h0 g0 s0 = 0; Z is not explicit) (M42 Lemma 1 + M43 Lemma 2 with (a) exact; M46 Theorem 1, Lemma E, Theorem 2 ACCEPTED; condition (O) at O* exact: M49 cluster certificate OCERT, dim D_7(I(p)) >= 38 over Q(h0, g0, s0), checked by two independently written verifiers, and L(O*(p0)) = 17 over Q) (`swarm/M49/REVIEW.md`). (c) on two engines: CORE10 (qexp + M43 elimination, exact) and M50 (independently written Cartesian exporter e50 + own Singular elimination over Q(h0, g0, s0), exact, rerun by the referee): the same triangular elimination in CORE10's order, all 18 pivots constant*h0^a g0^b s0^c (16 monomials identical, a6v and nr6 differ by powers of g0), s6v free, 19 polynomials; M50's is valid where h0 g0 s0 (8h0 - g0) != 0, CORE10's where h0 g0 s0 != 0. The two raw systems (9 points) and the two cores (stage-9 ideal, stage-10 span modulo it; 12 points) agree at sample points mod 4 primes (CLAIM); OCERT reads CORE10's polynomials, so their identity with M50's core is CLAIM. Common to both engines: M25 Lemma 1 and the dictionary of M25 Lemma 3 (checked from first principles by M50), python-flint (`swarm/M50/REVIEW.md`). (a) and the core that OCERT reads are in the M31 model (exporter qexp); M40's stage-9 test (R_A) decides (i) on 20 slices but fails at (1, 3, 39) mod 53 (one small prime): not an all-parameter route |
| (AX0)(ii) simple zero | none | h symbolic, stage 10, two primes; h = 0 locally (stage 9 is NOT enough: 1554 exceptional h at 32003) | Q |
| (AX0)(i) simple zero | one slice (stage 9, M34) | stage 10, g_1 promoted to a parameter (M48 core: 17 equations in 3 unknowns, pivots constant x monomial in h, s, g_1): lines s = 1, s = 2 (h, g_1 symbolic), h = 1 and the guard locus h = 0 ((s, g_1) symbolic) mod 65521 and 65519; (h, s, g_1) symbolic: chart Q = 0 `[1]` at 65521 and 65519 (C10SYM); census: no (h, s) in (F_p^*)^2 with a stage-10 jet at p = 101-113 (27,924 points). Stage 9 is NOT enough (exceptional curve in (h, s), census) (`swarm/M48/REVIEW.md`) | (h, s, g_1) symbolic: chart Q != 0 at 65521 (29629338), then at 65519; Q |
| (AX0_2) double zero | none | (i) and (ii), h symbolic, stage 10, two primes, h != 0 | h = 0; Q |
| (AX0_M), M = 3..5 | none | slices (M34) | parameters |
| (AX_p) pressure | none | stage 11, isolated points: (i) on 5 slices at both primes (incl. h^ = 0 and 16 h^ + g0 = 0) and at s0 = -35/12 on 16 h^ + g0 + 8 s0 = 0 (65521, M47); (ii-a) nr2, ni2 on 3 slices at both primes (one on 16 h^ + g0 = 0; the slice h^ = 0 timed out at 6 h). Stage 10, coordinates h^ = h0 + (p0 + l0)/2, c0 = p0 + l0 (M47, refereed): (ii-b) and the second target of (ii-a) (chart B: nr2 = 0 => ni2 = 0) on the whole (c0, p0)-plane at (h^, g0) = (13/12, 6) (both primes; referee: export regenerated and equal to M35's engine at random points, own Singular elimination agrees) and at h^ = 0, -3/8, -3/16, 2, 15/2, -3/2 with g0 = 6 (65521; one point on each of h^ = 0, 16 h^ + g0 = 0, 32 h^ + g0 = 0); chart B on the whole h^-line (g0, c0, p0) = (6, 1/6, 1/2) (65521; cluster PB + six pivot points) and on the lines h^ = t g0 (t = 5/4, 1/3, -1/4, 1) at (c0, p0) = (1/6, 1/2); (ii-b) on the (h^, g0)-plane at (c0, p0) = (1/6, 1/2) off h^ g0 (16 h^ + g0) and two pivot curves (65521). Stage 9 is not enough ((ii-b): 16 p0 on a line; chart B: 100 of 101 F_101-points of an h^-line). Engine = Cartesian residuals through level 10 (referee M35) | all four parameters at stage 10: M47 G4 (interpolated export; step 2 at 65521 29639442, at 32009 29639453; guard loci G4G 29639443); chart B on the (h^, g0)-plane: no answer at 71 GB / 10000 s, F4 degree 16 (PB); (i) on lines (I11s, I11c); first target of (ii-a) after vacuum AX11R; Q |
| (P_G), (U), (S), (S0), (R*) | (S) one second jet for all values of its parameter; (S0) 20 slices; (R*) 40 second jets | slices (guide Table 5) | free parameters; superseded by (AX0) where W has a zero of order <= 5 on the line |
| (AXG'_9) | FALSE: real stage-9 axis-type jets with strain, W != 0 (exact certificate) | - | (M36) |
| (AXG_10) | none | M32 G9c/G9d (fixed rational second jets) `[1]` at stage 9, but these miss M36's 3-fold Y' | M37 TS10e/TS10h/TS9e/BS10 queued (2-parameter slices meeting Y') |

## Open questions (guide Sec. 7 numbering)

- Q2 proof of (AX): see table. Mechanism (M40 Theorem 2, ACCEPTED): at the crossing the odd second-jet velocity is
  (q + 4hs, -q + (g - 4h)s), q = 2 nr2, and stage 10 forces it into Pi(y) = (dP, du11)(odd part of T_y N_9); this gives
  (i) and the nr2-half of (ii-a) wherever the invariant stage-9 jets are transversally rigid. The stage-9 statement (R)
  fails at exceptional parameters (E_q for (ii-a), two primes; one point for (i), mod 53), where stage 10 still holds
  (K7). Real zeros of det M: open. Generic validity of (AX)(i) at stage 10: proved, computer-assisted ((c) on two engines, CORE10 and M50; identity of the two cores CLAIM mod p) (M46 + M49 OCERT + M50, refereed); the exceptional set Z is not explicit, so (i) for ALL parameters, which Theorem 1 needs, stays open, as do the guard loci and (ii-a), (ii-b); the h0 = s0 escape of the stage-9 core goes to the cusp z5 with sigma = (9g0 - 4h0)/(24 g0 h0^4)(s0 - h0)^2 + ... (exact leading order + IFT, M46 Prop. 5); stage 10 has no escaping branch at that order. Exceptional sets E_10 of (i), (ii-a): no F_p-point at any tested prime (M41, CLAIM). Heuristic reading: no component defined over Q; one generic Galois orbit would be missed with probability ~4e-6 ((ii-a)) resp. ~0.4 % ((i)); orbits with a rarely-fixing Galois action are not excluded.
- Q3 crossing with W = 0: done as Theorem A0 for zeros of order <= 5 with h(x0) != 0; open: order >= 6, h(x0) = 0
  with M >= 2, g == 0 on the line. (AX0) at stage 10 for the simple zero: (ii) mod p all h; (i) mod p on lines, h = 0 and chart Q = 0
  for all parameters (M48), chart Q != 0 on the cluster.
- Q4 pressure: reduced to (AX_p) (M35, refereed: Lemma F_p, Theorem A_p ACCEPTED); (AX_p) mod p at isolated points, and at stage 10 for (ii-b) and the second target of (ii-a) on whole (c0, p0)-planes at seven (h^, g0) and on lines (M47); no statement for all parameters yet (M47 G4 pending); W = 0 crossings and C(p_axis) = 0 not covered.
- Q5 general case far from symmetry: is there a real stage-10 jet with strain at a point of U? Open. Numerical
  search (M38 + cluster MS10a: 142k runs) found none; coverage about 40 % of the basin mass; planted isolated zeros
  with small basins (5 of 20) were never hit, so isolated zeros are not excluded. MS10u (umbilic start mode, 121k runs):
  no zero either; MS10w (weaker walls, 110k runs): no zero, its lowest values unconverged near W0 = 0.
- Q6 exceptional symmetric data (X22, X23, X26); Q7 finite trigonometric degree >= 3 (M28); Q8 near-axis closed
  non-planar curves at third order (M23, X28, X30, X31); Q9 cases outside every theorem (degenerate axis with
  u.B = 0, class (c) away from certified seeds, non-analytic fields, shells without axis).

## Early constructions (rounds 1-3)

Exact non-symmetric toroidal equilibria exist (refs: Landreman; Issan et al.; López vacuum field) but none tested is
quasisymmetric; exact QS but not answers: a helical equilibrium (symmetric) and a sheared theta-pinch (isodynamic, open
lines). Details: `reports/quasisymmetry.tex`, `KNOWLEDGE.md`.
