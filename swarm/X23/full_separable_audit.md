# X23 independent audit: unrestricted modes for separable vacuum profiles

Evidence: source audit, exact algebraic proof, and inspection of the saved
exact-rational/modular outputs. This audit did not rerun the heavy matrices.
The rank statements below are reproducible exact computations, not floating
rank decisions. All conclusions concern V(B), not nonlinear field existence.

**Verdict:** the completed certificates prove unrestricted analytic/formal
V(B)=Killing for every real separable profile

    chi=C phi+a(z^2-R^2/2)+b z+d log R,

on U, provided C!=0. The case a=0 has empty U. In particular the result is
stronger than the separately proved rotation-invariant-mode exclusion.

## 1. The exact pencil is the correct linearization

Audited `full_separable_pencil.py` and the independent factorial assembly
it imports from X12 `rational.py`. At center (R0,0,z0), the coefficients
used for phi are the imaginary part of

    sum_(n>=1) (-1)^(n+1) (x+i y)^n/(n R0^n),

and those for log R are the real part. The integer parity signs in the
script give exactly these expansions. The polynomial potential contributes
linear coefficients -R0 and 2z0, and x^2,y^2 coefficients -1/2 each. The
harmonic basis reconstructs the omitted z^2 coefficient as +1. The witness
is exactly K=(-y,R0+x,0), so K chi=1 for every pencil parameter d.

The equations are bilinear in potential/witness plus the linear divergence
equation. Differentiating them therefore gives the exact affine pencil
J(d)=A0+d A1. The current script checks the seed residual coefficients of
1,d,d^2 separately over Q. Its row scaling uses a positive nonzero integer
independent of d and hence preserves every characteristic-zero rank.

The 553-square minors are selected by modular pivot columns followed by
pivot rows. Their constant matrices B0 are invertible mod 40009, and
therefore over Q. Their row/column index lists are saved in the two
`runs/full_separable_profile_*.json` files. The degree and complex-rank
scripts repeat the same deterministic selection.

The additional saved check `runs/full_separable_check.json` compares the
entire pencil to M16's independent dense assembly at d=0,1,7,13403 for
both centers. All seed and matrix checks pass. This corroborates the exact
construction; finite samples alone are not used to assert field validity.

## 2. Interpolation has a certified exact degree bound

Write

    f(d)=det(B0_1+d B1_1),   g(d)=det(B0_2+d B1_2),

for centers (1,1) and (2,1). Both lie in Z[d]. The exact rational ranks of
both B1 matrices are 316, as saved in `runs/full_separable_check.json`.
For any matrices of rank(B1)=r, multilinearity of the determinant gives
`deg det(B0+d B1)<=r`: a term using more than r columns from B1 vanishes.
Thus both exact degrees are at most 316.

The profile scripts evaluate at 321 and 322 distinct field points,
respectively, more than this bound, and interpolate by exact Newton finite
differences over F_40009. All interpolation denominators are invertible
since the number of points is less than 40009. Therefore the interpolated
polynomials are exactly the reductions of f and g. This justification
does NOT depend on the SciPy assignment-derived bounds used to choose
the sample counts. The three withheld evaluations also pass at each center.

The output degrees are 277 for f and 279 for g.

## 3. The first degree is preserved on reduction

The exact-rational degree script constructs N=B0_1^(-1) B1_1 and records

    rank N^k = 316,297,287,281,279,278,277,277,
                  k=1,...,8.

For every k>=1,

    deg det(Id+d N) <= rank N^k.

Proof: over an algebraic closure, decompose N into its generalized zero
eigenspace and generalized nonzero eigenspaces. The zero part contributes
1 to det(Id+d N); the remaining total dimension is its degree. N^k is
invertible on that remaining subspace, giving the inequality. Equality
holds when the nilpotent zero part has died, but only the inequality is
needed here.

Thus deg_Q f<=277. Its modular reduction has degree 277, so deg_Q f=277
and its leading coefficient is a unit mod 40009. This is the degree
preservation required in the next step. No degree preservation of g is
required.

