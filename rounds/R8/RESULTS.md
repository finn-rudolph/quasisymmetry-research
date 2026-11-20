Last updated 2026-11-20 08:43 by the drafter of the round-8 results (Claude Opus 5.5)

# Round 8: what the project knows (consolidated statement, draft for the referee)

Grades in the words of `rules/COMMON.md`: proved / exact / CLAIM / numerical / heuristic; referee grades ACCEPTED,
accepted in outline, CLAIM, rejected. "mod p" names its primes. A result on slices, lines or sample points is not a
result for all parameters. The terse table behind this file is `rounds/R8/STATUS.md`; where it and a lane's
`REVIEW.md` differ, this file follows the REVIEW. State of the cluster: 20 Nov 08:30.

## 0. Setting

**The problem** (`PROBLEM_STATEMENT.md`). Find a field B and a pressure p on a solid torus with (curl B) x B = grad p,
div B = 0, flux surfaces nested tori around one closed axis, |B| quasisymmetric in the Boozer sense
(B = B(psi, M theta_B - N phi_B), not constant on the surfaces), and no continuous Euclidean symmetry; or prove that
none exists. Neither is known. Round 8 worked almost only on the vacuum, stellarator-symmetric case.

**The reduction chain.** A quasisymmetric field has a symmetry field ("witness") u with [u, B] = 0, div u = 0,
u.B = 1; the field is Euclidean-symmetric when u can be taken Killing (`reports/guide.tex`, Sec. 1-2). With stellarator
symmetry the half-turn line l meets the magnetic axis at a point x0. On l the field equations become ODEs for a few
line functions (M25, accepted in outline), and Lemma F (M27, ACCEPTED) is unique continuation from x0: if the strain s
and U (the second derivative of u along l, in complex form) vanish to second order at x0, they vanish on l; then u is
Killing (M22, M24), which contradicts nested tori. So everything reduces to a finite statement about the Taylor
coefficients of order <= L ("stage-L jets") of (B = grad chi, u) at x0: finitely many polynomial equations over Q in
the jet coordinates, with two to five real parameters. Which statement depends on the configuration at x0:

- elliptic axis (then W(x0) != 0, W = 2 g0): **(AX)**, stage 10, parameters (h0, g0, s0) (definition:
  `swarm/M27/theorem.md` Sec. 3, Remark 3; guide Statement `st:AX`) -> Theorem 1;
- W restricted to l has a zero of order M at x0 (possible only for a degenerate axis): **(AX0)** for M = 1, **(AX0_2)**,
  **(AX0_M)** for M = 2..5 with h(x0) != 0 (`swarm/M34/theorem.md` Sec. 3, 5; used at stage 10, see 2.1) -> Theorems
  A0, A0^(M);
- with pressure: **(AX_p)**, parameters (h0, g0, s0, p0, l0) (`swarm/M35/theorem.md` Sec. 5) -> Theorem A_p
  (conclusion: axisymmetry);
- degenerate axis in general: Theorem B with five statements at generic points of l (`swarm/M26/stellarator_vacuum.tex`;
  guide Table `tab:statements`);
- no stellarator symmetry: Theorems G, G* with pointwise statements at axis points (`swarm/M32/`, `swarm/M37/`).

**No proof here has been read by a human.** All referees are AI agents. Every "exact" result is computer-assisted:
a polynomial identity over Q (a Nullstellensatz-type certificate D = sum C_i F_i) checked by two programs
(python-flint and Singular), plus hand arguments read by an AI referee. Every exact (AX) result is relative to
M31's exporter `qexp` of the M25 line system (its c-jet elimination, Fact E, accepted in outline); every exact (AX0)
result is relative to X29's exporter with M34's driver. For both, a second, independently written exporter agrees
only at sample points mod p (M50's e50; M35's adapted-variable engine).

