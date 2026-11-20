Last updated 2026-11-20 09:21 by the orchestrator (Claude Opus 5.5)

# Round 8: what the project knows (consolidated statement)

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
  **(AX0_M)** for M = 2..5 with h(x0) != 0 (`swarm/M34/theorem.md` Sec. 3, 5; (AX0), (AX0_2) at stage 10; (AX0_M) at
  stage 3M + 4) -> Theorems A0, A0^(M);
- with pressure: **(AX_p)**, parameters (h0, g0, s0, p0, l0) (`swarm/M35/theorem.md` Sec. 5) -> Theorem A_p
  (conclusion: axisymmetry);
- degenerate axis in general: Theorem B with five statements at generic points of l (`swarm/M26/stellarator_vacuum.tex`;
  guide Table `tab:statements`);
- no stellarator symmetry: Theorems G, G* with pointwise statements at axis points (`swarm/M32/`, `swarm/M37/`).

**No proof here has been read by a human.** All referees are AI agents. Every "exact" result is computer-assisted.
Most are polynomial identities over Q (certificates D = sum C_i F_i) checked by two independently written programs
(python-flint and Singular, or the lane's checker and the referee's); the others are a dual-basis certificate (M49's
OCERT, two verifiers), exact local intersection bounds with one resultant computed mod p (Lemma C of M57, M59) and
interval certificates (M56). Every exact (AX) result is relative to M31's exporter qexp of the M25 line system (Fact E
accepted in outline) and to the reduction after it: M31's and M54's reductions (certified as SLPs), X37's chart B
(M57; read by X37's referee), CORE10 (generic validity of (i)). Every exact (AX0) result is relative to X29's exporter
with M34's driver. For both exporters a second, independently written one agrees only at sample points mod p (M50's
e50; M35's adapted-variable engine).

**Notation for (AX)** (M27 Remark 3; M31 `theorem.md` 1.1). Normal form k0 = 1; parameters h0 (turning rate of B
along l), g0 != 0 (W = 2 g0), s0 (strain at x0). Unknowns include s1 (s = s0 + s1 X + ...) and n_j = nr_j + i ni_j
(u restricted to l, normalised: m = 1 + pX + n2 X^2 + n3 X^3 + ..., so U(x0) = 2 n2). (AX) says: every stage-10
solution has (i) s0 = 0; (ii-a) if s0 = 0 then n2 = 0; (ii-b) if s0 = n2 = 0 then s1 = 0 and n3 = 0. The project
splits (ii-a) into the **first target** (no jet with s0 = 0 and nr2 != 0) and the **second target** (s0 = nr2 = 0
implies ni2 = 0). (AX) asks only about real jets; every exact result below is over C, hence stronger; mod-p results are
over the algebraic closure of F_p.

**What round 8 changed, in one paragraph.** Of the three parts of (AX), (ii-b) and the second target of (ii-a) became
exact over Q for all parameters; (i) became exact for generic parameters (outside an inexplicit proper algebraic set).
Two finite hypotheses of the degenerate-axis theorems became exact over Q: (AX0)(ii) for all h, (AX0_2) for all
h != 0. The open finite inputs are now the first target of (ii-a) (two parameters; mod p one of two charts done on the
plane, unrefereed, the other on the cluster), (AX)(i) and (AX0)(i) (three parameters each), and (AX_p). Structural
picture: one-parameter statements lift to Q in minutes to hours (K65; M55's link 1 needed the cluster), two-parameter
ones in 3.5-6 core-hours (K67); for (AX)(i) no plane is decided even mod p (K63, K70); three- and four-parameter
statements are decided mod p only where the core has monomial pivots (M48 chart Q = 0; M47 G4, job log); none is
lifted to Q. Still at slice level: (AX0_M) for M = 3..5, the statements of Theorem B, (AXG_10), (A*_10). (AX0) as M34
states it at stage 9 is false (M48).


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
  - Refereed CLAIMs: census (M41): nr2 = ni2 = 0 on every stage-10 jet over every F_p-point with g0 != 0 of F_p^2
    for the 25 primes 37-157, and over every point of the lines h0 = 0, 16 h0 + g0 = 0, g0 = h0, g0 = 3 h0 for the 32
    primes 211-397 (`swarm/M41/REVIEW.md`). 21 further points (M27: 13 pairs and 8 guard points, mod p;
    referee_round3 M27).
  - Unrefereed CLAIMs: line 8 h0 + g0 = 0: nr2, nr3, ni2 `[1]` at 65521 and 32009 (AXP2b, round-7 job; M27's engine,
    not qexp; its only guard is h0 (input regenerated at 65521 by the referee of RESULTS), so it covers the whole line
    with g0 != 0; `rounds/R1-R7/JOBS.md` 18 Nov 07:20-07:50; no referee verdict found). h0 = 0 over the closure at
    65521 and 32003: stage-9 eliminant (degree 1316 in u = g0^2) appended, stage 10 `[1]`, and the same with a second
    engine (`qslib.engines.axis`) (both engines append the same stage-9 eliminant; its completeness is unchecked,
    `swarm/M41/REVIEW.md` Open ends) (M41 CEN3, run after M41's review; `rounds/R8/JOBS.md` 19 Nov 05:24-06:28,
    `rounds/R8/cluster_out/M41_CEN3/`). M52 IIA10 (split symbolic
    core with guards h0, g0, 8 h0 + g0; the part nr2 != 0 split into chart B, L' = 0, and chart AN, L' != 0):
    chart B `[1]` on the whole (h0, g0)-plane at 65521 and 65519; chart AN `[1]` on the line h0 = 1 at both primes,
    so the first target holds on h0 = 1 mod two primes (`swarm/M52/result.md`, `rounds/R8/cluster_out/M52_IIA10/`).
    **M52 is not refereed.**
  - Pending: plane chart AN at 65521 (job 29648037) and 65519 (29771257). Both `[1]` would give the first target for
    all (h0, g0) with g0 != 0 mod 65521, and at a second prime piecewise (65519 off h0 (8 h0 + g0), 32003 on h0 = 0,
    32009 on 8 h0 + g0 = 0).
  - Dead: X37's AX11R (stage 11, chart nr2 != 0, the plane, 65521): no answer in 23 h at 130 GB (addendum in
    `swarm/X37/REVIEW.md`).
  - Missing: chart AN at two primes; a referee of M52, CEN3 and AXP2b; exactness over Q (route: K67, measure the
    certificate degree first; `swarm/M57/REVIEW.md` Open ends).
- **(i): exact for generic parameters, mod p on lines, open for all parameters.**
  - Over Q at one point, (h0, g0, s0) = (1, -2, 3/2) (X29's model; M31's model by M43 Prop. 1, ACCEPTED).
  - **Generic validity: proved, computer-assisted, relative to qexp and CORE10**: (i) at stage 10 holds for all
    complex (h0, g0, s0) outside a proper Zariski-closed set Z of A^3 defined over Q; Z contains h0 g0 s0 = 0 and is
    not explicit. Chain: M42 Lemma 1 and M43 Lemma 2 (ACCEPTED as conditionals) reduce it to (a) the exact slice at
    p0 = (1, -2, 3/2), (b10) no point at infinity over p0 of the closure of the stage-10 family, (c) monomial pivots for
    the 18 eliminated unknowns; M46 Theorem 1, Lemmas R, E (ACCEPTED) clear every point at infinity except one orbit
    O*, where (b10) follows from a lower bound (O) on an embedded length; M49's certificate OCERT gives (O) exactly
    (dim D_7(I(p)) >= 38 over Q(h0, g0, s0), L(O*(p0)) = 17; two verifiers; ACCEPTED); (c) is an exact property of
    CORE10 (qexp + M43's elimination, one code). M50's independently written exporter e50 with its own Singular
    elimination has the same structure exactly for its own system (ACCEPTED); the two raw systems agree at 9 and the
    two cores at 12 sample points mod 4 primes (CLAIM). So the proof is exact relative to CORE10, and that CORE10 is
    what an independent code produces is CLAIM. M49's referee graded the chain "ACCEPTED, given (c)"; M50's referee
    allowed dropping "given (c)" (`swarm/M49/REVIEW.md` verdict 4, `swarm/M50/REVIEW.md` verdicts 3, 5).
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
  exact over Q: (S) on one second jet for all values of its parameter, (S0) on 20 slices, (R*) on 40 second jets).
  Unchanged in round 8.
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
  in-outline proof (M25's line system in outline) relative to X29's exporter with M34's driver. It is the only case of
  the stellarator-symmetric reduction with no open finite input; it covers degenerate axes only.
- **(AX0_M), M = 3..5** (stages 13, 16, 19): slices only (M34). M58 on them was not launched (the user declined after
  its prior-art check rated it low value).

### 2.2 Theorem A_p (pressure)

- **Statement** (M35 Sec. 5): a real-analytic stellarator-symmetric equilibrium with C(p) != 0 and an axis-type point
  with F' != 0, W != 0; with (AX_p) the witness is Killing; with a closed analytic sigma-invariant axis with definite
  transverse Hessian of p (M26 Theorem 65), the equilibrium is axisymmetric.
- **Implication: proved in outline**: ACCEPTED as an implication, Lemma F_p ACCEPTED, on inputs accepted in outline
  (M35 Prop. 1, the pressure line system; M26's pressure section) (`swarm/M35/REVIEW.md`, refereed 18 Nov). Not
  covered: W = 0 crossings, C(p_axis) = 0.
- **(AX_p)**: nothing exact. Parameters h^ = h0 + (p0 + l0)/2, c0 = p0 + l0, g0, p0 (and s0 for (i)) (M47).
  - Refereed CLAIMs (`swarm/M47/REVIEW.md`): at stage 10, (ii-b) and the second target of (ii-a) on the whole
    (c0, p0)-plane at (h^, g0) = (13/12, 6) (65521, 32009) and at six more points (h^, 6) (65521); the second target
    on the whole h^-line (g0, c0, p0) = (6, 1/6, 1/2) (65521). At stage 11, (i) on 5 slices (two primes; M35 REVIEW
    addendum) and one more point (65521), (ii-a) on 3 slices (two primes). One prime (65521): chart B on the lines
    h^ = t g0 and (ii-b) on the (h^, g0)-plane at (c0, p0) = (1/6, 1/2) off h^ g0 (16 h^ + g0) and two pivot curves
    (M47 R6, R7). The (ii-a) slice h^ = 0 at stage 11 timed out at 6 h.
  - Unrefereed CLAIMs (job logs, `rounds/R8/cluster_out/M47_G4/`, `M47_G4G/`): with all four parameters symbolic, the
    interpolated export passed its check; (ii-b) s1 = 0 off g0 (16 h^ + g0) and the chart ni3 `[1]` (trivially: a
    constant in its input) at 65521 and 32009; on the guard loci, h^ = 0: (ii-b) and the second target `[1]` at both
    primes; 32 h^ + g0 = 0: (ii-b) `[1]` (chart nr3 off three untested non-structural guards); 16 h^ + g0 = 0: charts
    nr3, ni3 `[1]` (nr3 off three such guards), s1 and the second target no answer.
  - No answer: with h^ symbolic, chart nr3 of (ii-b) (G4: F4 degree 16, 38-49 GB, 7200 s) and the second target (G4:
    degree 20, 31-57 GB, 7200 s; PB's (h^, g0)-plane: degree 16, 71 GB, 10000 s); here the h^ direction is the wall
    (K61). (i) at stage 11 on the s0-line and the c0-line (s0 = 3/2) through (13/12, 6, 1/6, 1/2) (I11s, I11c:
    103 / 36 GB, 20000 s).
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
- **Hypotheses**: (AXG'_L) is false for 3 <= L <= 9, also for elliptic second jets (M36, ACCEPTED); (A*_9) is false:
  every real invariant stage-9 jet with s0 != 0 has A = 0 (referee_round3 M37) and such jets exist (M32's 55, CLAIM;
  Krawczyk-certified in M56, ACCEPTED). (AXG_10), (A*_10): open; their invariant part is (AX)(i), the rest has float
  evidence only; round-7 cluster slices TS10e, TS9e meeting M36's 3-fold gave no answer in 22 h (149-261 GB), TS10h
  and BS10 were cancelled (19 Nov). No lane worked on this in round 8.

### 2.4 Near-symmetry rigidity; Theorems Q, K2

- Rigidity near regular symmetric points: X15 (vacuum), X18 (MHS) Theorem 1 ACCEPTED (formal germs in outline); X25
  global corollary and Solov'ev c = 2 ACCEPTED, all c > 0 in outline; X26 global theorem for analytic tokamak-like
  seeds outside E113 = 0 ACCEPTED, genericity of such seeds in outline (referee_round3). A solution whose stage-L jet
  (L >= 6; with pressure L >= 9) at a point is close to a symmetric jet where (R_L) holds is symmetric near that point;
  (R_L) certified exactly at three vacuum and four MHS seeds for L = 9, 10, 11 and at four tokamak seeds for L = 9.
  Exceptional symmetric data exist (Q6). Unchanged in round 8.
- Theorems Q, K2 (M28, ACCEPTED): symmetry orbits in parallel planes or on concentric spheres, or of trigonometric
  degree <= 2 in the flow time, force axisymmetry (analytic, C != 0, compact embedded tori, |B| not constant along
  field lines; spheres and K2 also need dense field lines on a dense set of tori). Unchanged.

### 2.5 Round-8 side results

- **M40, the mechanism behind (AX)(i) and the nr2-half of (ii-a)** (`swarm/M40/REVIEW.md`). Theorem 2 (ACCEPTED): if
  an invariant stage-9 jet y extends to a stage-10 jet, the odd velocity v(y) = (q + 4hs, -q + (g - 4h)s),
  q (= 2 nr2, identification checked on slices), lies in a space Pi(y) computed from the stage-9 tangent space.
  Theorem 3 (ACCEPTED as an implication): a stage-9 condition (R) on the invariant jets implies (i) and (ii-a). (R)
  holds on 20 slices (CLAIM, two primes) but fails at exceptional parameters where stage 10 still holds: on a curve
  E_q for (ii-a) (two primes, two engines), at (1, 3, 39) mod 53 for (i) (one small prime). A filter, not an
  all-parameter route (K7, K28).
- **M41, censuses over F_p** (`swarm/M41/REVIEW.md`): results in Sec. 1 (CLAIM). Sign symmetry of M31's (AX) exports
  ((ii-a), (i), (ii-b)) under (h0, g0, s0) -> -(h0, g0, s0): ACCEPTED (exact). Reading (no component of the
  exceptional sets defined over Q; a generic Galois orbit missed with small probability; orbits that Galois rarely
  fixes and conjugate families of components not excluded): heuristic.
- **M56, real zeros of det S** (`swarm/M56/REVIEW.md`). On real invariant stage-9 jets over (h, g) = (1, 6) the Schur
  complement det S vanishes at s = 0.97463796... and 0.81490899... (ACCEPTED: Krawczyk on M40's model over Q; second
  engine numerical at 2000 bits). So real transversal rigidity is false and no sign statement for det S gives (i).
  At both jets v is not in Pi (accepted in outline: uses rank C = 26, computed), so stage 10 still excludes them.
  About 12 crossings in all on s in [3/5, 1]: numerical (uncertified tracker that jumps sheets near folds; counts
  soft). Open: (R_A) over R, a real-curve problem with no known method.
- **M42-M50, generic validity of (AX)(i)**: Sec. 1. Side result: the stage-9 escape on h0 = s0 goes to the cusp z5
  with sigma = (9g0 - 4h0)/(24 g0 h0^4)(s0 - h0)^2 + ... (M46 Prop. 5, generic (h0, g0), ACCEPTED).
- **M44, (W) side question** (`swarm/M44/REVIEW.md`; weak QS on closed-line surfaces, not the Boozer form): at the
  straight-axis corner of L2's closed-line (W) branch, a first-order bending (m = 1, A0 != 0) of an axisymmetric
  B_phi = 0 base whose B0 is non-constant with a critical point fails at order r^5: ACCEPTED (computer-assisted,
  certificates over Q). At inflection points: CLAIM (three primes). Open: g'g'' != 0 throughout, constant B0,
  B_phi != 0, A0 = 0 or m >= 2, finite c_a. Says nothing about a torus at finite N.
- **M45, linear one-torus test** (`swarm/M45/REVIEW.md`). At an axisymmetric flux torus, mode k != 0, the linearised
  one-torus system is a regular 5-dim ODE along the poloidal circuit; up-down symmetry puts kernels in codimension one
  (Lemmas 1-4 ACCEPTED). Solov'ev c = 2: kernel 0 at s = 1/4 for 2 <= k <= 9 (numerical: k = 2, 3 reproduced, 4-9
  float64), hence no mode-k element of V(B) on any shell (referee's corollary, accepted in outline); exceptional tori
  with non-Killing kernels (k = 2: numerical to 1e-31, three engines), none extends to the second neighbourhood
  (float64). Not a route to Q5 (K48).

## 3. What a nonexistence proof in the elliptic-axis case still needs

For Theorem 1 (vacuum, stellarator symmetry, elliptic axis); pressure needs Theorem A_p and (AX_p) instead.
Even complete, this covers only vacuum, stellarator-symmetric fields with an elliptic axis and, for the Boozer form,
iota(0) != N/M and a Boozer symmetry vector extending C^2 to the axis (M26 Remark 14, Cor. 60, Remark 61).

| # | Item | Evidence now | Next step |
|---|---|---|---|
| 1 | M25's line system (input of Theorem A) | accepted in outline | full read of M25 Lemma 1, Props. 2, 4, 5 |
| 2 | qexp (Fact E) and the reductions after it (X37's chart B under 4; CORE10 under 8) | in outline; e50 agrees with qexp, and CORE10 with e50's core, at sample points mod p | exact comparison (OCERT's verifier on e50's core) |
| 3 | (AX)(ii-b), all g0 != 0 | exact (ACCEPTED) | - |
| 4 | (AX)(ii-a) second target, all g0 != 0 | exact (ACCEPTED) | - |
| 5 | first target, h0 g0 (8 h0 + g0) != 0 | chart B `[1]` at 65521, 65519; AN pending at both; M52 unrefereed | AN; referee; K67 |
| 6 | first target on h0 = 0 | `[1]` at 65521, 32003, two engines sharing one stage-9 eliminant; unrefereed (CEN3) | referee (root check of the eliminant at a census prime with hits); K65 |
| 7 | first target on 8 h0 + g0 = 0 | `[1]` at 65521, 32009 (AXP2b, round 7, M27's engine, guard h0 only); unrefereed | referee; K65 in qexp |
| 8 | (AX)(i), generic (h0, g0, s0) | proved, computer-assisted, relative to CORE10; one CLAIM link (Sec. 1) | identity of the cores |
| 9 | (AX)(i), all parameters | 5 lines at 2 primes, census, 150 + 34 slices; no plane | a new formulation |
| 10 | (AX)(i) on h0 = 0 | census only | a symbolic run or a line method |
| 11 | (AX)(i) over Q | one point; generic validity | a lift method for 3 parameters |

Rows 5-7 together: the first target mod 65521 for all g0 != 0; the second prime differs by piece.

## 4. Methods and tools from round 8

- **K65, one-parameter certificates over Q** (`swarm/M53/cert_line.py`; M54, M55). A statement `[1]` mod p on a line
  lifts to D(t) = sum C_i F_i over Q[t]: support from one Singular lift mod p, pivot columns fixed at one point, power
  series mod many primes, Pade and CRT, exact checks by flint and Singular, then gcd of D over two column orders.
  Chains certify vanishing coordinates one at a time. Large links need the cluster and a per-entry rational
  reconstruction (`swarm/M55/recon_fast.py`); a third check by evaluation needs no cluster-size tool.
- **K67, two-parameter certificates plus Lemma C** (`swarm/M57/biv_cert.py`, `recon_biv.py`; M59). As K65 with series
  on vertical lines and interpolation; each certificate leaves a curve; three column orders, then exact lower bounds of
  local intersection numbers at the shared boundary points plus one resultant mod p exclude every common point (the
  specialisation runs in the safe direction). About 3.5-6 core-hours per plane (M57, M59).
- **K70, weighted F4 by Kummer substitution** (`swarm/M60/`). msolve has only DRL; substituting x_j -> y_j^(w_j) for
  the unknowns gives a weighted order and leaves `[1]` unchanged (K[y] free over K[x]; ACCEPTED). Lines of (AX)(i) at
  stages 10-11 in 5-70 s at 0.2 GB where DRL failed (CLAIM, two primes); no plane.
- **qslib** (`qslib/README.md`; M39, all modules ACCEPTED): strict msolve writer and linter (msolve 0.11 misreads at
  least 15 input forms silently, K39), runner and answer parser, exact helpers, acceptance tests for candidates,
  cluster driver `gen_solve.sh`, reference jet engines `pline`, `pcross`, `axis`, `jetsys`.
- Also reusable: the embedded-length criterion for escape to infinity, uniform in parameters (M46 Lemma E, K53), with a
  rational dual-basis certificate (M49, K56); F_p census with a calibrated positive control (M41, K54); promoting a
  guarded coordinate to a parameter to get monomial pivots (M48, K59); Singular over the parameter field (M50, K58);
  charts on the non-zero coordinate (X37, K43); adapted parameter coordinates and interpolated exports for (AX_p)
  (M47, K61, K62); cheap second engines (K38, K57).

## 5. Dead ends of round 8 (scope in brackets)

- Direct F4 on planes for (AX)(i) (K63, M51; M60: eight formulations, DRL and weighted) [msolve 0.11, 3 GB locally;
  CORE10 and the weighted order not tried on the cluster; round 7's unsplit symbolic runs (M25 AX, M27 AXP1) and AXh0
  gave no answer in 22-24 h; the cost is the second parameter, not the order].
- Real-jet sign route for (i) (K66, M56) [dead for real transversal rigidity and any sign statement on det S; (R_A)
  over R open].
- X37's AX11R, stage 11 chart nr2 != 0 of (ii-a) on the plane [65521, 23 h, 130 GB, F4 degree 18 then falling back].
- Stage-9 statements fail at exceptional parameters where stage 10 holds (K7): M40's (R); (AX0)(i) on a curve (M48);
  (AX)(i) on h0 = 0, apparently on a curve (census rate about 1/p at 7 of 11 primes; M41 REVIEW Open ends); chart B
  with pressure almost everywhere on an h^-line (M47) [plan stage L+1].
- Weighted, toric (BKK) and syzygy closures for generic validity of (i) (K41, M42) [blocked at the orbit O*;
  superseded by M46's Lemma E]. M42's "escape to O*" was a static large root (K47).
- (AX_p) with h^ symbolic: chart nr3 of (ii-b) and chart B of (ii-a) (G4, PB) [no answer at 7200-10000 s, 31-71 GB];
  (AX_p)(i) at stage 11 on two lines (I11s, I11c) [20000 s, 36-103 GB].
- (AXG_10) slices meeting M36's 3-fold (TS10e, TS9e) [22 h, 149-261 GB, plain msolve].
- The linear one-torus test as a route to Q5 (K48, M45) [linear, axisymmetric Solov'ev tori].
- An exact (W)-only example at L2's corner (K50, M44) [B_phi = 0 bases, first-order bending]; M7's planar S4 "floor"
  is an unconverged valley (K52).
- M52: chart AN undecidable on any line in 3 GB; row subsets chosen at points are a trap on lines (`result.md` Sec. 2).
- Tool pitfalls found: msolve `-S` does not saturate (K44); msolve 0.11 silently misread a hand-written parenthesised
  guard (a wrong `[1]` caught by the linter; K39, K40); below 2^15 msolve drops to `-l 2` and its log is block-buffered
  (K60); rational reconstruction over all entries ran out of memory three times (L1CERT; per-entry reconstruction,
  K65); flint `nmod % int` crash in M41's root extraction (fixed); git ignores `*.out` / `*.log` evidence (K69).

## 6. Open items carried into round 9

1. **Pending cluster work** (20 Nov 08:30): M52 IIA10 plane chart AN at 65521 (29648037) and 65519 (29771257);
   M48 C10SYM chart AN at 65521 (29629338), then 65519 if `[1]`. Then a referee for M52 (and for CEN3, AXP2b, G4,
   G4G, C10SYM at 65519, which have only job-log readings).
2. **(AX)(i) at all parameters**: the bottleneck of Theorem 1. Needs a reformulation that decides a plane (success
   test: one plane locally). Leads named by the referees: a generic-fibre certificate plus finitely many special
   lines (the in-plane generic line is `[1]` in 9 s); measure a K65 certificate for a weighted line; a stage-9
   criterion with an explicit, small failure set (M51's referee; M40's (R_A) failed this once, mod 53). h0 = 0
   separately.
3. **(ii-a) first target over Q** once mod p: K67 on M52's charts; K65 on h0 = 0 and 8 h0 + g0 = 0.
4. **(AX0)(i)**: chart AN, then exactness (three parameters, as item 2).
5. **(AX_p)**: chart nr3 of (ii-b) and the second target with h^ symbolic; then the first target and (i).
6. Lifts and housekeeping: restate (AX0) at stage 10 in `swarm/M34/theorem.md`; exact identity of M50's core with
   CORE10; rank C = 26 (M56's gap); an E_T point at a second prime (M40); commit M57's D_k and fix M59's `rerun.sh`;
   the root check of CEN3's eliminant at a census prime with hits (M41 REVIEW).
7. Unchanged open questions (STATUS Q3-Q9): W-zeros of order >= 6 or with h(x0) = 0, W = 0 on the line near x0;
   (AX0_M) for M = 3..5; pressure at W = 0 crossings and C(p_axis) = 0; the general case far from symmetry (no real
   stage-10 jet with strain found, isolated zeros not excluded); exceptional symmetric data; finite trigonometric
   degree >= 3; closed non-planar axes at third order; cases outside every theorem (degenerate axis with u.B = 0,
   non-analytic fields, shells without axis, class (c) away from the certified seeds).

## Review

Refereed 20 Nov 2026 (`rounds/R8/RESULTS_REVIEW.md`); its 28 corrections are applied. Round 8 closed 20 Nov 09:20;
results after 20 Nov 08:30 are in `rounds/R9/STATUS.md` and `rounds/R9/JOBS.md`.
