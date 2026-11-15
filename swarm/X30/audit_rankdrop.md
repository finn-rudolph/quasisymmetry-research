# Independent audit: the all-eta high-profile rank drop

**PASS, exact algebra.** This audits the certificate for `y=3,w=2`, where
the fourth-order high-profile coefficient matrix loses rank. Here
`y=eta^4`, `w=eta²*z/nu`, and `x=nu²`; these are the normalized near-axis
coordinates, not the unrelated conic certificate coordinates.

The source construction and complete geometric hypotheses are in
`scope_audit.md` and the scope agent's rank-drop proof. The independent
checks are `audit_rankdrop.py`, with successful output and metadata in
`runs/audit_rankdrop.txt` and `runs/audit_rankdrop.json`. They took less
than one second and used no floating-point arithmetic.

## Exact pressure elimination

The auditor reads the two pressure quadratics in
`runs/scope_rankdrop.json`, constructs their four-by-four Sylvester
matrix directly, and computes its determinant over Q. It obtains exactly
the reported nonzero numerical factor times `x² R(x)`, where `R` has
degree 12 and nonzero constant term. This does not reuse the producer's
resultant routine.

Eliminating the quadratic term between those two equations recovers the
saved rational pressure formula `p=N(x)/D(x)`. The auditor verifies this
formula as an exact rational identity, proves `gcd_Q(R,D)=1`, and
substitutes it into both quadratics. Both resulting numerator
remainders modulo `R` vanish exactly. In particular no root of `R` was
lost by the pressure denominator. The condition `x!=0` is already
required by the nonzero-transform hypotheses.

## Independent reconstruction of the quadratic obstruction

The auditor does **not** read the producer's rational or modular matrix
entries as its inputs. It reopens the uneliminated direct normalized
recurrence through physical order 3. For the three doubled-harmonic
equations it clears only the original monomial denominators in `y,nu`
and removes a common nonzero power of `nu`. It checks the resulting
even parity in `nu` coefficient by coefficient, identifying `nu²=x`.

The lower-profile rational expressions and the pressure formula are then
evaluated directly in `F_101[x]/(R)`, using python-flint polynomial
arithmetic. This differs from the producer's symbolic rational
substitution followed by SymPy modular reduction. Every denominator is
independently inverted using an extended gcd; none has a common factor
with the reduced `R`.

All nine entries agree with the recorded certificate. The auditor then
forms the determinant by the six signed products explicitly. Its
ascending coefficient array is

    (24,81,24,98,57,72,9,34,84,91,2,61).

The reported inverse

    (31,93,29,99,57,22,88,90,92,63,36,66)

multiplies it to `1` modulo the monic reduction of `R`, whose ascending
coefficients are

    (5,84,29,53,72,61,82,31,25,4,88,52,1).

Degree 12 is preserved upon reduction. No irreducibility assumption on
`R` is needed: the inverse proves that the determinant is coprime to
every factor of `R` modulo 101.

## Characteristic-zero implication

All rational denominators in the pressure elimination and the three
quadratic rows are nonzero on the roots of `R`. Clear those denominators
to obtain an integer numerator for the augmented determinant. If this
numerator had a common nonconstant rational factor with `R`, choose a
primitive integer common factor. Since the leading coefficient of `R`
is nonzero modulo 101, the degree of every primitive factor of `R` is
preserved at that prime. The common factor would remain nonconstant
after reduction and divide the reduced determinant numerator, contrary
to the explicit inverse. The denominator reductions are units, so they
cannot hide a common factor. Thus the rational determinant is nonzero
at every complex root of `R`.

At a putative first-order branch the three doubled-harmonic equations
have only two second-order geometric unknowns `(k2,T)`. Their augmented
three-by-three determinant is nonzero at every possible pressure
branch, so the equations are inconsistent. This excludes the isolated
high-profile rank-drop stratum for nonzero real `nu` on the specified
particular beta branch. It is a finite formal obstruction, not a
classification of exact equilibria or a convergence result.
