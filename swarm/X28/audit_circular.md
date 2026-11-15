# Independent audit of the fixed-slice algebraic certificate

Evidence: exact rational and finite-field computation with a written
algebraic implication below. All audit computations ended successfully.

Sources audited: `circular_reduced.py`, `circular_solve_reduced.py`,
`circular_compat.py`, `circular_certificate.py`,
`runs/circular_certificate.json`, and `circular_theorem.md`.
The recurrence/code audit is in `audit_reduction.md`, Section9.
The independent certificate implementation is `audit_circular_certificate.py`;
its complete output is `runs/audit_circular_certificate.txt`.

The audit implementation uses SymPy polynomial quotient/remainder and
inversion. It does not import the producer's handwritten extension-field
arithmetic or its minor routine.

## 1. Exact rational branches, not just modular solutions

Let F be the degree-eight polynomial displayed in `circular_theorem.md`.
The two original order-two equations, before division, are

```
-(64 b20 z-32 b20+192 b2c z-48 b2c-58z-223)/48 = 0,
(32 b20-5)/96 = 0.
```

Their coefficient determinant in `(b20,b2c)` is `(4z-1)/3`.
Thus b20=5/32 is forced even before making any generic division, and the
displayed b2c formula is unique away from z=1/4.

After this substitution, the order-three coefficient determinant in
`(b31,b33,j,I4)` is **6z**. Therefore I4 is uniquely determined with the
other three variables whenever z!=0. It is not a free lower-profile
direction that could repair a later obstruction. The producer's earlier
augmented matrix happened to include a redundant I4 column after
substitution; the final four-column system and certificate correctly
remove it. No result depends on treating that column as free.

The selected order-four block in `(b40,b42,b44,P2)` has determinant
`-768(2z+1)/125`. After solving it, the remaining original equation is
exactly

```
F(z)/(61440 z(2z+1)(4z-1)^3)=0.
```

The left-null compatibility in the producer has the opposite sign;
the zero set is identical. The singular values z=0,1/4,-1/2 were
independently substituted into **all original equations**, without
pre-fixing b20. Each specialized polynomial ideal has Groebner basis
`[1]`, so none was discarded. The removable extra value z=1/2 also gives
the unit ideal.

The audit independently substitutes every rational branch formula into
all 17 stored constant/positive/negative first-harmonic residual
coefficients over the number field `Q[z]/(F)`. Every remainder is exactly
zero. Every denominator is coprime to F. Thus the formulas give genuine
solutions of the reduced base/first-variation equations over Qbar, not
only solutions after reduction modulo107. An exact Sturm computation
counts four real roots.

These facts prove the claimed equality of the reduced algebraic solution
set with the eight simple roots of F, four real. They make no assertion
that a nonlinear family or an exact spatial field exists.

## 2. Irreducibility and the modular obstruction

At p=107, F retains degree8. Its monic reduction f has the ascending
coefficient array

```
(92,22,93,35,8,64,13,106,1).
```

The independent audit verifies

```
z^(107^8)=z mod f,
gcd(z^(107^4)-z,f)=1.
```

Since2 is the only prime divisor of8, these are the complete Rabin
irreducibility conditions for a degree-eight polynomial. Thus f is
irreducible, and the primitive integer polynomial F is irreducible over
Q by Gauss's lemma and preservation of degree under reduction.

The audit independently rebuilds all eighteen entries of the six-row,
three-column augmented quadratic matrix from the saved exact mode4
expressions and rational branch formulas. Every entry agrees with the
JSON certificate. In ascending powers of the residue class of z, its
coefficient two-minor and augmented three-minor are respectively

```
D2=(50,96,93,91,74,37,46,43),
D3=(63,3,3,81,44,86,48,53).
```

Both are nonzero in the field `F_107[z]/(f)`.

Here is why this rules out **every** conjugate branch. All coefficient
and polynomial denominators reduce to units at this prime; this was
checked during independent rational-function evaluation. If the rational
minor were zero in `K=Q[z]/(F)`, its legitimate reduction would be zero
in `F_107[z]/(f)`. D3 is not zero, so the minor is a nonzero element of K.
Because F is irreducible, evaluation at any complex root of F is an
injective field embedding of K. Hence the minor is nonzero at every
root, including all four real roots. The augmented system has rank at
least3 while its two geometry columns have rank at most2, and therefore
has no solution in `(k2,t2)` at any branch. D2 also proves that the
geometry-column rank is exactly2.

This argument does not use approximate root locations or floating-point
rank tolerances. Modular vanishing of the base equations alone would
not have justified exact branch existence; Section1's rational checks
are essential to that separate assertion.

## 3. The three-parameter implicit-function assertion

Order the eleven reduced unknowns as

```
(b20,b2c,b31,b33,j,I4,b40,b42,b44,P2,z).
```

The three successive nonzero block determinants are

```
(4z-1)/3,       6z,       -768(2z+1)/125.
```

After eliminating those ten variables, the last scalar equation is
the rational multiple of F in Section1. At a root of F its derivative
along the eliminated branch is

```
F'(z)/(61440 z(2z+1)(4z-1)^3).
```

Consequently the full eleven-by-eleven Jacobian determinant, restricted
to the branch in this equation/variable order, is

```
-F'(z)/(5000(4z-1)^2).
```

It is nonzero because F is irreducible in characteristic zero and hence
separable, and the denominator is nonzero. Independently, the audit
constructs every entry of the full Jacobian from the original eleven
equations, evaluates it in the residue field, and eliminates it. The
determinant has ascending coefficients

```
(44,25,35,95,41,106,96,65),
```

