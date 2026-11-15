# Independent proof audit: genericity, global theorem, and explicit examples

Evidence: **written mathematical audit** by the delegated genericity
agent. This audit does not supply an independent third implementation of
the modular matrix assembly. It checks the analytic/topological
implications and the arithmetic-to-characteristic-zero inference; the
two existing matrix implementations remain the computational evidence.

## 1. Root theorem

`theorem.md`, Sections1--3, is sound under the hypotheses stated there.

The analytic Cauchy equation has unit coefficient of `psi_zz`, so CK
applies with arbitrary analytic f,g,P,I subject to the listed axis
constraints. The Hessian entries follow by evaluating GS at its critical
point. Positive definiteness, R0>0 and I0!=0 yield actual nested small
tori and a nonzero circular-axis field, rather than merely formal jets.
The guard derivatives follow directly from

    F=(psi_R^2+psi_z^2+I(psi)^2)/R^2,
    G=(psi_z F_R-psi_R F_z)/R.

At the axis all derivatives of I through grad psi vanish, giving the
listed F gradient, G gradient and invariant cross. In particular d>0
implies the vertical-line slope of G is nonzero. Thus the theorem's
near-axis guard assertion is unconditional in its chosen data class.

The finite-data genericity argument is valid: the selected determinant
coefficients are rational in free finite Cauchy/profile coefficients,
and a witnessed nonzero numerator polynomial cannot vanish on any open
ball of those coefficients. This proves density on every nonempty open
sign component, without requiring that each component contain a
separately certified seed. Finite polynomial perturbations establish
density also in fixed-disk analytic norms; no global elliptic Cauchy
well-posedness is asserted. All-stage exceptionality is a subset of
stage9 exceptionality. In finite polynomial data families, the relevant
coefficient ring is Noetherian; hence both exact exceptional sets are
relative real algebraic sets, even though no generating basis is
computed. This last statement is not an effective classification.

The global theorem correctly uses one accepted X18 regular center,
analytic continuation of the *same affine* Killing field, and compact
regular pressure surface completeness. Bounded flow lines exclude both
translations and screws of nonzero pitch, leaving a rotation. Jet
closeness alone is not claimed to preserve compactness. The theorem
correctly permits a changed rotation axis and profiles, and correctly
retains the full-stage or physical-(L+1)-jet topology.

No correction was required. When the improved axis coefficient
certificate is incorporated, the explicit coefficient order should be
stated as113 (finite data order123 is a safe bound), not as the exact
characteristic-zero order of vanishing: modular valuation113 only
proves that the coefficient of t^113 is nonzero over Q and that the
characteristic-zero valuation is at most113.

## 2. The three explicit examples and their topology

`examples.md` and `theorem.md` Section4 are sound. Independent hand
derivations checked the following exact identities.

Writing q=R^2, one has `Delta_* =4q partial_qq+partial_zz` on
axisymmetric scalars. For

    H6=q^3-12q^2z^2+8qz^4-3q+2,

the q part is `24q^2-96qz^2` and the z part is its negative.
Thus `Delta_*H6=0`, and the stated GS identity follows with
`I I'=-2d` and `P'=-(8+2c)`. The circular-axis Hessian is exactly
`diag(8+24e, 2(c+d-12e))`. Each of the three chosen parameter values
has positive entries.

For the first example, the graph formula in w=z^2 has a strictly
positive coefficient `2q+1`, and the cutoff7/8 is below the R=0
barrier level1. For the second example, `q=1/2` is an impenetrable
barrier of value1/4 for the axis-containing component; cutoff3/16
is lower, and `q-1/2` is positive throughout its closed disk. This
barrier is necessary because other remote components need not be
compact; the proof correctly restricts to the axis-containing one.

For the shaped example, factoring the z=0 term gives

    f(q)=(q-1)^2(q+26)/24,
    b(q)=1+2q-q^2/2,
    f'(q)=(q-1)(3q+51)/24.

On 0<q<2 the coefficient b is positive and the w derivative
`b+2qw/3` is positive. The two q barriers have values at least13/12
and7/6, above cutoff3/4. Consequently each positive level below the
cutoff is one smooth oval, all disks are compact, and rotating them
produces the claimed nested solid-torus geometry. The current-profile
square roots remain positive: the worst shaped cutoff value is7/12.

The three center values of psi are respectively3/4,1/8,31/48;
substitution into each A-4d psi gives exactly1. This verifies that
all local Taylor/profile coefficients used by the arithmetic test are
rational. Each center is strictly inside the certified solid torus.
The conversion from a nonzero modular673-minor to a rational lower
bound is valid, and X18's independent symmetric-tail dimension supplies
the required upper bound. None of the prose infers an upper bound from
a modular rank. The exact guards stated in the tables were recomputed
by the lane's separate symbolic script; this audit did not rerun that
script and does not mislabel those recomputations as a third run.

## 3. Axis-minor arithmetic algorithm

The implementation `axis_minor_valuation.py` uses the same fixed
characteristic-zero cleared minor at each prime. At the Solov'ev
witness, every centered B and p coefficient is a polynomial in t of
degree at most2; the cleared Jacobian entries have degree at most20.
The proof includes the profile-column truncation: centered p has zero
constant term, and every profile-bearing row has spatial degree<=7,
so k>=8 contributes zero. Polynomial interpolation at21 distinct
finite-field t values therefore reconstructs each entry exactly.
The extra evaluation checks are useful validation but are not used
to justify the degree bound.

The subsequent t-adic Schur algorithm is exact. An invertible constant
pivot block B(t) is a unit matrix over the power-series ring. Row/column
permutations and the identity

    det A = sign * det B * det(D-C B^(-1) E)

preserve the determinant's valuation and leading coefficient as
recorded. When the residual constant matrix is zero, dividing every
entry by t raises the determinant valuation by its current size.
The tracked unit is multiplied by the constant pivot determinant and
the permutation signs. Precision is decreased only on these uniform
t divisions. Starting precision40 exceeds the largest consumed
invariant-factor exponent24, so the final nonzero constant determinant
is resolved before precision is exhausted.

The two reported coefficient residues25905 at40009 and18025 at40031
are therefore exact reductions of the same t^113 coefficient of the
fixed integer-polynomial determinant. Either nonzero residue proves
that coefficient is nonzero in characteristic zero. Lower coefficients
could vanish modulo these primes without vanishing in characteristic
zero, so only the upper bound113 on its rational valuation is inferred.
No numerical rank or floating-point interpolation enters this logic.

The second prime independently repeats arithmetic on the same matrix
construction; it does not constitute a second mathematical algorithm
for the valuation. The original matrix is the separately implemented
cleared Cartesian assembler, with the original rational-J assembly
already independently audited in X25.

## 4. Restricted axis-mode conditions

Pending the completed `axis_conditions.md`; this section will be
updated after reading its full argument and hypotheses.
