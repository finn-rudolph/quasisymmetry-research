Last updated 2026-11-19 07:05 by M48 (Claude Opus 5.5)

# M48: (AX0)(i) at stage 10 — reductions (proved) and computations (CLAIM mod p)

Everything computational below is a CLAIM in the sense of `rules/COMMON.md` (unit ideals mod p, exact arithmetic in
F_p, no lift to Q). The reductions (Lemmas 1-5) are elementary and proved here; they say what a unit ideal of the
reduced systems means for the original (AX0) conditions.

## 1. Setting

(AX0) as in `swarm/M34/theorem.md`, Section 3, but at **stage 10** (stage 9 is not enough for (i): it fails on a curve
of (h, s), `PRIOR_ART.md` item 4; positive controls below). Model J = X29's (chi, u) exporter (`swarm/X29/inv_model.py`,
driven as in `swarm/M34/ax0_par.py`; class `ParModel` copied into `swarm/M48/j48.py`), axis-type point with second jet

    (a, h, k, r, t) = (0, h, 1, h, 2s - h),          g(x0) = 0 automatically (r = h),

g_1 := [x^1] (d_y G)(x, 0, 0) (`swarm/M22/wline_model.py: dyG_series`). In model J g_1 is a polynomial in the jet
coordinates; mod 65521 (small integer coefficients)

    g_1 = -4 h^3 + 4 h^2 s - 8 h k3v3 + 8 s k3v3 - 12 k3v0 + 4 k3v2 .

**(AX0)(i) at stage 10** (statement to be decided): every stage-10 (AX0) jet with g_1 != 0 has s = 0. Equivalently:
the stage-10 conditions have no common zero with s g_1 != 0. Parameters (h, s, g_1); s != 0 and g_1 != 0 are the
hypotheses, h = 0 is a separate case.

Notation: R = raw stage-10 conditions after the exporter's constant-pivot elimination (polynomials over F_p in the
kernel coordinates k_{l}v_{j} and h, s). U = {h s g_1 != 0}.

## 2. Reductions