and equals the displayed rational derivative formula in that field.

The original recurrence coefficients depend analytically on
`lambda=(eta,nu,P)` while eta and nu are nonzero. The analytic implicit
function theorem therefore gives a unique local analytic continuation
of each real reduced branch as these three parameters vary. This is
a branchwise assertion; the four distinct real branches over the same
lambda are not identified with each other.

To obtain an explicit four-component local obstruction, use the nonzero
two-minor of the geometry columns to solve two quadratic equations for
k2,t2. Insert that analytic solution in the other four equations. The
result is an analytic map `Phi_branch(lambda)` with four components.
Its zero set is exactly the quadratic compatibility set in that local
branch and gauge. The nonzero augmented minor makes at least one of
these components nonzero at the certified point; continuity gives an
open neighborhood of nonvanishing. This proves the local factorisation
asserted in `circular_theorem.md` without claiming a global, common
orthogonal-residual norm for all branches.

## Scope retained in the audit

The result fixes the stated normalization and stellarator symmetry, with
one nontrivial first axis Fourier mode. Arbitrary second-order mean or
other Fourier corrections cannot affect the second-order mode4 test;
the reason is proved in `audit_reduction.md`, Section9. Additional
first-order modes, different parameter regions, resonant homogeneous
beta branches, and singular limits require separate analyses.

No denominator branch, lower-profile freedom relevant to C5, or
terminal geometric coefficient was silently fixed in the certified
problem. The certificate is a finite formal obstruction, not a complete
nonexistence theorem for quasisymmetric equilibria.

## 4. Independent audit of the exceptional P=2 branch

The separate calculation `circular_exceptional.py` / `circular_exceptional.md`
specializes the unsolved parametric recurrence at
`eta=-1,nu=1/4,P=2,z=1/4`. This avoids dividing by the vanishing generic
factor z-nu. The parametric implementation differs from the previously
audited fixed-parameter recurrence only in replacing its rational
coefficient domain by the exact rational-function domain in nu,P
(or eta,nu,P), with identical geometric formulas and truncation rules.

`audit_circular_exceptional.py` independently evaluates the saved
unsolved equations at this specialization. Its complete output is in
`runs/audit_circular_exceptional.txt`. The original two order-two
equations both become `(32b20+505)/96=0`, so b20=-505/32 and c=b2c remains
free. The order-three coefficient determinant is3/2, and the selected
order-four determinant is -1152/125. Thus the displayed substitutions
are unique polynomials in c and introduce no finite exceptional
denominator values. All seventeen stored constant and first-harmonic
residual coefficients vanish exactly modulo

```
Fc=165888c^3-3651456c^2+26577000c-63531533.
```

The audit rebuilds all nine entries of the three-row quadratic augmented
matrix directly from the unsolved parametric second-order data. They
match the producer matrix. Its determinant reduces modulo Fc to

```
Nc/8388608,
Nc=31984524672c^2+193943185512c-1668853623661.
```

An independently assembled five-by-five Sylvester matrix, using two
shifted Fc coefficient rows and three shifted Nc coefficient rows,
has exact determinant

```
56705555436443496402870818870372122640592666624.
```

It is nonzero, proving Fc and Nc have no common complex root. Hence the
quadratic augmented determinant is nonzero at every first-order branch,
while only two geometric unknowns are available. There is no quadratic
extension. This implication does not require irreducibility of the
cubic. Its independently checked discriminant is
`-124375976479765319122944`, and exact Sturm counting gives one real root.

The same symmetry, first-axis-mode and finite-formal limits apply as
in the fixed P=1/8 result. This audit does not extend the exceptional
exclusion to every nonzero nu on P=2,z=nu.

## 5. Subsequent all-nu audit on P=2,z=nu

The later symbolic calculation closes the limitation at the end of
Section4. `circular_exceptional_symbolic.py` and
`circular_exceptional_symbolic2.py` retain nu symbolically while fixing
P=2 and z=nu. `audit_exceptional_symbolic.py` independently checks that
extension; output is `runs/audit_exceptional_symbolic.txt`.

The order-three determinant is24nu^2, and the chosen order-four
determinant is -18432nu^2/125. The remaining cubic in c has leading
coefficient15552nu^6. Every branch formula and the two quadratic minor
remainders have denominators consisting only of nonzero numerical
constants and powers of nu. Thus for nu!=0 no exceptional divisor was
lost, the cubic remains degree3, and the rational formulas describe
every possible finite first-order branch on this stratum.

The audit independently verifies all seventeen stored first-order
residuals over Q(nu)[c]/(F). It rebuilds all twelve entries needed for
the two quadratic augmented minors from the unsolved recurrence and
checks their remainders modulo the cubic. It then independently
assembles the five-by-five Sylvester matrix for each pair consisting
of the cubic and the corresponding minor numerator. Domain-polynomial
determinants reproduce both reported resultants exactly:

```
constant * nu^20 * R48(nu),
constant * nu^24 * R56(nu),
```

where the named residual factors have degrees48 and56. Their gcd is1
over Q. Independently their reductions modulo101 retain those degrees
and also have gcd1. Hence there is no nonzero complex nu at which both
resultants vanish. If a first-order branch extended quadratically,
both minor numerators would vanish at its c value, forcing both
resultants to vanish. This contradiction proves the entire nonzero-nu
exceptional stratum is obstructed on the stated particular beta branch
(or when that branch is forced by the nonresonance hypothesis).

This independent check uses full symbolic parameter polynomials, not
sampling of nu. It leaves the general resonant beta alternatives and
the nu=0 limit outside its scope.
