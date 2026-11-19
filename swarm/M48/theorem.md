Last updated 2026-11-19 05:30 by M48 (Claude Opus 5.5)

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
removed contents are monomials in h, s, g1. Hence V(core) on U = projection of V(R) on U, **bijectively**. The core:
17 equations in k3v1, k3v3, k4v4 (and h, s, g1), degrees 13-37. The same holds on the lines s = c (pivots: constants
times monomials in h, g1) and on h = 0 (constants times monomials in s, g1; there the core has 57 equations in 11
unknowns).

**Lemma 3 (charts on Q).** The smallest core equation is E0 = c g1 h^3 Q k3v1 + r0 with Q, r0 free of k3v1 and

    Q = h^2 s^2 + h s^3 + (2/3) k3v3 h^2 + k3v3 h s + (2/3) k3v3 s^2 + k3v3^2 + s g1/48 - k3v3/24     (mod p).

Then V(core) ∩ U = [V(core) ∩ U ∩ {Q != 0}] ∪ [V(core - E0 + r0 + Q) ∩ U] (chart AN and chart B).
*Proof.* On Q = 0, E0 = r0. []

**Lemma 4 (Rabinowitsch, subsets).** V(F) ∩ {G != 0} is empty over the algebraic closure iff 1 in (F, z G - 1). If
F' is a subset of F and 1 in (F', zG - 1), then 1 in (F, zG - 1).

**Lemma 5 (chart B with g1 eliminated).** Q = (s/48) g1 + Q0. On Q = 0 and s != 0, g1 = -48 Q0/s; replacing every
equation f (degree d in g1) by (s/48)^d f(g1 = -48 Q0 / s) and the guard g1 != 0 by Q0 != 0 gives a system whose zero
set on {h s Q0 != 0} is in bijection with chart B on U (`chartB_sub.py`). *Proof.* As Lemma 2. []

**Symmetry (exact mod 65521, `symtest.py`).** The symbolic stage-10 core is invariant under
(h, s, g1, k3v1) -> -(h, s, g1, k3v1) (k3v3, k4v4 fixed): each transformed equation is a scalar multiple of a core
equation, for all 17. So exceptional parameters come in pairs +-(h, s, g1), and a census needs s in 1..(p-1)/2 only.
No scaling symmetry exists (the exponent differences have full rank: `whom.py`), so no parameter can be normalised.

## 3. Computational results (CLAIM)

Unit ideal = "no stage-10 (AX0) jet with the stated parameters and h s g1 != 0 over the algebraic closure of F_p".
Every msolve input below is written by `qslib.msolve.write_input` (lint-checked).

(placeholder: filled in at the end of the lane; see `result.md`)