**Lemma 1 (g_1 as a parameter).** Let R' = R + (g1poly - g1) in F_p[k, h, s, g1]. The projection forgetting g1 is a
bijection V(R') -> V(R) (inverse: g1 := g1poly). Since g1poly contains k3v2 with the constant coefficient 4, k3v2 can
be eliminated from R' by the constant pivot 4 (`j48.build_raw`): again a bijection of zero sets.
*Proof.* g1 occurs only in the added equation, linearly with coefficient -1; k3v2 likewise. []

**Lemma 2 (monomial pivots).** Let f0 = m x + r with m = c h^a s^b g1^e, c in F_p^*, and x not occurring in r or m.
For every other equation f of degree d in x put f' = m^d f(x = -r/m) (a polynomial). Then on U the zero set of
(f0, f_1, ..., f_n) is the graph of x = -r/m over the zero set of (f'_1, ..., f'_n). Dividing an equation by a monomial
in h, s, g1 does not change its zero set on U.
*Proof.* On U, m is invertible; f0 = 0 iff x = -r/m; f' = m^d f there. []

`j48.eliminate` applies Lemma 2 repeatedly, unknowns from the top level down (M43's order); the result is the
**core**. Pivots of the symbolic stage-10 core mod 65521 (`runs/core10_sym_p65521.json`): constants times s, h, s g1,
h s g1 (k8v0, k8v6, k7v0, k7v1, k7v2, k7v5, k6v0, k6v1, k6v2, k6v5, k5v0, k5v1, k5v2, k5v4, k4v0, k4v1, k4v2, k3v0);
removed contents are monomials in h, s, g1. Hence V(core) ∩ U is the image of V(R') ∩ U under forgetting the
eliminated unknowns, and this map is a **bijection** (each eliminated unknown is a function of the rest on U). The core:
17 equations in k3v1, k3v3, k4v4 (and h, s, g1), degrees 13-37. The same holds on the lines s = c (pivots: constants
times monomials in h, g1) and on h = 0 (constants times monomials in s, g1; there the core has 57 equations in 11
unknowns).

**Lemma 3 (charts on Q).** The smallest core equation is E0 = c g1 h^3 Q k3v1 + r0 with Q, r0 free of k3v1 and

    Q = h^2 s^2 + h s^3 + (2/3) k3v3 h^2 + k3v3 h s + (2/3) k3v3 s^2 + k3v3^2 + s g1/48 - k3v3/24     (mod p).

Then V(core) ∩ U = [V(core) ∩ U ∩ {Q != 0}] ∪ [V(core - E0 + r0 + Q) ∩ U] (chart AN and chart B).
*Proof.* On Q = 0, E0 = r0. [] On a line s = c the same holds with the line core (its E0 has the coefficient
c' g1 h^3 Q(s = c)); on h = 0 no chart is needed.

**Lemma 4 (Rabinowitsch, subsets).** V(F) ∩ {G != 0} is empty over the algebraic closure iff 1 in (F, z G - 1). If
F' is a subset of F and 1 in (F', zG - 1), then 1 in (F, zG - 1).

**Lemma 5 (chart B with g1 eliminated).** Q = (s/48) g1 + Q0. On Q = 0 and s != 0, g1 = -48 Q0/s; replacing every
equation f (degree d in g1) by (s/48)^d f(g1 = -48 Q0 / s) and the guard g1 != 0 by Q0 != 0 gives a system whose zero
set on {h s Q0 != 0} is in bijection with chart B on U (`chartB_sub.py`). *Proof.* As Lemma 2. []

**Symmetry (exact mod 65521 and mod 65519, `symtest.py`).** The symbolic stage-10 core is invariant under
(h, s, g1, k3v1) -> -(h, s, g1, k3v1) (k3v3, k4v4 fixed): each transformed equation is a scalar multiple of a core
equation, for all 17. So exceptional parameters come in pairs +-(h, s, g1), and a census needs s in 1..(p-1)/2 only.
No scaling symmetry exists (the exponent differences have full rank: `whom.py`), so no parameter can be normalised.

## 3. Computational results (CLAIM)

Unit ideal = "no stage-10 (AX0) jet with the stated parameters, s != 0, g_1 != 0 (and h != 0 where h is a parameter)
over the algebraic closure of F_p". Every msolve input is written by `qslib.msolve.write_input` (lint-checked);
`-l 44` only where p > 2^15 and only unit answers are used.

**Proposition 1 (lines s = 1 and s = 2; CLAIM, two primes).** For s in {1, 2} and p in {65521, 65519}: the stage-10
(AX0) conditions have no common zero with s fixed, h g_1 != 0, over the closure of F_p.
Evidence (line cores built with s fixed, h and g1 symbolic; charts by Lemma 3; the subset of the 9 core equations of
degree <= 20 suffices, Lemma 4):

| line | p | chart B (Q = 0) | chart AN (Q != 0) |
|---|---|---|---|
| s = 1 | 65521 | `[1]` 12 s, 94 MB | `[1]` 721 s, 1984 MB |
| s = 2 | 65521 | `[1]` 15 s | `[1]` 885 s, 1984 MB |
| s = 1 | 65519 | `[1]` 14 s | `[1]` 1288 s (loaded machine), 1984 MB |
| s = 2 | 65519 | `[1]` 15 s | `[1]` 703 s, 1984 MB |

Files: `runs/line10_s1_p65521*`, `runs/l10s1_AN_d20_m300.txt`, `runs/line10_hsym_s{1,2}_p{65521,65519}.{build,B,AN}.txt`
(F4 traces `.ms.log`). Chart B also mod 32003 on s = 1: `[1]` (15 s).

**Proposition 1' (line h = 1; CLAIM, two primes).** For p in {65521, 65519}: no common zero with h = 1, s g_1 != 0
over the closure of F_p, s and g_1 symbolic. Evidence: the SYMBOLIC core specialised at h = 1 (valid by Lemma 2 since
h = 1 != 0), charts of Lemma 3 on its 17 equations of degree <= 20: chart B `[1]` in 1.5 s / 2.0 s, chart AN `[1]` in
33 s / 30 s, at most 185 MB (`runs/c10s_h1_*.txt`). (A line core built with h = 1 fixed BEFORE the elimination keeps 5
unknowns, because with h a number the top-down order meets non-monomial coefficients; its chart AN did not finish in
1700 s: `runs/line10_h1_ssym_p65521.*`.) Lines h = const are cheap (h carries the high degrees: h-degree up to 32 in
the core), lines s = const are not (12-21 min; the specialised symbolic core at s = 1 has the same 9 equations of degree
<= 20 as the line core and was not faster).

**Proposition 2 (the guard locus h = 0; CLAIM, two primes).** For p in {65521, 65519}: the stage-10 (AX0) conditions
with h = 0 have no common zero with s g_1 != 0 over the closure of F_p, s and g_1 both symbolic.
Evidence: core with h = 0 (Lemmas 1-2 with pivots constants x monomials in s, g1): 57 equations in 11 unknowns, degrees
2..17; native msolve with guard s g1: `[1]` in 119 s (65521) and 163 s (65519), 386 MB (`runs/h0_10_native*.txt`).

**Second engine and solver (K40).** Model A (M35's `pcross`, `ax0_adapted48.py`; its own writer; inputs lint clean),
stage 10, solved by msolve and by Singular `std` (`solvefile.py`, Singular text by `ms2sing.py`):
(h, s) = (2, 1) mod 65521 (on the line s = 1): unit / unit; (3, 2) mod 65521 (on s = 2): unit / unit; (0, 1) mod
65521 (on h = 0): unit / unit; (91, 1) mod 101:
unit / unit, where stage 9 gives vdim 1 in both solvers (the stage-9 exceptional point; the leg detects non-units).
Singular on model J's chart B of the line s = 1 (degree <= 20): unit (125 s). Singular on chart AN of that line and on
the whole h = 0 core: no answer in 1200 s.

**Census (evidence for all (h, s), K54 reading).** Stage-10 core with (h, s, g1) symbolic, specialised at every
(h, s) with h s != 0, s <= (p-1)/2 (symmetry), g1 over the closure (one msolve run per point, guard g1): at
p = 101, 103, 107, 109, 113 all 27924 points are unit (no hit, no missing answer), i.e. no F_p-rational (h, s) in
(F_p^*)^2 carries a stage-10 jet at these five primes (`runs/plane_core10_sym_p*.txt`, `runs/census10_planes.txt`).
Positive control (stage 9, same pipeline): the stage-9 exceptional set is a curve; the line hunts s = 1, 2, 3 at
p = 101, 103 hit every line (h = 91; 9; 19, 59 mod 101; 85; 1; 56 mod 103) and the stage-9 plane census at p = 101 hits
11 of the 16 rows it ran (14 points), reproducing the line hits exactly. Stage-10 line hunts: s = 1, 2, 3 at p = 101, 103, 107, 109, 113 (1584 slices),
no hit. A curve of exceptional (h, s) over Q would give about p points per plane and about one per line; none is seen.
A finite exceptional set (K7) is seen at a given prime only if it has F_p-points (about 40-60 % of primes per Galois
orbit): with 5 primes a single orbit escapes with probability about 0.6^5 = 8 %. Not a proof.

**Open: all (h, s, g_1) with h s g_1 != 0.** Cluster request C10SYM (`cluster/README.md`): the symbolic core's two
charts at 65521 (jobs 29629335, 29629338), then 65519. Locally (3 GB, 4 cores) the symbolic chart B does not finish:
appended form F4 degree 18 in 3.5 min (stopped), g1-eliminated form (Lemma 5) F4 degree 16, no answer in 1750 s.
