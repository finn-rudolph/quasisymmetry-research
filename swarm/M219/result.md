# M219 result · the algebraic coefficient equations for the mixed arc (X156 §3)

**GAP: none.** The three one-variable coefficient claims of
[M212, item 4](../M212/result.md#L47) are **proved in Lean** with no `sorry`. They depend only on
`propext`, `Classical.choice` and `Quot.sound` (`#print axioms` for every theorem named below).
I introduced no open lemma and changed no frozen file. Statement 10 still depends on exactly
`exists_power_rule`, `exists_puiseux_order` and `IsMixedArcState.false_of_place_mw`. This lane
supplies the coefficient facts that `false_of_place_mw` needs. The place argument itself, the
Puiseux expansion in `ζ` and the comparisons at `r = ∞` stay with the other lanes, as the brief
asks.

## Setting (all four files)

The setting is a field `F` with `[Algebra ℝ F]` and `[hK : CharZero F]`, with a derivation
`D : F → F` (`IsRealDeriv`). `k : IntermediateField ℝ F` is killed by `D`
(`hk : ∀ c ∈ k, D c = 0`), and `r` has `D r = 1`. "Algebraic" means
`IsAlgebraic (IntermediateField.adjoin k {r}) f`, that is, algebraic over `k(r)`. Primes denote
`D`. In X156 §3:

- `F` is the coefficient field (`\overline{ℂ(r)}`);
- `D` is the dot derivative `d/dr`;
- `k = ℂ = ℝ(i)`, killed by `D` by `IsRealDeriv.forall_mem_adjoin_I`;
- algebraicity in the library's form `ℝ(i, r)` converts by `isAlgebraic_adjoin_I`.

`F` itself need not be algebraic over `k(r)`, and `k` need not be algebraically closed.

## The three claims

| Claim (M212 item 4) | Lean (lean-pressure/QS/Lib) | Status |
|---|---|---|
| (i) `D D_rr = c/r` has no algebraic solution except `D ∝ √r` | `IsRealDeriv.sq_eq_of_mul_deriv_deriv` (`MomentFieldCoefficient.lean:166`): `r G G'' = c ∈ k` ⇒ `c = 0 ∨ G² = -4 c r`; constant form `sq_eq_of_deriv_eq_zero` (`MomentFieldCoefficientConst.lean:152`): `(r G G'')' = 0` ⇒ `r G G'' = 0 ∨ G² = -4 (r G G'') r` | proved |
| (ii) no algebraic `f` has `f_r = c/r` (`c ≠ 0`) | `IsRealDeriv.const_eq_zero_of_isAlgebraic` (`MomentFieldCoefficientMinpoly.lean:135`): `r f' = c ∈ k` ⇒ `c = 0`; constant form `mul_deriv_eq_zero_of_isAlgebraic` (`Const.lean:129`): `(r f')' = 0` ⇒ `r f' = 0` | proved |
| (iii) `𝓛 B = (rB + r²B_r)_r - B/2` has no algebraic kernel | `IsRealDeriv.eq_zero_of_euler` (`MomentFieldCoefficient.lean:86`): `D (r*B + r^2*D B) - B/2 = 0` ⇒ `B = 0`; uniqueness `eq_of_euler_eq` (`:122`); X156 (15) `euler_linear` (`:141`): `𝓛 B = 16(e - r)`, `e ∈ k` ⇒ `B = 32e - 32r/7` | proved |

The "constant forms" in `MomentFieldCoefficientConst` take the constant only as an element with
`D c = 0`. This is what X156 has ("`A_{2ℓ}` is constant"). Membership of `c` in `k` is not
required. `isAlgebraic_of_deriv_eq_zero` shows that such a `c` is algebraic over `k`, and the
lemmas are then applied with `k` replaced by its algebraic closure in `F`.

### Exceptional cases, explicitly

- **(i), `c = 0`.** `affine_of_mul_deriv_deriv_eq_zero` (`Const.lean:183`) needs `G ≠ 0`. It
  gives `G'' = 0` and `G = s + t r` with constants `t = G'` and `s = G - r G'`. In this case
  `J = r G G'' + G'(G - r G') = s t`. This case includes `G = d` (`t = 0`) and `G = d r`
  (`s = 0`).
- **(i), `c ≠ 0`.** `G² = -4 c r` (`G = d√r`, `d² = -4c`, as in M212's review). In this case
  `coeff_of_sq_eq` (`:194`) gives `r G G'' = c` and `J = 0`, and `sq_ne_mul_of_mem_adjoin`
  (`:218`) shows that `G ∉ k(r)`.
- **The combined statement.** `leading_coeff_alternatives` (`:252`) is exactly the dichotomy
  after X156 (9). From `G ≠ 0` algebraic and `(r G G'')' = 0` it gives either the affine case
  with `J = st` or the square-root case with `J = 0`.
- **(ii)** concludes only `r f' = 0`. With `r ≠ 0` this gives `f' = 0`. The constant `c = 0` is
  allowed.
- **(iii)** has no exceptional case. The constant `√2/2` lies in every `k`, since `k ⊇ ℝ`.
- **Hypotheses used.** Characteristic zero and `D r = 1`. A coordinate `z` with `D z ≠ 0`
  reduces to this case through `δ = D / D z`, as in the proof of (i).

## How the results apply to the equations of X156 §3

Here `G = D(r)` is the leading coefficient of `Y ~ D(r) ζ^ℓ`, and dots are `D`.

- **(9).** "`A_{2ℓ} = r D D_rr` is constant." The degree-`2ℓ` coefficient of `Ȧ = 64iΦ/N`
  gives `(r G G'')' = 0`. Then `leading_coeff_alternatives` gives one of two cases:
  - `G = s + t r` with `J_{2ℓ} = st`;
  - `G² = -4cr` with `c ≠ 0`, `J_{2ℓ} = 0` and `G ∉ ℂ(r)`.

  These are X156's "`D = s + tr`" and "`D ∝ √r`" with "`J_{2ℓ} = st` … zero for `D ∝ √r`".
- **(10)** is not covered (comparison at `r = ∞`). In the square-root case `J_{2ℓ} = 0`, so (10)
  reads `0 = -64 W_n(w)/(iD)` and contradicts `W_n(w) ≠ 0` without any asymptotics. In the affine
  case both sides lie in `ℂ(r)`, so a degree count in `r` suffices.
- **Affine cases, (12).** "`(r(B_s)_r)_r = 0`, hence `B_s` is a constant". This is
  `deriv_eq_zero_of_deriv_mul_deriv` (`Const.lean:141`): `(r B')' = 0` forces `B' = 0` for
  algebraic `B`. The final comparison of (12) at `r = ∞` is not covered.
- **Square root, (14).** "`𝓛 B_s = 0` forces `B_s = 0`" for `s > 0`. This is `eq_zero_of_euler`.
  X156 REVIEW's normalization `½[(r∂_r+1)² - ½]` is `½ 𝓛`, so it is the same kernel.
- **Square root, (15).** "`𝓛 B_0 = 4w`, unique solution `32E - 32r/7`". This is `euler_linear`
  with `e = E` (`w = 4(E - r)`, so `4w = 16(E - r)`). REVIEW's `b_0 = 64E - 64r/7` is the same
  statement with the operator doubled. Uniqueness is `eq_of_euler_eq`. The final comparison at
  `r = ∞` ("`2/7` against `2` or `√r` growth") is not covered. `sq_ne_mul_of_mem_adjoin` supplies
  the fact `√r ∉ ℂ(r)` that it uses.

What the caller (the place lane) must supply:

- the coefficient field with `IsRealDeriv` for `d/dr`, `D r = 1` and `[CharZero]`;
- `D i = 0`;
- algebraicity over `ℂ(r)` of each coefficient used (`D(r)`, `B_s`, `B_0`);
- the coefficient identities themselves (that the leading coefficients satisfy the displayed
  equations).

## Route, and where it departs from the source

**Rational step**
(`MomentFieldCoefficientRational`, `exists_int_of_mul_deriv_eq_mul`,
`eq_zero_of_mul_deriv_eq_const`). For `g = p(r)/q(r) ∈ k(r)`, the equation `r g' = β g` or
`r g' = c` becomes a polynomial identity in `k[X]`, because `r` is transcendental
(`D r ≠ 0`). Split `p = Xᵇp₁` and `q = Xᵃq₁` and evaluate at `0`. Then `β = b - a ∈ ℤ`, and
`c = 0`. This is the residue at `r = 0`, done by hand.

**Minimal polynomial step**
(`MomentFieldCoefficientMinpoly`, `minpoly_coeff_eq`). If `r f' = α f + c` with `α, c` in a
`D`-stable `M ∋ r`, the coefficients `aᵢ` of the minimal polynomial of `f` satisfy
`r aᵢ' + α(i-n)aᵢ + c(i+1)aᵢ₊₁ = 0`. Proof: `Q = Σ (r aᵢ') Xⁱ + (αX + c)P' - αnP` vanishes at
`f` and has degree `< n`. Two coefficients are used:
- coefficient `n-1` (the trace) gives (ii);
- coefficient `0` (the norm, `≠ 0`) gives rational exponents:
  `exists_rat_of_isAlgebraic`: `r B' = αB` with `B ≠ 0` ⇒ `nα ∈ ℤ`.

**(iii).** `𝓛 = (θ+1-κ)(θ+1+κ)` with `θ = r d/dr` and `κ = √2/2`. Then
`C₁ = (θ+1+κ)B` has `θC₁ = (κ-1)C₁`, and rational exponents force `C₁ = 0` and then `B = 0`,
since `-1 ± √2/2 ∉ ℚ` (`irrational_sqrt_two`).

**(i).** This is the referee's shortcut ([M212 REVIEW](../M212/REVIEW.md#L178)), which I checked
independently and used:
- `q = G²/r` and `H = rG'² - GG'` give `qH' = cq'` (proved in Lean, `hqH`).
- If `q' ≠ 0`, then `q` is transcendental over `k`. The exchange lemma `isAlgebraic_adjoin_swap`
  makes `r` algebraic over `k(q)`. `isAlgebraic_adjoin_trans` makes `H` algebraic over `k(q)`.
  For `δ = D/q'` one has `q δH = c`, and (ii) for `(δ, q)` gives `c = 0`.
- If `q' = 0`, then `G² = qr` and `2GG' = q`, and `rGG'' = c` gives `q = -4c`.

The referee's residue step ("an exact differential has zero residue, `dq/q` does not") is
replaced by (ii) in the coordinate `q`. That is a trace argument followed by the rational step,
so no residue theory is needed.

**Departures from X156 and M212.**
- No places, Puiseux series at `0` or `∞`, compact curve or residue appears anywhere.
- The lemmas do not use `exists_power_rule`, `exists_puiseux_order` or any order (`IsOrder`). So
  they do not depend on the open lemmas of lanes M221 and M222.
- X156's pole analysis for (i) ("no poles at finite r … `D²/r` is constant on the compact
  curve") is not used.
- For (iii), X156's indicial equation at `r = 0` becomes the factorization above plus the
  rational-exponent (norm) lemma.

## Open lemmas

None introduced. No `sorry` appears in the four new library files or the test file (check:
"declarations that use sorry" lists none of them).

## Proposed changes to frozen statements

None.

## What I noticed

- **Weaker hypotheses suffice.**
  - No hypothesis on `F` beyond characteristic zero.
  - `k` need not be algebraically closed, and the constants need not lie in `k`.
  - Only the elements involved must be algebraic over `k(r)`. The coefficient field need not be
    algebraic over `ℂ(r)`, nor closed.
- **Stronger, reusable conclusions.**
  - *Rational exponents.* An algebraic `B ≠ 0` with `rB' = αB` has `nα ∈ ℤ`. In the proof `n` is
    the degree of `B` over `k(r)`. So every Euler operator with constant coefficients and
    irrational indicial roots has no algebraic kernel (factor it as for `𝓛`).
  - *Constants are algebraic over `k`* (`isAlgebraic_of_deriv_eq_zero`). This is the fact
    "constants of `\overline{ℂ(r)}` are `ℂ`" without needing `ℂ` algebraically closed in `F`.
- **Lemmas worth reusing (general field theory).**
  - `minpoly_coeff_eq`;
  - `isAlgebraic_adjoin_swap` (exchange) and `isAlgebraic_adjoin_trans`;
  - `deriv_mem_algebraicClosure` (`D` preserves the algebraic closure of a `D`-stable field);
  - `IsRealDeriv.aeval_eq_sum` (coefficients in any algebra);
  - `IsRealDeriv.deriv_eq_zero_of_isAlgebraic`. It is the library's
    `IsComplexConstants.deriv_eq_zero_of_isAlgebraic` for any field of constants.
  - `isAlgebraic_adjoin_mono` and `isAlgebraic_adjoin_of_le` (change of base).
- **For the place lane.**
  - The (10) contradiction in the square-root case needs no comparison at `∞`, since `J_{2ℓ} = 0`.
  - In the affine cases (10) and (12) are identities in `ℂ(r)`, because `D = d` or `dr`, `B_s` is
    constant and `W_n(w)` is a polynomial. A degree count in `r` should replace "compare at
    `r = ∞`".
  - The machinery of `MomentFieldCoefficientRational` (polynomial identities in `k[X]`) is
    suited to that.
- **Tests** (`QS/Tests/MomentFieldCoefficientTests.lean`). Claims (ii) and (iii) are instantiated
  in `ℂ⸨X⸩` (`laurent_isComplexConstants`, `r = X`, `k = ℝ(i)`, algebraicity over `ℝ(i, X)`), so
  the hypotheses can be satisfied. An affine control is included.
- **Convention.** `CharZero F` follows from `Algebra ℝ F`. Like the library, I take it as a named
  binder `[hK : CharZero F]`. Callers pass
  `charZero_of_injective_algebraMap (algebraMap ℂ (LaurentSeries ℂ)).injective`, as in
  `TaylorFieldMixedArc`.

## Files

- `lean-pressure/QS/Lib/MomentFieldCoefficientRational.lean` (I: `k(r)`, the closure of the
  algebraic closure under `D`)
- `lean-pressure/QS/Lib/MomentFieldCoefficientMinpoly.lean` (II: coefficient equations, (ii),
  rational exponents, exchange, transitivity)
- `lean-pressure/QS/Lib/MomentFieldCoefficient.lean` (III: (i), (iii), uniqueness, X156 (15))
- `lean-pressure/QS/Lib/MomentFieldCoefficientConst.lean` (IV: constant forms, change of base,
  X156 (9) dichotomy, `√r ∉ k(r)`)
- `lean-pressure/QS/Tests/MomentFieldCoefficientTests.lean`

No file in `QS/Defs`, `QS/Statements` or `QS/Data` was added, so the register is unchanged.
`MomentFieldPlace` and all frozen and other-lane files are untouched.

## check.sh

`SW_CORES=4-7 SW_MEM_GB=4 SW_TIMEOUT=3600 swarm/sw lean-pressure M219 check.sh` on `b62db2a`
(clean `lean-pressure/`): **PASS**, exit 0 ([log](check_b62db2a.txt)).

- Register and hashes: 144 rows, 114 frozen, 458 project files, all hashes matched.
- Forbidden constructs: 0 hits.
- Build: exit 0. 54 declarations use `sorry`, none of them in the new files.
- Axioms: 7330 declarations checked, only the allowed ones.
- Statement 10: `QS.PeriodicMomentRigidity.proof` needs `exists_power_rule`,
  `exists_puiseux_order` and `IsMixedArcState.false_of_place_mw`, the same as before this lane.

## Rules

- As M218 noted, a `Write` to `swarm/M219/` and some `swarm/sw` commands were refused while the
  shell's directory was `lean-pressure/`. They worked after `cd ..`.
