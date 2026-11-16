# Independent audit of the level-six pressure tail at its fourth transfer

Sections 1--5 record the audit before the computation. Sections 6--8
audit the completed exact-Q result and prove its consequences. All
calculations use X24's fixed generic second jet and the exact
29-parameter Z5 chart. The structure subagent owns `pressure_fourth.py`;
this note does not modify that implementation or run a Python/CAS job.

## 1. Exact cleared pseudofamily identities

Write the original residuals as E1,E2,E3,Q, and the cleared residuals as
`A=F E1`, `R=F Q`, where `F=B.B` and
`u=(C(p)B+grad p cross B)/F`. For a scalar one-variable function f,
use the infinitesimal changes at the old profile argument

```
q=f(p), b=-f(p)B,
Gamma=f'C-fC', Delta=-Cf'-D'f.
```

The total composed profile changes are `dC=f'C`, `dD=-Cf'`. Direct
product differentiation gives

```
du=(f'+f)u, dF=-2fF,
dE1=a*u-f*E1, a=2f+(1-F)f',
dE2=-f*E2-f'*E3,
dE3=(f'-f)*E3,
dQ=(f'-f)*Q-2C*f'*E3.
```

Consequently, with `alpha=F*a`, the **cleared**, fully off-shell identities are

```
dA=alpha*u-3f*A,
dR=(f'-3f)*R-2C*F*f'*E3.                          (1)
```

The terms multiplying residuals must not be silently dropped before
checking their orders. In particular the cleared dA coefficient is
not literally just alpha*u off shell. The factor three in (1) comes
from `dA=F*dE1+dF*E1`.

For f=p6 on a Z5 background, `A,E2,Q,R=O(4)` and `E3=O(5)`, where
O(k) means every spatial coefficient of degree below k vanishes. Also
`f=O(6)`, `f'=O(5)`. Thus the omitted dA and dR terms are above spatial
degree eight, as are dE2 and dE3 above their stage-ten row degrees
eight and nine respectively. Through the rows needed at stage ten,
the only pseudofamily residual is therefore alpha*u in A. A stage-four
background alone does not justify the same complete statement:
`(f'-f)E3` can then have degree nine, exactly the stage-ten E3 degree.
The full Z5 chart supplies the required extra vanishing.

The complete stage-ten system is affine in increments starting at
level six: two such increments have total weight at least ten, but
stage-ten equations have weight at most nine. Accordingly the
infinitesimal identities determine exact finite differences of the
truncated equations for this tail problem.

## 2. Fixed corrections and the level-nine response

At the fixed second jet, `c=2`, `h=A33=1`, `kappa=A13-1=1`, and
the normalized strain entry `t=H12=-1`. X24's explicit n=6 correction is

```
tau=2y+z,
H=-(25/28)x8-(10/7)x7*tau,
b_corr=(H_z,-2H_x/5,-H_x/5),
q_corr=-H-x8/14.                                  (2)
```

The first part of (2) cancels the degree-six curl residual; the
`-x8/14` pressure stream cancels its next compatibility. To check the
coefficient directly, X24's formula gives the remaining degree-five
compatibility `8*c*h*n*t*x5=-96x5`. Here
`w=(-4,4,0)` and `w.grad Delta(-x8/14)=96x5`, so the cancellation has
the required sign and magnitude.

Add (2) to the pseudofamily coefficients through level nine, then
solve the entire level-nine symbol residual with the same constant
right inverse used in the direct transfer construction. The complete
symbol row vector, rather than just the selected pivot rows, must
vanish after this response. The proposed implementation's check of
every level-six through level-nine linearized cleared row is the
right stronger verification. It prevents a compatibility or profile-
composition mistake from being hidden by a later quotient.

The full pseudofamily has level-ten coefficients as well, but they may
be omitted when computing Ccal10: their contribution is in the image
of the constant level-ten symbol, annihilated by Ccal10. This omission
must not be described as a full level-ten residual cancellation.

## 3. Why cancellation can remove fourth/fifth-jet dependence

A generic level-six fourth transfer can depend on the fifth jet; the
old `Direct.coupling` routine was intentionally truncated for only two
generations and is unsafe here without further work. The proposed
general product-rule engine using the complete Z5 background avoids
that assumption. The following argument explains the expected special
cancellation for this pressure tail.

Alpha is a function of p,F and starts at spatial degree six. Since
`u(p)=C*E3/F` and `u(F)=Q`,

```
u(alpha)=alpha_p*C*E3/F+alpha_F*Q=O(9).             (3)
```

Indeed alpha_p has order at least five, alpha_F has order at least
five, E3 has order five and Q order four. Write homogeneous terms as
alpha6,alpha7,alpha8 and u0,u1,u2. The degree-seven coefficient of
(3) is

