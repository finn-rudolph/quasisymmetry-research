# C2: zero parallel current, B = g∇h

## Why this lane

An equilibrium with J·B ≡ 0 and ∇p ≠ 0 is quasisymmetric automatically: the two-term form holds with
C = D = 0 and u = −J (`reports/quasisymmetry.tex`, Sec. 2). So in this class the overdetermined
quasisymmetry condition disappears and the task is only: find a toroidal equilibrium with J·B = 0, nested
tori, |B| varying on the surfaces, and no Euclidean symmetry. Near a regular axis this is impossible (it would
be quasi-poloidal); a zero-field axis or a toroidal shell is not excluded.

## The scalar system (derived by the orchestrator; re-derive before use)

J·B = 0 means locally B = g∇h. On a torus h is a multivalued angle-like potential around the axis and g
vanishes on the axis. Then J = ∇g × ∇h and

    J × B = g [ (∇g·∇h) ∇h − |∇h|² ∇g ] = ∇p,

so p = p(g, h) and the equilibrium is

    (E1)  g |∇h|²   = −∂p/∂g (g, h)
    (E2)  g ∇g·∇h   =  ∂p/∂h (g, h)
    (E3)  g Δh + ∇g·∇h = 0            (∇·B = 0)

with B² = −g ∂p/∂g a function of (g, h), u = −∇g × ∇h, and B constant along the J-lines g = const, h = const.
Gauge: h → f(h), g → g/f'(h). If ∇g·∇h ≡ 0 then p = p(g) and B² = −g p'(g): isodynamic, not wanted. So the
target needs ∂p/∂h ≠ 0. Three equations for the two unknowns (g, h) and one free function p(g, h) of two
variables.

Geometry: on each flux surface the B-lines and the J-lines form an orthogonal net; the surfaces h = const are
orthogonal to B and contain the J-lines. The map Φ = (g, h): R³ → R² has |∇h|², ∇g·∇h and Δh prescribed as
functions of (g, h); only |∇g|² and Δg are free. If those were functions of (g, h) too, Φ would be an
isoparametric map and (presumably, check the literature) its fibres would be orbits of an isometry group.
The target is exactly a solution with |∇g|² varying along the J-lines.

## What is known

- At a purely poloidal axisymmetric seed the jet analysis finds exactly one extra quasisymmetric deformation
  beyond the symmetric ones. It stays within J·B = 0 and grows like φ² in the toroidal angle, so it is not
  periodic (`src/ppoloidal.py`, `src/ppoloidal_extra.py`, `src/jet2d_secular.py`). Nothing lies near axisymmetry.
- Circular poloidal tubes around a planar curve force a circular axis (`reports/quasisymmetric_search.tex`).

## Plan

1. Verify (E1)–(E3) symbolically on an axisymmetric poloidal equilibrium, and set up a numerical check of a
   candidate (g, h).
2. Integrate the secular φ² deformation to a finite exact family if possible. It shows what a non-symmetric
   J·B = 0 solution looks like, even though it does not close.
3. Attack (E1)–(E3) far from symmetry: use (g, h, σ) as coordinates with σ along J (this is the C = 0 case of
   lane C6); triply orthogonal and conformal coordinate systems; hodograph or Legendre transforms;
   expansions around a zero-field axis that is not a circle, counting equations against free functions.
4. In parallel, try to prove that (E1)–(E3) on a torus force axisymmetry. "J·B ≡ 0 implies symmetric" is a
   clean lemma and worth posting if it comes out; the compatibility condition of this small system may be
   computable by hand or with `sympy`.

## Pivots

Shell without an axis; B = g∇h with a pressure plateau; J·B = 0 only on part of the domain.