**Notation for (AX)** (M27 Remark 3; M31 `theorem.md` 1.1). Normal form k0 = 1; parameters h0 (turning rate of B
along l), g0 != 0 (W = 2 g0), s0 (strain at x0). Unknowns include s1 (s = s0 + s1 X + ...) and n_j = nr_j + i ni_j
(u restricted to l, normalised: m = 1 + pX + n2 X^2 + n3 X^3 + ..., so U(x0) = 2 n2). (AX) says: every stage-10
solution has (i) s0 = 0; (ii-a) if s0 = 0 then n2 = 0; (ii-b) if s0 = n2 = 0 then s1 = 0 and n3 = 0. The project
splits (ii-a) into the **first target** (no jet with s0 = 0 and nr2 != 0) and the **second target** (s0 = nr2 = 0
implies ni2 = 0). (AX) asks only about real jets; every result below is over C, hence stronger.

**What round 8 changed, in one paragraph.** Of the three parts of (AX), (ii-b) and the second target of (ii-a) became
exact over Q for all parameters; (i) became exact for generic parameters (outside an inexplicit proper algebraic set).
Two finite hypotheses of the degenerate-axis theorems became exact over Q: (AX0)(ii) for all h, (AX0_2) for all
h != 0. The open finite inputs are now the first target of (ii-a) (two parameters; mod p one of two charts done on the
plane, unrefereed, the other on the cluster), (AX)(i) and (AX0)(i) (three parameters each), and (AX_p). The structural
picture from the computations: one-parameter statements lift to Q in minutes to hours, two-parameter statements lift
too (K67), and with three parameters no plane is decided even mod p (K63, K70).


## 1. Theorem 1 (elliptic axis, vacuum, stellarator-symmetric)

**Statement** (guide Theorem `thm:main` = M27 Theorem A with M24, M26). Let Gamma be an embedded closed C^2 curve,
sigma the half-turn about a line l with sigma(Gamma) = Gamma. Assume (AX). Then there is no pair (B, u) near Gamma with
curl B = 0, div B = 0, sigma_* B = -B; u in C^2, div u = 0, [u, B] = 0, u.B = 1; B != 0 tangent to Gamma and u parallel
to B on Gamma; transverse Hessian of psi (grad psi = B x u) definite. Boozer-form fields are covered when the surfaces
near the axis are nested ellipses to leading order, iota != N/M on the axis and the Boozer symmetry vector extends C^2
to the axis (M26 Remark 14, Cor. 60, Remark 61).

**Implication: proved in outline**, unchanged in round 8. Lemma F ACCEPTED; Theorem A ACCEPTED as an implication
(`swarm/ORCH/referee_round3.md`, M27); its input, M25's line system (Lemma 1, Props. 2, 4, 5), is accepted in outline
(referee_round3, M25). With (P_G) + (U) + (S) in place of (AX) the implication is ACCEPTED (M26 Theorem A / 57), but
those statements have four parameters and only slice evidence.

**Finite hypothesis (AX)**, stage 10:

- **(ii-b): exact over Q for every complex (h0, g0) with g0 != 0** (ACCEPTED, computer-assisted). Off the line
  16 h0 + g0 = 0 already at stage 9: M31 Theorem 1 (charts A, B, C, two checkers; referee_round3 M31). On the line,
  h0 != 0: M54 (reduction SLP from the 50 raw stage-10 conditions to M31's five polynomials, two certificates over
  Q[h0] with gcd of the denominators h0^7, n3 by M31 Theorem 1'; `swarm/M54/REVIEW.md`). Stage 9 does not decide the
  line (<= 248 exceptional h0 mod p). Missing: nothing beyond the trust base (Sec. 0).
- **(ii-a), second target: exact over Q for every complex (h0, g0) with g0 != 0** (M57 Theorem 2, ACCEPTED,
  computer-assisted; `swarm/M57/theorem.md`, `REVIEW.md`). X37's chart (jets scaled by B = s1 + ni2 != 0), three
  certificates over Z[h0, g0]; each leaves a curve D'_k = 0 (D'_1 irreducible of degree 161); Lemma C shows the three
  curves have no common point with g0 != 0 (exact local intersection bounds plus one resultant mod p, by a
  specialisation argument); h0 = 0 by X37's certificate (ACCEPTED); 16 h0 + g0 = 0 by the stage-5 row. Trust base
  also includes X37's chart construction (read by X37's referee). Supersedes X37's two-prime plane result and M53's
  exact line g0 = 6. Missing: nothing beyond the trust base.