```
D alpha8=-u1.grad alpha7-u2.grad alpha6,
D=u0.grad=-partial_y+2partial_z.                    (4)
```

The degree-eight old A residual is
`alpha6*u2+alpha7*u1+alpha8*u0`. Its contribution to Ccal10 is
`2D(e_z.curl(...))`. The alpha8 term appears only through
`-2 partial_x D alpha8`, because u0=(0,-1,2). Formula (4) eliminates
it. Alpha6 uses only the second jet; alpha7 and u2 use at most the
third jet. Thus this old residual's compatibility depends at most
on the third jet and is affine in its nine chart parameters.

The correction (2) starts at level eight, so its stage-ten coupling
has remaining coefficient weight at most two and also uses only the
third jet. The level-nine residual used to construct its final
response uses only third-jet coefficients by (1)-(2); the constant
symbol inverse therefore makes that response affine in the third
jet. Its subsequent first coupling uses only the fixed second jet.

These observations justify expecting the complete fourth-transfer
forcing to lose its independent k4/k5 dependence. They also show
which identities must be checked if the full polynomial engine leaves
such dependence: it should not be removed by substituting k4=k5=0
without an explanation. An exact computation finding zero derivatives
with respect to every higher chart parameter is a useful direct
check of this cancellation. The implementation should retain all
29 parameters until that check succeeds.

## 4. The correct quotient and its gauge scope

At stage ten the full compatibility has 28 components. The first
transfer from K9 has constant rank nine. Quotienting this image leaves
19 components, with exactly the row convention used in the direct
n=8 second-transfer matrix. On L!=0 that 19-by-7 matrix has rank six.
Quotienting its image leaves 13 components of the pressure forcing.

This quotient is complete for adjustments beginning after the leading
level-six pressure direction on **L!=0**. The possible level-seven
junk is determined at its second transfer except for the pressure
tail, whose third transfer vanishes through stage ten by X24's
universal tail lemma. Level-eight junk can contribute exactly the
six-dimensional second-transfer image. Level-nine symbol freedom
contributes the preceding nine-dimensional first-transfer image.
The terminal level-ten symbol affects none of Ccal10.

On L=0 an additional level-seven direction survives its second
transfer and may contribute at stage ten. Hence the same 13-component
quotient cannot be used as a complete fourth-transfer test on L=0.
The proposed route is restricted to L!=0 from the start.

The c6=c7=0 gauges remove only the level-seven and level-eight pressure
tails, already known to vanish through stage ten. They therefore do
not change the image being quotiented or the surviving fourth-transfer
coefficient of the level-six tail. A different choice of particular
level-nine response changes the forcing by im T9 and hence also has
no effect. Normalization must nevertheless be recorded: the proposed
leading tail has `q6=x6`, `Gamma5=12`. If the existing model uses a
unit profile-coordinate basis, its column may differ by the nonzero
constant factor twelve.

## 5. What a factorization would and would not prove

Let y be the 19-component forcing after the first quotient, and let
M be the direct n=8 second-transfer matrix. Select its certified
six-square minor A=M[I,J] with determinant `d=c*L`, c a nonzero rational
constant. On L!=0 the 13 remaining numerators may be formed as

```
N=d*y[Ic]-M[Ic,J]*adj(A)*y[I].                     (5)
```

The response exists if and only if every component of N is zero.
This follows by solving the selected equations and using the exact
rank-six bound; it is not merely a necessary projection. The
implementation should verify the adjugate identity and selected
equation cancellation and should preserve the L guard when using (5).

A polynomial gcd of the thirteen components is **not** enough to prove
that their common zero set is exactly a divisor. For example a gcd W
does not exclude an additional locus where all remaining cofactors
vanish off W=0. To conclude that the pressure coordinate is solvable
at every point with LW!=0, sufficient certificates include:

- one component equal to a nonzero rational constant times powers of
  L and W, with positive W power if W is the proposed obstruction;
- an explicit polynomial combination of the components equal to such
  a product;
- a rigorously verified unit-ideal certificate for the residual
  cofactors after saturation by LW.

Nonzero evaluation at the saved rational Z5 point, where
`L=166/9` and `W=-808/9`, is a useful implementation/rank check but
does not give a pointwise theorem over the whole LW chart. A new
factor would require another branch or guard; it must not be absorbed
silently into W.

If a coefficient vector is proved nowhere zero on LW!=0, at least
one local row can solve the remaining pressure coordinate, leaving
24 low variables and 26 consistency conditions. A single global
presentation over the whole chart additionally needs a globally
invertible chosen coefficient or an explicit partition into pivot
charts. The already proved 27-equation/25-variable presentation is
valid without this further result and should not be replaced before
the fourth-transfer certificate succeeds.

