STATUS 12:45 | now: writing the derivation extension modules | since last: start, read sources | next: coordinate derivations + chain rule proved, Puiseux bound as named open lemma

## Plan

`exists_puiseux_order` splits into
1. the order: M218's `exists_order_pole_of_algebraicIndependent` (proved);
2. the coordinate derivations `∂_s, ∂_t, ∂_z` on `F = ℝ(i,s,t,z,h)` (routine: one generic extension
   lemma along `L ⊆ L(x)`, used for `x` transcendental and for `x` algebraic, char 0);
3. the chain rule for any `D`: `D - Σ (D x) ∂_x` kills the generators, hence `F`;
4. the order bounds at every place over `z = ∞` trivial on `k = ℝ(i,s,t)` (Newton–Puiseux; deep).