- **(ii-a), first target: mod p in part, not exact.**
  - Over Q: nothing proved. M31's 79 rational slices (msolve over Q and mod 65521) are graded CLAIM (referee_round3
    M31; STATUS calls them exact).
  - Refereed CLAIMs: census (M41): no stage-10 jet at any F_p-point with g0 != 0 of F_p^2 for the 25 primes 37-157,
    nor on the lines h0 = 0, 16 h0 + g0 = 0, g0 = h0, g0 = 3 h0 for the 32 primes 211-397 (`swarm/M41/REVIEW.md`).
    21 further slices.
  - Unrefereed CLAIMs: line 8 h0 + g0 = 0: nr2, nr3, ni2 `[1]` at 65521 and 32009 (AXP2b, round-7 job;
    `rounds/R1-R7/JOBS.md` 18 Nov 07:20-07:50; no referee verdict found). h0 = 0 over the closure at 65521 and
    32003: stage-9 eliminant (degree 1316 in u = g0^2) appended, stage 10 `[1]`, and the same with a second engine
    (`qslib.engines.axis`) (M41 CEN3, run after M41's review; `rounds/R8/JOBS.md` 19 Nov 05:24-06:28,
    `rounds/R8/cluster_out/M41_CEN3/`). M52 IIA10 (split symbolic
    core with guards h0, g0, 8 h0 + g0; the part nr2 != 0 split into chart B, L' = 0, and chart AN, L' != 0):
    chart B `[1]` on the whole (h0, g0)-plane at 65521 and 65519; chart AN `[1]` on the line h0 = 1 at both primes,
    so the first target holds on h0 = 1 mod two primes (`swarm/M52/result.md`, `rounds/R8/cluster_out/M52_IIA10/`).
    **M52 is not refereed.**
  - Pending: plane chart AN at 65521 (job 29648037) and 65519 (29771257). Both `[1]` would give the first target mod
    two primes for all (h0, g0) with g0 != 0 (with h0 = 0 from CEN3 and 8 h0 + g0 = 0 from AXP2b).
  - Dead: X37's AX11R (stage 11, chart nr2 != 0, the plane, 65521): no answer in 23 h at 130 GB (addendum in
    `swarm/X37/REVIEW.md`).
  - Missing: chart AN at two primes; a referee of M52 and of CEN3; exactness over Q (route: K67, measure the
    certificate degree first; `swarm/M57/REVIEW.md` Open ends).