## 6. Completed exact-Q certificate and source audit

The completed run is `runs/pressure_fourth_Q.json`, with the full
28-component forcing, 13 numerator polynomials and factors in the
corresponding `.forcing.json`, `.numerators.json` and `.factors.json`.
The reported run took 1.308 seconds. Its evidence is exact polynomial
arithmetic over Q, together with the preceding written derivation;
it is not a floating-point rank test or a modular extrapolation.

The implementation was read independently after completion. It loads
all 29 low-chart parameters and checks the complete stage-three,
four and five residuals. Its product-rule variation is precisely (1)
of `direct_transfer_theorem.md`. No independent k4/k5 coordinate is
discarded. The base magnetic field through spatial degree four,
pressure through degree five, composed C,D through degree four,
and composed C',D' through degree four suffice: the displayed tail
has q of order six, b of order six, and profile Gamma of order five.
Thus dN has order five and grad(dF) has order five; coefficients of
base quantities beyond the retained orders cannot enter a stage-ten
row. The level-eight correction and level-nine response have still
higher leading orders. In particular the potentially dangerous
gradient in R is applied to dF retained through degree nine, not to
a prematurely truncated degree-eight expression.

The explicit profile formulas have the required indices. For f=p6,
the coefficient of t^(5+j) in Gamma is (6-j)c_j, and that in Delta
is -6c_j-jd_j. Through level nine, j<=3 for Gamma and j<=2 for Delta;
the different bounds come from the levels of c_k and d_k. The code
uses exactly these bounds. Truncating the tail itself at level nine
does not affect its image under Ccal10, as explained in Section 2.

All cleared linearized rows at levels six, seven and eight vanish
identically. A constant symbol right inverse supplies the level-nine
response, and every transformed symbol row is checked, including the
compatibility rows. The completed level-nine residual is then checked
again directly. Thus the tail really survives through stage nine on
the entire 29-parameter Z5 chart. The stage-ten first quotient uses
the same deterministic left-nullspace convention as `Direct.second()`
at n=8. The embedded M8 matrix preserves the first nine chart-variable
positions and appends 20 zero exponents, so it is the same polynomial
operator in the larger ring. Its chosen determinant is checked to be
a nonzero constant times L. The implemented adjugate is checked by
the exact identity A*adj(A)=det(A)*I. Consequently formula (5) is the
actual complete quotient on L!=0.

Put

```
d = -6959155094759669760000 * L.
```

In the saved quotient-row order 6,...,18, the exact answer is

```
N = d * h,
h = (15360, 1920, 46080, 0, 0, 0, 0,
     98304/5, 1536, -4096, -1536, -1536/5, -128/5).
```

This audit separately checked all three integer coefficients of
every nonzero saved numerator: its a coefficient times the denominator
of h_i equals -6959155094759669760000 times the numerator of h_i;
its b coefficient is -4 times its a coefficient and its constant
coefficient is -42 times its a coefficient. The four zero entries
were checked as well. This is an independent exact integer check
of N=d*h, without relying on the factorization routine or gcd.
For example the first numerator is exactly 15360*d. Therefore the
reduced coefficient is nonzero at **every** point with L!=0. There
is no additional divisor, codimension-two common-zero locus, W
factor, or new pivot guard hidden in this conclusion.

The independent full nonlinear `Model.residual` finite-difference
checks at levels nine and ten passed at the saved rational Z5 point,
where L=166/9 and W=-808/9. These are supplementary implementation
checks at one point; the universal product rule, order bounds and
full exact polynomial identities carry the quantifier over all Z5.

The leading pressure vector is normalized by q6=x6, with Gamma5=12.
The entries of h are constant in this particular source normalization,
choice of symbol responses and quotient basis. Under another basis
the numerical vector may change, and an arbitrary parameter-dependent
basis may make its entries nonconstant. The invariant statement is
that the fourth-transfer map on the one-dimensional pressure survivor
is nowhere zero on L!=0. One must not interpret 15360 as a universal
geometric scalar, a coefficient in an unnamed exporter coordinate,
or a quantity valid at other second jets.

## 7. Global off-L elimination and full high-block rank

**Lemma.** Over any characteristic-zero field, the entire fixed-second-
jet stage-ten problem on L!=0 has a presentation by 26 rational
equations in 24 effective variables. Its only possible nonconstant
denominators are powers of L. The geometric W!=0 guard is imposed
separately. At every Z5 point of this fixed-second-jet chart with
L!=0, whether or not a stage-ten extension exists, the homogeneous
stage-six-through-ten matrix M has rank 769, its levels-seven-through-
ten submatrix A_tail has rank 676, and ker(M) projects to zero at
level six.