## 4. The exact common factor is (d^2+1)^2

The modular polynomial gcd is

    gcd(f mod40009,g mod40009)=(d^2+1)^2.

By itself this does NOT rule out real common zeros over Q: one cannot
infer characteristic-zero positivity from modular factorization. The
additional exact complex-rank calculation closes that gap.

`full_separable_complex.py --exact` realifies each matrix B0+i B1 as

    [[B0,-B1],[B1,B0]].

The exact rational rank is 1102 at each center, hence the Q(i)-rank of
each 553-square matrix is 551. Nullity at d=i is therefore two. For a
matrix pencil, nullity k at a parameter implies determinant multiplicity
at least k there: apply invertible constant row/column operations making
k rows vanish at that parameter, then factor one parameter difference
from each such row. Consequently (d-i)^2 divides both f and g over Q(i).
Conjugation gives (d+i)^2 as well, so

    (d^2+1)^2 divides gcd_Q(f,g).                 (1)

To bound this gcd from above, choose its primitive integer representative
H. Gauss's lemma makes H an integer polynomial factor of both f and g.
Since deg f is preserved mod40009, the leading coefficient of H is a unit
mod40009. Thus deg(H mod40009)=deg H, and H mod40009 divides the displayed
modular gcd. Therefore deg H<=4. Combining with (1) proves exactly

    gcd_Q(f,g)=(d^2+1)^2 up to a nonzero constant. (2)

This proof uses only exact rational matrix ranks and exact finite-field
polynomials. Since d is real, (2) guarantees f(d) or g(d) is nonzero.

## 5. Passing from the two minors to all real fields

The selected nonzero minor might occur at a point outside U. That is
harmless but needs an explicit argument. For the canonical pencil put
k=d^2+1. Direct differentiation gives

    F=R^2-2d+k/R^2+4z^2,
    G=-2R^2+2d+2k/R^2-2dk/R^4+16z^2,
    W=32z[-3+k/R^4+2dk/R^6].

For every fixed real d neither G nor W is identically zero on the
connected domain R>0. Their simultaneous nonzero set is open dense.
A nonzero determinant persists on a neighborhood of its selected center,
so some nearby point belongs to U and has that same 553-minor nonzero.
At that point X15's exact symmetric-tail family gives rank<=553; the
minor gives rank>=553. The exact rank is therefore 553.

`multipole_theorem.md` Lemma 2 then propagates the kernel-to-strain row
identity throughout the connected analytic domain. The proof correctly
clears the pivot determinant before analytic continuation; it does not
assume the unknown v itself extends to the certified center. For formal
germs the determinant is a nonzero formal series and can be cancelled
in the formal power-series integral domain. Therefore every analytic or
formal V(B) germ on U is Killing, without any mode restriction.

Finally, axisymmetric harmonic separability forces exactly the displayed
potential class: g''+g'/R+h''=0 gives
h=a z^2+bz+constant and g=-aR^2/2+d logR+constant. If a=0 then F and G
are functions only of R, so U is empty. If aC!=0, divide chi by C, shift
z to remove b, change the sign of a/C using a reflection of phi plus a
constant sign change of chi if necessary, and apply a positive uniform
dilation. This reduces the potential, up to an additive constant, to
phi+z^2-R^2/2+delta logR for some real delta. These transformations preserve
V(B), the Killing property, and U. Thus the canonical result covers every
real separated profile with nonempty U and C!=0.

## Files checked

- `full_separable_pencil.py`, `full_separable_profile.py`,
  `full_separable_degree.py`, `full_separable_gcd.py`,
  `full_separable_complex.py`, `full_separable_check.py`.
- Their saved JSON/TXT outputs in `runs/`, including exact ranks and
  complete modular polynomial coefficients.
- `multipole_theorem.md` Lemma 2 and the normalization/propagation argument.

No unresolved logical gap remains in this result. It does not classify
nonseparable axisymmetric harmonic profiles, pressure equilibria outside
the separately specified mode class, or nonlinear nonsymmetric germs.