- **(i): exact for generic parameters, mod p on lines, open for all parameters.**
  - Over Q at one point, (h0, g0, s0) = (1, -2, 3/2) (X29's model; M31's model by M43 Prop. 1, ACCEPTED).
  - **Generic validity: proved, computer-assisted**: (i) at stage 10 holds for all complex (h0, g0, s0) outside a
    proper Zariski-closed set Z of A^3 defined over Q; Z contains h0 g0 s0 = 0 and is not explicit. Chain: M42 Lemma 1
    and M43 Lemma 2 (ACCEPTED as conditionals) reduce it to (a) the exact slice at p0 = (1, -2, 3/2), (b10) no point at
    infinity over p0 of the closure of the stage-10 family, (c) monomial pivots for the 18 eliminated unknowns; M46
    Theorem 1, Lemmas R, E (ACCEPTED) clear every point at infinity except one orbit O*, where (b10) follows from a
    lower bound (O) on an embedded length; M49's certificate OCERT gives (O) exactly (dim D_7(I(p)) >= 38 over
    Q(h0, g0, s0), L(O*(p0)) = 17; two verifiers; ACCEPTED); (c) is computed by CORE10 and by M50's independent
    exporter with its own Singular elimination (ACCEPTED). One link stays CLAIM: OCERT reads CORE10's polynomials,
    whose identity with M50's core holds at 12 sample points mod 4 primes. `swarm/M49/REVIEW.md`, `swarm/M50/REVIEW.md`
    (whose referee also offered the wording "proved given (c)").
  - mod p (refereed CLAIMs), every point with h0 g0 s0 != 0 of the line, over the closure: (1, -2, t) at 65521 and
    65519, two cores (M51); (t, -7, 2), (3, t, 2), (3, -7, t), (3+5t, -7+2t, 2+11t) at 65521 and 65519, stages 10 and
    11, three cores, two writers (M60 and its referee). Census (M41): every F_p-point with g0 s0 != 0 of F_p^3 for the
    11 primes 31-73, h0 = 0 included. Slices: 150 random rational (M31) and 34 (M25, M27).
  - Not decided: any plane, even mod p (Sec. 5); h0 = 0 symbolically (a guard of every core; round-7 job AXh0
    no answer in 22 h at 70 GB; M51's h0 = 0 core walls at 3 GB). s0 = -2 h0, g0 = 8 h0, 16 h0 + g0 = 0 are not guards
    of CORE10 and need no separate run (`swarm/M51/REVIEW.md`).
  - Missing: (i) for all parameters mod p, then over Q; equivalently, an explicit Z and a decision on it.

## 2. The other main statements

### 2.1 Degenerate axis: Theorem B, Theorem D, Theorems A0 and A0^(M)

Setting (M26 Theorem B, guide Theorem `thm:mainB`): as Theorem 1, but u in C^infinity and only "regular nested flux
surfaces about Gamma" (psi != psi(Gamma), grad psi != 0 off Gamma); the axis may be degenerate, so W may vanish at x0.

- **Theorem B**: (P_G) + (U) + (S) + (S0) + (R*) => no such field. Implication ACCEPTED (referee_round3 M26; the jet
  models of stages 6-11 were not re-implemented by the referee). The five statements: slices only (guide Table 5;
  (S0) exact on 20 slices). Unchanged in round 8.
- **Theorem D** (M34 Sec. 7; ACCEPTED as an implication on M27's footing, so in outline): at a crossing x0, by the
  order of W restricted to l: no zero -> (AX); simple zero -> (AX0); order M = 2..5 with h(x0) != 0 -> (AX0_M);
  otherwise (order >= 6, M >= 2 with h(x0) = 0, W = 0 on l near x0) the statements of Theorem B. A field escapes the
  pointwise statements only if this happens at both crossings.
- **Theorem A0** (simple zero): implication ACCEPTED (referee_round3 M34) on M27's footing (M25 in outline): proved
  in outline. Round 8 restated it at stage 10, because (AX0) at stage 9 is false ((i) on a curve, CLAIM; (ii) at 1554
  values of h mod 32003); the proof is unchanged (`swarm/M48/REVIEW.md`). `swarm/M34/theorem.md` still says stage 9.
  - **(AX0)(ii)** (s = 0 => s' = 0 and U = U' = 0 at x0; parameters h, g_1 != 0): **exact over Q for every complex h**
    at stage 10 (M55, ACCEPTED, computer-assisted; a chain of four one-parameter certificates, link 1 built on the
    cluster and checked there by the referee's own checker, REVIEW addendum; h = 0 by five point certificates).
  - **(AX0)(i)** (no jet with s != 0; parameters h, s, g_1 with s g_1 != 0): **mod p only.** M48 (refereed CLAIM):
    with g_1 promoted to a parameter, a core of 17 equations in 3 unknowns; lines s = 1, s = 2, h = 1 and the locus
    h = 0 at 65521 and 65519; chart Q = 0 `[1]` for all (h, s, g_1) at 65521 (refereed) and 65519 (job log, not
    refereed); census at 101-113. Pending: chart Q != 0 at 65521 (job 29629338, msolve cap about 13:30 on 20 Nov), then
    65519. Missing: that chart; exactness (three parameters: no method yet).
- **Theorem A0^(2)** (double zero, h(x0) != 0): implication ACCEPTED (M34, Theorem A0^(M)) on M27's footing: proved in
  outline. Its finite input **(AX0_2) at stage 10 is exact over Q for every complex h != 0**: (ii) M53 Theorem 2
  (chain of six one-parameter certificates), (i) M59 Theorem 2 (three certificates over Z[h, s], the shared curve
  C7 = (3h - 4s)(4h + 3s)(32h^5 + 32h^3 + 48h^2 s + 3s) closed by six line certificates, Lemma C); both ACCEPTED
  (`swarm/M53/REVIEW.md`, `swarm/M59/REVIEW.md`). So this case has **no open finite input**: a computer-assisted,
  in-outline proof relative to X29's exporter. It is the only such case; it covers degenerate axes only.
- **(AX0_M), M = 3..5** (stages 13, 16, 19): slices only (M34). M58 on them was not launched (the user declined after
  its prior-art check rated it low value).

### 2.2 Theorem A_p (pressure)

- **Statement** (M35 Sec. 5): a real-analytic stellarator-symmetric equilibrium with C(p) != 0 and an axis-type point
  with F' != 0, W != 0; with (AX_p) the witness is Killing; with a closed analytic sigma-invariant axis with definite
  transverse Hessian of p (M26 Theorem 65), the equilibrium is axisymmetric.
- **Implication**: ACCEPTED as an implication, Lemma F_p ACCEPTED, on inputs accepted in outline (M35 Prop. 1, the
  pressure line system; M26's pressure section) (`swarm/M35/REVIEW.md`, refereed at the start of round 8). Not covered:
  W = 0 crossings, C(p_axis) = 0.
- **(AX_p)**: nothing exact. Parameters h^ = h0 + (p0 + l0)/2, c0 = p0 + l0, g0, p0 (and s0 for (i)) (M47).
  - Refereed CLAIMs (`swarm/M47/REVIEW.md`): at stage 10, (ii-b) and the second target of (ii-a) on the whole
    (c0, p0)-plane at (h^, g0) = (13/12, 6) (65521, 32009) and at six more points (h^, 6) (65521); the second target
    on the whole h^-line (g0, c0, p0) = (6, 1/6, 1/2) (65521). At stage 11, (i) on 5 slices (two primes; M35 REVIEW
    addendum) and one more point (65521), (ii-a) on 3 slices (two primes).
  - Unrefereed CLAIMs (job logs, `rounds/R8/cluster_out/M47_G4/`, `M47_G4G/`): with all four parameters symbolic, the
    interpolated export passed its check; (ii-b) s1 = 0 off g0 (16 h^ + g0) and the chart ni3 `[1]` at 65521 and 32009;
    on the guard loci, h^ = 0: (ii-b) and the second target `[1]` at both primes; 32 h^ + g0 = 0: (ii-b) `[1]` (chart
    nr3 with non-structural guards); 16 h^ + g0 = 0: charts nr3, ni3 `[1]`, s1 and the second target no answer.
  - No answer: the chart nr3 of (ii-b) and the second target of (ii-a) with h^ symbolic (F4 degree 16, 31-71 GB);
    (i) on two lines at stage 11 (36-103 GB). The h^ direction is the wall (K61).
  - Missing: all of (AX_p) for all parameters; (AX_p) contains vacuum (AX), so (i) waits for (AX)(i).

### 2.3 Theorems G and G* (vacuum, no stellarator symmetry)

- **Theorem G** (M32): assume (AXG'_L) for some L. If a vacuum field with a normalised C^2 witness has a closed axis
  Gamma on which W is not identically 0, then Gamma is a round circle and the transverse Hessian of psi is indefinite
  where W != 0; in particular there is no closed elliptic axis. (AXG'_L): every real stage-L jet at an axis-type
  point with W(0) != 0 has zero strain or a second jet of stellarator-symmetric type (M32 `theorem.md` l. 118-121).
  Implication ACCEPTED (referee_round3 M32).
- **Theorem G*** (M37): for closed axes, (A*_L) suffices: no real stage-L jet at an axis-type point with W(0) != 0,
  nonzero strain S and A = 0, where A = kappa^2 D(|S|^2/kappa^2) at the point (M37 `theorem.md` l. 285-290).
  Implication ACCEPTED (referee_round3 M37). (A*_L) follows from (AXG_L) (no symmetric-type exception), not from
  (AXG'_L), and it contains (AX)(i) at stage L.
- **Hypotheses**: (AXG'_L) is false for L <= 9 (M36: certified real stage-9 jets, ACCEPTED); (A*_9) is false
  (M32's real invariant stage-9 jets). (AXG_10), (A*_10): open, float evidence only; round-7 cluster slices TS10e, TS9e
  meeting M36's 3-fold gave no answer in 22 h (149-261 GB), TS10h and BS10 were cancelled (19 Nov). No lane worked on
  this in round 8.

### 2.4 Near-symmetry rigidity; Theorems Q, K2

- Rigidity near regular symmetric points (X15 vacuum, X18 with pressure: ACCEPTED; X25 global corollary and Solov'ev:
  ACCEPTED; X26 generic tokamak-like equilibria: ACCEPTED, parts in outline; referee_round3). A solution whose stage-L
  jet (L >= 6) at some point is close to a regular symmetric jet is symmetric near that point; regularity certified
  exactly at three seeds for L = 9, 10, 11. Exceptional symmetric data exist (Q6). Unchanged in round 8.
- Theorems Q, K2 (M28, ACCEPTED): symmetry orbits in parallel planes or on concentric spheres, or of trigonometric
  degree <= 2 in the flow time, force axisymmetry. Unchanged.

### 2.5 Round-8 side results

- **M40, the mechanism behind (AX)(i) and the nr2-half of (ii-a)** (`swarm/M40/REVIEW.md`). Theorem 2 (ACCEPTED): if
  an invariant stage-9 jet y extends to a stage-10 jet, the odd velocity v(y) = (q + 4hs, -q + (g - 4h)s), q = 2 nr2,
  lies in a space Pi(y) computed from the stage-9 tangent space. Theorem 3 (ACCEPTED as an implication): a stage-9
  condition (R) on the invariant jets implies (i) and (ii-a). (R) holds on 20 slices (CLAIM, two primes) but fails at
  exceptional parameters where stage 10 still holds: on a curve E_q for (ii-a) (two primes, two engines), at
  (1, 3, 39) mod 53 for (i) (one small prime). A filter, not an all-parameter route (K7, K28).
- **M41, censuses over F_p** (`swarm/M41/REVIEW.md`): results in Sec. 1 (CLAIM). Sign symmetry of all (AX) exports
  under (h0, g0, s0) -> -(h0, g0, s0): ACCEPTED (exact). Reading (no component of the exceptional sets defined over Q;
  a generic Galois orbit missed with small probability): heuristic.
- **M56, real zeros of det S** (`swarm/M56/REVIEW.md`). On real invariant stage-9 jets over (h, g) = (1, 6) the Schur
  complement det S vanishes at s = 0.97463796... and 0.81490899... (ACCEPTED: Krawczyk on M40's model over Q; second
  engine numerical at 2000 bits). So real transversal rigidity is false and no sign statement for det S gives (i).
  At both jets v is not in Pi (accepted in outline: uses rank C = 26, computed), so stage 10 still excludes them.
  About 12 further crossings: numerical. Open: (R_A) over R, a real-curve problem with no known method.
- **M42-M50, generic validity of (AX)(i)**: Sec. 1. Side result: the stage-9 escape on h0 = s0 goes to the cusp z5
  with sigma = (9g0 - 4h0)/(24 g0 h0^4)(s0 - h0)^2 + ... (M46 Prop. 5, ACCEPTED).
- **M44, (W) side question** (`swarm/M44/REVIEW.md`; weak QS on closed-line surfaces, not the Boozer form): at the
  straight-axis corner of L2's closed-line (W) branch, a first-order bending (m = 1, A0 != 0) of an axisymmetric
  B_phi = 0 base whose B0 is non-constant with a critical point fails at order r^5: ACCEPTED (computer-assisted,
  certificates over Q). At inflection points: CLAIM (three primes). Open: g'g'' != 0 throughout, constant B0,
  B_phi != 0, A0 = 0 or m >= 2, finite c_a. Says nothing about a torus at finite N.
- **M45, linear one-torus test** (`swarm/M45/REVIEW.md`). At an axisymmetric flux torus, mode k != 0, the linearised
  one-torus system is a regular 5-dim ODE along the poloidal circuit; up-down symmetry puts kernels in codimension one
  (Lemmas 1-4 ACCEPTED). Solov'ev c = 2: injective on generic tori for 2 <= k <= 9 (numerical; corollary accepted in
  outline); exceptional tori with non-Killing kernels (k = 2: numerical to 1e-31, three engines), none extends to the
  second neighbourhood (float64). Not a route to Q5 (K48).

## 3. What a nonexistence proof in the elliptic-axis case still needs

For Theorem 1 (vacuum, stellarator symmetry, elliptic axis); pressure needs Theorem A_p and (AX_p) instead.

| # | Item | Evidence now | Next step |
|---|---|---|---|
| 1 | M25's line system (input of Theorem A) | accepted in outline | full read of M25 Lemma 1, Props. 2, 4, 5 |
| 2 | exporter `qexp` (Fact E), under every exact (AX) result | in outline; e50 agrees at samples mod p | exact comparison |
| 3 | (AX)(ii-b), all g0 != 0 | exact (ACCEPTED) | - |
| 4 | (AX)(ii-a) second target, all g0 != 0 | exact (ACCEPTED) | - |
| 5 | first target, h0 g0 (8 h0 + g0) != 0 | chart B `[1]` at 2 primes, AN pending; unrefereed | AN; referee; K67 |
| 6 | first target on h0 = 0 | 2 primes, 2 engines; unrefereed (CEN3) | referee; K65 (one parameter) |
| 7 | first target on 8 h0 + g0 = 0 | `[1]` at 2 primes (AXP2b, round 7) | K65 |
| 8 | (AX)(i), generic (h0, g0, s0) | proved, computer-assisted; one CLAIM link (Sec. 1) | identity of the cores |
| 9 | (AX)(i), all parameters | 5 lines at 2 primes, census, 150 + 34 slices; no plane | a new formulation |
| 10 | (AX)(i) on h0 = 0 | census only | a symbolic run or a line method |
| 11 | (AX)(i) over Q | one point; generic validity | a lift method for 3 parameters |

## 4. Methods and tools from round 8

- **K65, one-parameter certificates over Q** (`swarm/M53/cert_line.py`; M54, M55). A statement `[1]` mod p on a line
  lifts to D(t) = sum C_i F_i over Q[t]: support from one Singular lift mod p, pivot columns fixed at one point, power
  series mod many primes, Pade and CRT, exact checks by flint and Singular, then gcd of D over two column orders.
  Chains certify vanishing coordinates one at a time. Large links need the cluster and a per-entry rational
  reconstruction (`swarm/M55/recon_fast.py`); a third check by evaluation needs no cluster-size tool.
- **K67, two-parameter certificates plus Lemma C** (`swarm/M57/biv_cert.py`, `recon_biv.py`; M59). As K65 with series
  on vertical lines and interpolation; each certificate leaves a curve; three column orders, then exact lower bounds of
  local intersection numbers at the shared boundary points plus one resultant mod p exclude every common point (the
  specialisation runs in the safe direction). About 1-6 core-hours per plane.
- **K70, weighted F4 by Kummer substitution** (`swarm/M60/`). msolve has only DRL; substituting x_j -> y_j^(w_j) for
  the unknowns gives a weighted order and leaves `[1]` unchanged (K[y] free over K[x]; ACCEPTED). Lines of (AX)(i) at
  stages 10-11 in 5-70 s at 0.2 GB where DRL failed; no plane.
- **qslib** (`qslib/README.md`; M39, all modules ACCEPTED): strict msolve writer and linter (msolve 0.11 misreads at
  least 15 input forms silently, K39), runner and answer parser, exact helpers, acceptance tests for candidates,
  cluster driver `gen_solve.sh`, reference jet engines `pline`, `pcross`, `axis`, `jetsys`.
- Also reusable: the embedded-length criterion for escape to infinity, uniform in parameters (M46 Lemma E, K53), with a
  rational dual-basis certificate (M49, K56); F_p census with a calibrated positive control (M41, K54); promoting a
  guarded coordinate to a parameter to get monomial pivots (M48, K59); Singular over the parameter field (M50, K58);
  charts on the non-zero coordinate (X37, K43); adapted parameter coordinates and interpolated exports for (AX_p)
  (M47, K61, K62); cheap second engines (K38, K57).

## 5. Dead ends of round 8 (scope in brackets)

- Direct F4 on planes for (AX)(i) (K63, M51; M60: eight formulations, DRL and weighted) [msolve 0.11, 3 GB; the cluster
  not tried for (i); the cost is the second parameter, not the order].
- Real-jet sign route for (i) (K66, M56) [dead for real transversal rigidity and any sign statement on det S; (R_A)
  over R open].
- X37's AX11R, stage 11 chart nr2 != 0 of (ii-a) on the plane [65521, 23 h, 130 GB, F4 degree 18 then falling back].
- Stage-9 statements fail at exceptional parameters where stage 10 holds (K7): M40's (R); (AX0)(i) on a curve (M48);
  (AX)(i) on h0 = 0 on a curve (M41); chart B with pressure almost everywhere on an h^-line (M47) [plan stage L+1].
- Weighted, toric (BKK) and syzygy closures for generic validity of (i) (K41, M42) [blocked at the orbit O*;
  superseded by M46's Lemma E]. M42's "escape to O*" was a static large root (K47).
- (AX_p) with h^ symbolic: chart nr3 of (ii-b), chart B of (ii-a) (G4, PB) and (i) on lines (I11) [no answer at
  7200-20000 s, 31-103 GB].
- (AXG_10) slices meeting M36's 3-fold (TS10e, TS9e) [22 h, 149-261 GB, plain msolve].
- The linear one-torus test as a route to Q5 (K48, M45) [linear, axisymmetric Solov'ev tori].
- An exact (W)-only example at L2's corner (K50, M44) [B_phi = 0 bases, first-order bending]; M7's planar S4 "floor"
  is an unconverged valley (K52).
- M52: chart AN undecidable on any line in 3 GB; row subsets chosen at points are a trap on lines (`result.md` Sec. 2).
- Tool pitfalls found: msolve `-S` does not saturate (K44); flint `nmod % int` crash in M41's root extraction (fixed);
  git ignores `*.out` / `*.log` evidence (K69).

## 6. Open items carried into round 9

1. **Pending cluster work** (20 Nov 08:30): M52 IIA10 plane chart AN at 65521 (29648037) and 65519 (29771257);
   M48 C10SYM chart AN at 65521 (29629338), then 65519 if `[1]`. Then a referee for M52 (and for CEN3, G4, G4G,
   C10SYM at 65519, which have only job-log readings).
2. **(AX)(i) at all parameters**: the bottleneck of Theorem 1. Needs a reformulation that decides a plane (success
   test: one plane locally). Leads named by the referees: a generic-fibre certificate plus finitely many special
   lines (the in-plane generic line is `[1]` in 9 s); measure a K65 certificate for a weighted line; M51's identities
   (stage 10 = five functions on the 536-point stage-9 cover). h0 = 0 separately.
3. **(ii-a) first target over Q** once mod p: K67 on M52's charts; K65 on h0 = 0 and 8 h0 + g0 = 0.
4. **(AX0)(i)**: chart AN, then exactness (three parameters, as item 2).
5. **(AX_p)**: chart nr3 of (ii-b) and the second target with h^ symbolic; then the first target and (i).
6. Lifts and housekeeping: restate (AX0) at stage 10 in `swarm/M34/theorem.md`; exact identity of M50's core with
   CORE10; rank C = 26 (M56's gap); an E_T point at a second prime (M40); commit M57's D_k and fix M59's `rerun.sh`;
   the root check of CEN3's eliminant at a census prime with hits (M41 REVIEW).
7. Unchanged open questions (STATUS Q3-Q9): W-zeros of order >= 6 or with h(x0) = 0; (AX0_M) for M = 3..5; pressure at
   W = 0 crossings; the general case far from symmetry (no real stage-10 jet with strain found, isolated zeros not
   excluded); exceptional symmetric data; finite trigonometric degree >= 3; closed non-planar axes at third order;
   cases outside every theorem (degenerate axis with u.B = 0, non-analytic fields, shells without axis).
