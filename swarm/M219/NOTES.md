STATUS 11:58 | now: full check.sh, then result.md | since last: (i), (ii), (iii) proved in Lean (std axioms), constant forms, X156 (9) dichotomy, Laurent tests | next: check.sh, result.md, sync

# M219 notes

Files (lean-pressure/QS/Lib): `MomentFieldCoefficientRational` (I), `MomentFieldCoefficientMinpoly` (II),
`MomentFieldCoefficient` (III: the three claims), `MomentFieldCoefficientConst` (IV: constant forms, change of
base, X156 (9) dichotomy). Tests: `QS/Tests/MomentFieldCoefficientTests.lean` (ℂ⸨X⸩, `r = X`, `k = ℝ(i)`).

Route (abstract field `F` over `ℝ` with `IsRealDeriv D`, a subfield `k` killed by `D`, `D r = 1`):

1. Rational step in `k⟮r⟯` (elements `p(r)/q(r)`): `r D g = β g`, `g ≠ 0` ⇒ `β ∈ ℤ`;
   `r D g = c ∈ k` ⇒ `c = 0` (evaluate polynomial identities at `0` after splitting off `X^a`).
2. Minimal polynomial `P = Σ aᵢ Xⁱ` over `k⟮r⟯` of `f` with `r D f = α f + c`: coefficient equations
   `r D aᵢ + α(i-n) aᵢ + c(i+1) aᵢ₊₁ = 0`; `i = n-1` (trace) and `i = 0` (norm) give (ii) and the exponent lemma.
3. (iii) by factoring `r²B'' + 3rB' + B/2 = (θ+1-κ)(θ+1+κ)B`, `κ = √2/2`, `θ = r d/dr`.
4. (i) by the referee's shortcut `q = G²/r`, `H = rG'² - GG'`, `qH' = cq'`; if `q' ≠ 0` change coordinate to `q`
   (`δ = D/Dq`), `H` algebraic over `k⟮q⟯` (exchange + transitivity), apply (ii).

Shell hygiene: a `Write` to `swarm/M219/` and some commands are refused while the shell sits in
`lean-pressure/`; return with `cd ..` (as M218 noted). From `lean-pressure/` use `../swarm/sw`.
