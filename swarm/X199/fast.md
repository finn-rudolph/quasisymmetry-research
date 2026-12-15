# First comparisons and the quadratic parts at the fast point

This is a route to `QS.ParticularAlg.fast_pair`. The calculation is
internal, outside Lean. It uses X162's Cartesian construction with
`plateau=False`, full arbitrary profiles and all the particular choices.
Run `swarm/sw run X199 swarm/X199/fast.py` at the repository root.

## Why it is enough to work with three layers

In the notation of [X153 F](../X153/fast.md), let X,V,U here denote
the normalized series, A=X₁, t=U₁, Z=V₂, R=U₃, H=U₄. Assume the
order-three conclusions used for `Early` and `Initial` with P=0.
Thus A,t,Z are constants, A²=−n²/2, V₁=0, LR is constant.
Also X₂=−n²−A² and U₂=0 from the order-two comparisons. These
last two identities should be carried out of the proof of
`fast_early` if using this route. No formula for Z is needed.

Represent the coefficient at order r as a polynomial in R and H
with constant coefficients. We want only the homogeneous part of
degree ⌊r/3⌋. This makes sense without algebraic independence. One
constructs a representative polynomial before substituting the
actual R,H in the field. Define the excess of each monomial to be
r minus three times its total degree in R and H.

The following triangular induction explains the truncation.

1. All excesses are nonnegative. This starts with the center and
   first two orders. Riccati and Q determine X₃,V₃ as constants,
   as their indicial equations involve no U₃. The angular input
   at order three is R. The order-four angular forcing has degree
   at most one in R. Thus LH is affine in R. To see this, invert
   the factors 4−1+L and 4−3+L acting on LH. Their inverses on the
   forcing use only finitely many L derivatives. Uniqueness holds
   since the actual coefficients are killed by powers of L.
2. In later orders, multiplication adds excesses, z differentiation
   by z∂z preserves them, and L does not decrease them by the
   formulas for LR and LH. Every normalized row has nonnegative
   powers of z in front of products of normalized jets. The
   nonresonant inverse of each indicial factor is a finite sum of
   derivatives on its forcing, preserving the degree bound. This
   proves the induction. It uses no choice of derivation on a
   relation between R and H.
3. Discard excess at least three throughout. In the retained part
   LR contributes zero. If LH = aR+b, keep just aR. Equivalently
   use the polynomial log variable W and substitute R and H+aRW,
   with L represented by d/dW. Only the order-four angular equation
   determines a. Among the row factors z^m only m = 0,1,2 can
   contribute. Riccati's known forcing terms after order two drop
   out. The normalized input jets evolve by
   fᵢ₊₁ = V(i+1−z∂z−∂W) fᵢ.
4. Solve successively for Xᵣ,Vᵣ,Uᵣ. At each order re-evaluate
   all three equations on the result. At orders seven and eight
   take N and M respectively at W=0. The discarded terms have
   total degree at most one, as needed for `FastEquations`.

In fact a = 0. Here are the resulting homogeneous parts, writing
b = 9An b₁₁/4 + n²(3 b₂₀/2 − 15 b₀₂/8 − 3 pp/16 − 3/4).
The last two columns are V and U.

| r | X | V | U |
|---|---|---|---|
| 4 | 0 | −Rt | H |
| 5 | 0 | 2RAt/3 − Ht | bR + 27AH/16 |
| 6 | 0 | −R²/2 | 0 |
| 7 | 0 | 2AR²/5 − RH | 0 |
| 8 | −n²R²/28 | (−b + Z/2 − t²/2 − 17n²/420)R² − 41ARH/48 − H²/2 | 8AtR²/35 + 3tRH/35 |

The two projected values are 5N₇ = 544AR² − 192RH and
M₈ = 36AR² − 12RH. No reduction by the real profile equations was
needed here. The test can be implemented by substituting this table
and checking only the displayed degrees of X, Q, C, N and M.
Even the order-eight V coefficient uses only the combination b.

For a Lean implementation, one can work with membership of the
difference between the actual and displayed coefficients in the
span of lower-degree monomials evaluated at R,H. The derivative
of a displayed homogeneous polynomial then lands in that span.
The shifts of Earlier.indicial have the required invertibility
on the quotient by the span via iteration on the nilpotence bound.
The angular pivot at four is the sole exception. It only needs to
show LH is constant, using the same argument on the shifted product
acting on LH. The angular row through that order has no forcing
proportional to R. The missing connection to the frozen N row must
also be proved. The current pressure model uses restricted profiles,
so the shear and B₀₃ corrections need attention there.
