# Internal audit of modes/continuation.md

**Verdict.** The circular-axis continuation claim is supported by the written
argument for all members of T, subject to independent referee review. This
audit is internal to X79. It covers the irregular-factor exclusion, regular
singular passage to the crossing, and the meridional symbol and continuation.

## Simultaneous normal and tangential formal solutions

At a generic smooth point of the straight divisor, take the field K of
meromorphic germs of the tangential coordinate u, use F=K((s)), and use
the commuting derivations ∂_s,∂_u. The s-adic norm is trivial on K.
K[[s]] is differentially simple under ∂_s, and its indicated two-derivation
module is saturated (test a candidate derivation on s,u). These verify the
ordinary complete-DVR hypotheses in Kedlaya, §2. In particular Theorem 2.3.3
gives a ramified decomposition into differential modules for *both* variables.
Each exponential factor is represented by a finite Puiseux principal part,
and its remaining factor is regular. Proposition 2.2.12 gives constant
residue exponents for a regulating lattice; Lemma 2.2.13 reduces the normal
regular part to its residue by a formal gauge. These results apply at the
generic point of the divisor. No decomposition at its crossing is required.
[Kedlaya, sections 2.2–2.3](https://arxiv.org/pdf/0811.0190#page=18)

One can make the simultaneous-solution step explicit. After finite
algebraic extension of K and ramification, take a full normal fundamental
matrix Y over the ring of exponential, power and logarithmic formal
solutions. From commuting covariant derivatives, the columns of
(∂_u−A_u)Y are again normal horizontal. The coefficient matrix
Y⁻¹(∂_u−A_u)Y is s-constant. It preserves each exponential factor and
regular exponent class modulo the ramified lattice: differentiation and
Laurent multiplication preserve these classes, and different formal
exponential/power classes are independent. Within a fixed class the
only s-constants in the remaining Laurent-series/logarithm ring are in
the coefficient field. Solving the resulting finite-dimensional equation
Z′=−CZ over a Picard–Vessiot extension of the tangential differential
field gives a simultaneous horizontal column of YZ in every block.
This also explains the differential-closure argument in the original
proof. All leading-order comparisons then take place inside one prescribed
exponential and exponent class. Tangential coefficient extension leaves
the equilibrium differential identity for f unchanged.

## Direct check of the irregular balance

In u=R−ρ+i z,v=R−ρ−i z, the poloidal vector has contravariant components
−2iq,2ip. For P=a+i c and M=a−i c the meridional strain components are
M_u/2,(P_u+M_v)/4,P_v/2. Substitution gives (2) including the factors
1/(2R) and all signs; using ∂_v=q∂_s and ∂_u at fixed v equal to
∂_u at fixed s plus p∂_s gives each equation of (3). This switch of
tangential derivative is essential.

Let l be the pole order of Q_u for an irregular type Q of pole order k,
with l=0 if Q_u=0. The estimates on X and Y imply P is leading, M,b
are higher, and E starts with P/(2R). In the b_u equation, all terms
have positive relative order except the right-hand term −iE/q and
−2ipP_u on the left. Thus l=1 and, with g the coefficient of 1/s in Q,
4R f′g′=1. For k>1, X_u has positive order. Hence M_u−h P_u starts
with −2(f′/f²)g′P=−P/(2R f²), whereas (3) requires −P/(4R f²).
For k=1, X starts with sP g′/(fg). The third equation gives
f(g′)²/g−2f′g′=−1/(4R), which together with the first identity gives
g′/g=f′/f. Thus 4R C(f′)²=1 for a nonzero differential constant C.
The normalized GS equation on v=0 is 4f′−f/R+α+βR²=0 with f′ taken
in u and R=ρ+u/2. Its solution has the stated term −βR³/5; therefore
R(f′)² cannot be a nonzero constant when β≠0. All cancellations work
for vector-valued physical fields, including angular Jordan chains,
because the only leading scalar acts on the nonzero leading P vector.

## Other continuation steps

The meridional degree-j symbol for n·n≠0 has just the ridge (B×n)(n·X)^j.
Lifting the analytic exponential angular dependence through one meridional
order transfers this necessary condition to the Cartesian symbol; the
nonzero factor G kills the degree-two ridge. Therefore off G(n·n)=0 the
first jet has an analytic determined linear system. To specify the flat
part over the meromorphic field, include iterated covariant derivatives
of *all* the first-jet consistency rows as well as curvature. A finite
set spans those rows over the meromorphic field. At a noncharacteristic
divisor the original analytic normal equation is valid and linear.
On a fixed smaller tangential disk its CK existence radius is uniform
in the size of the initial holomorphic data by homogeneity and the
usual majorant. This justifies continuation from a slice arbitrarily
near the divisor despite possibly large solution norms on that slice.

For the crossing, the normal stable lattice can be truncated at a finite
degree in s to obtain a meromorphic gauge with analytic logarithmic
normal coefficients at generic points of the divisor. Its local sectorial
polynomial bound and the commuting monodromy logarithms give a holomorphic
single-valued adjusted solution row on the punctured product. Negative
Laurent coefficients below the generic bounds vanish everywhere by the
one-variable identity theorem, first in one variable and then in the
other. In a generalized exponent sector the components of a fixed total
degree are finite sums of logarithmic-power monomials, holomorphic on any
chosen local branch near x=0,y≠0. From the original equations both
derivatives of b_j depend only on lower degrees (flux slopes have order
one); once b_j is fixed, a_j is determined by lower orders and b_j.
Divergence then prescribes the y derivative of c_j. The residue as a
function of x satisfies the Euler equation for degree j, and is holomorphic
at x=0 because y≠0. This removes every nonintegral exponent and logarithm.
The expansion converges on the lifted polyannulus, so the resulting
trivial monodromy is an identity of analytic functions. The entire field
extends to the axis. The final formal convergence step uses a full
fundamental matrix of the flat part over the meromorphic field and its
Taylor embedding in the complete fraction field; common constants of
the two meridional derivatives in that field are the complex constants.