Proof. The direct second-transfer theorem already gives 27 rational
equations in 25 variables after the two finite pressure gauges and
three rank-six eliminations. The variables are 24 low parameters and
the level-six pressure coordinate. Choose that last coordinate with
leading q6=x6. Its full homogeneous response through level nine is
the one constructed above, up to additions starting at higher levels.
Those additions contribute precisely the images removed in Section 4.
The first of the 13 final quotient rows therefore has coefficient
15360 on this coordinate. It solves the coordinate globally on L!=0;
substituting it into the other equations removes one equation and one
variable. Previous solves inverted only constants and L, so this
solve introduces no new nonconstant denominator. This proves the
26/24 presentation and preserves the extension/existence locus.
It does not assert 26 independent constraints or any dimension.

For the homogeneous rank claim, first restrict to tails beginning at
level seven. The first-transfer rank and the n=7 second-transfer
rank force its leading coefficient into the single pressure line.
That line admits a response through stage ten by the universal
three-generation pressure-tail construction. After subtracting this
response, the tail begins at level eight. The n=8 second-transfer
rank similarly leaves one pressure line, again with a response
through ten. Subtract it. The remaining level-nine leading data
are the seven-dimensional first-transfer junk, and the last
level-ten symbol kernel has dimension 17. All four choices have
different leading levels, so their dimensions add without overlap:

```
dim ker(A_tail) = 1 + 1 + 7 + 17 = 26,
rank(A_tail) = 702 - 26 = 676.
```

Now let a vector lie in ker(M). Its leading level-six data must first
lie in the seven-dimensional first-transfer junk and then, by rank
six of M6, in its single pressure line. If that line has coefficient
t, subtract t times the constructed response through stage nine.
The residual has zero level-six part and vanishing rows through nine.
At stage ten its possible forcing is exactly the image of T9 and M8:
the only level-seven survivor after its second transfer is the pressure
tail, which has zero third transfer, while level-eight junk and
level-nine symbol data give M8 and T9. Hence the remaining quotient
condition is t*h=0. Since h_0=15360, t=0. Thus every kernel vector
has zero level-six projection and ker(M)=ker(A_tail) as vector spaces
under the natural zero-padding inclusion. It follows that

```
dim ker(M)=26, rank(M)=795-26=769.
```

The argument is about the homogeneous affine block over a Z5
background. It never assumes the inhomogeneous stage-ten equations
are solvable. Clearing E1,Q does not change this full high-block
kernel: multiplication by F, with F0=1, is triangular and invertible
on the rows; the extra variation terms E1*dF and Q*dF have order at
least nine for a level-six variation over Z5 and lie beyond stage-ten
E1,Q rows. This identifies the ranks with X24's original-row matrix.
QED.

Adjoining separate inverse guards for L and W gives 26 variables and
28 equations. These are effective presentation counts after forgetting
the terminal fiber variables, not counts for the full stage-ten jet
space. The equations have not all been exported or their common zero
set decided merely by proving this size reduction.

## 8. Finite-type consequence and its limits

At every real fifth jet in the fixed-seed Z5 chart with L!=0, Section 7
gives a nonzero 769-square minor of the original full-variable-base
matrix M. It need not be X24's particular saved minor Delta. Choose
one such minor at that point. It stays nonzero in a neighborhood in
the full low-jet space. X24's structural 26-tail upper bound persists
on the relevant variable-base Z5 neighborhood, with the fixed-seed
nonzero B,dp,C,G and normalized-strain guards kept open. Thus the
same rank identities, local rational level-six reconstruction and
closed first-order system from Theorem F apply there. Every formal
or smooth solution germ starting at this fixed-seed fifth jet, **if
one exists**, is determined by its fifth jet; every such smooth germ
is analytic. The optional physical W guard restricts this statement
to the rank-two stratum without changing the rank calculation.

This proves that the union of finite-type minor charts contains the
whole fixed-seed L!=0 locus. It does not prove that the single named
Delta is nonzero throughout that locus, nor that the same formula
for L describes the finite-type locus at other second jets. In
particular, one must not differentiate a reconstruction while
artificially keeping the second jet fixed: germ uniqueness uses
the open full-variable-base minor chart just described.

Nothing in this calculation decides the L=0 branch. Formula N=d*h
must not be specialized by cancelling d on that branch, because the
chosen six-square inverse ceases to exist there. Extra level-seven
survivors can also enter the fourth-transfer quotient on L=0.
Nor does a nonzero homogeneous obstruction prove that the
inhomogeneous system is empty; it fixes a high coordinate in terms
of the remaining low ones. No field, real solution, further
continuation, or nested flux torus has been constructed.

No result about formal extension, analytic fields, or nested compact
flux tori follows merely from a fourth-transfer coefficient or a
smaller finite algebraic presentation.
