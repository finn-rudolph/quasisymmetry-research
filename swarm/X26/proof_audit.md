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

No correction was required. The improved axis coefficient certificate
is now incorporated in `genericity.md`: the coefficient order is113
and finite data order123 is a safe bound. This is not called the exact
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

## 4. Restricted axis-mode conditions: reflection and infinite codimension

**Verdict:** `axis_conditions.md`, Sections3--5, gives valid necessary
conditions for precisely its stated class of rotation-invariant strain
modes that extend analytically or formally to the circular magnetic
axis. The all-order arguments do not assume convergence of a formal
series. The codimension conclusion does not apply without these mode
and extension hypotheses.

The elimination identity

    A=(R/I^2)[r^2 A_R-qr(A_z+Z_R)+q^2 Z_z]

follows directly from the last three equations (4): multiply the
eta_R equation by r, the eta_z equation by -q and then use the fourth
equation. Because q and r vanish linearly at the axis, A_m uses only
mode terms through degree m-1 and flux terms through degree m.
Divergence then determines Z_m up to h_m x^m. This triangular property
is the key point in both induction arguments and holds as claimed.

If the flux through degree m is even in y, the recurrence gives A odd
and Z even through that degree, including every possible h_m x^m.
The top new odd flux term is harmonic because the GS forcing at
degree m-1 involves only lower flux terms and preserves parity. Its
normal Cauchy datum g^(m)(0) gives exactly

    g^(m)(0) Im[(x+i y)^(m+1)]/(m+1)!.

At eta-gradient degree m the top flux enters by its first derivatives
times the normalized shear Z_x(0)=1. All other terms have eta_R even
and eta_z odd, so their closure is odd in y. The displayed odd flux
term contributes the even coefficient
`2 g^(m)(0)/(I0 rho (m-1)!)` of x^(m-1). This coefficient cannot be
cancelled by the known terms or by h_m. Thus the reflection induction
in Theorem A is valid, not just a low-order pattern extrapolation.

Inside the even subspace, the only new mode freedom h_m contributes
to closure by

    gamma m(m-1) h_m x^(m-2)y/(I0 rho).

This was independently checked by substituting
`delta Z_m=h_m x^m`, `q_1=alpha x`, `r_1=gamma y` in (4).
Its coefficient is nonzero because gamma!=0. The new f^(m+1)(0)
contributes the even harmonic polynomial Re[(x+i y)^(m+1)] divided by
(m+1)!. Twice its mixed derivative has x^(m-4)y^3 coefficient

    f^(m+1)(0)/(3 I0 rho (m-4)!), m>=4.

This is distinct from the only monomial affected by h_m. All earlier
h coefficients depend only on the earlier flux data. Theorem B
therefore forces f^(5),f^(6),... successively and has the claimed
triangular nonzero Jacobian. This proves unbounded codimension for the
restricted invariant-mode locus in the specified finite-jet sense;
additional conditions may cut it down further. It proves neither
convergence nor sufficiency of the forced series.

## 5. Explicit first even obstruction

The six GS relations (16) were independently re-derived by Taylor
expansion of

    psi_xx+psi_yy-psi_x/(1+x)+I I'+(1+x)^2 P'=0.

The x^0,x^1,x^2,y^2,x^3,xy^2 coefficients give exactly the stated
g,w,f,h,k,l. In particular k has coefficient -1 on the free fifth
derivative j, and l has coefficient +1. Formula (17) therefore has
j coefficient -2g; its closure remainder -H/(6g) has coefficient
1/3, agreeing with the all-order proof at m=4.

The long polynomial H is supported by the exact symbolic recurrence
in `axis_even_shear.py`. This audit separately checked its Solov'ev
specialization algebraically, rather than importing X25's expression.
With g=2c,a=8,u=e=24,w=f=2g and h=l=i=0, direct collection of (17)
gives

    H=g^3[-227328+386748g-211488g^2+21120g^3].

Consequently -H/(6g) is exactly

    -16 c^2(7040c^3-35248c^2+32229c-9472),

as claimed. This is an independent consistency check on the
normalization, signs and first nontrivial coefficient. The audit did
not perform a second full symbolic derivation of all terms of H;
the exact recurrence script is the reproducer for that larger identity.

Section6's angular-exponent conclusions are supplementary to the
audited reflection/codimension argument. The proof's explicit scope
limitations remain essential: excluding axis-extended invariant modes
does not exclude off-axis nonperiodic germs, higher angular modes, or
finite rank-failure tails without an actual compatible mode.
