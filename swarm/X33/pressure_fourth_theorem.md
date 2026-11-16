# X33: the n=6 pressure tail has a nonzero constant fourth obstruction

Evidence: complete finite-level algebraic derivation and exact-Q polynomial
identities. `pressure_fourth.py` computed the identities in 1.308 seconds,
retaining all 29 parameters of X24's Z5 chart. Its independent full-model
finite-difference checks at levels 9 and 10 also passed. No numerical
tolerance or sampled rank is used for the theorem below.

## 1. Setting and statement

Fix X24's generic rational second jet, the chart and notation of
`direct_transfer_theorem.md`. In particular

```
a=k3_6, b=k3_7, L=a-4b-42, W=216-8a+16b,
B0=e_z, dp0=e_x, C0=G0=2.
```

Normalize the leading level-six pressure direction by

```
delta p6=x^6, delta c5=12, delta B5=delta d4=0.     (1)
```

X24's pressure-tail lemma extends (1) through level nine. At level ten,
quotient its 28 complete compatibility coefficients by the rank-nine
first-transfer image from K9 and the rank-six second-transfer image from
level-eight junk. This leaves 13 coefficients on L!=0.

**Theorem P4.** In the rational quotient basis specified in Section 3, the
fourth-transfer column of (1) is the constant vector

```
(15360, 1920, 46080, 0, 0, 0, 0,
 98304/5, 1536, -4096, -1536, -1536/5, -128/5).    (2)
```

In particular it is nonzero everywhere on L!=0. There is no additional
pressure-direction degeneracy divisor on this patch. This is the single
finite level n=6 tested at stage ten, not an all-n formula.

## 2. An explicit representative and its complete verification

Write F=B.B, P=p+F/2, and use X24's cleared equations

```
A=F*curl B+N+D(p)*F*B, N=C(p)*B+grad p cross B,
E2=div B, E3=B.grad p, R=N.grad F.
```

For f=p^6 take the pseudofamily variation, with profile changes evaluated
at the old profile argument,

```
q=f, bvec=-f*B,
Gamma=f'*C-f*C', Delta=-f'*C-f*D'.                 (3)
```

Truncate these coefficient variations through level nine. Add at level
eight the fixed correction

```
H=-(25/28)*x^8-(10/7)*x^7*(2y+z),
b_corr=(H_z,-2*H_x/5,-H_x/5),
q_corr=-H-x^8/14,
Gamma_corr=Delta_corr=0.                          (4)
```

These are X24's Poisson response and pressure-stream correction specialized
to n=6, C0=2, A13=2, A33=1, H12=-1. The leading term remains (1).
The entire cleared linearized system at levels six, seven, and eight
vanishes identically for (3)+(4). At level nine its residual is in the
constant symbol's image. Apply the selected constant symbol right inverse
to its negative to obtain an additional level-nine response, with free
symbol coordinates set to zero. Every row of the symbol equation, and
then every actual linearized level-nine residual row, is checked as an
exact rational polynomial identity. Thus this constructs one genuine
homogeneous tail through nine over every background in the full Z5 chart.

For clarity, the product-rule formulas used for this verification are

```
dC=Gamma(p)+C'(p)*q, dD=Delta(p)+D'(p)*q,
dF=2*B.bvec,
dN=dC*B+C*bvec+grad q cross B+grad p cross bvec,

dA=dF*curl B+F*curl bvec+dN
    +dD*F*B+D*dF*B+D*F*bvec,
dE2=div bvec,
dE3=bvec.grad p+B.grad q,
dR=dN.grad F+N.grad dF.                           (5)
```

The computation keeps B through spatial degree four, p through degree
five, C through profile degree four, and D through profile degree three;
these are all the Z5 coefficients. It does not use the old second-transfer
code's truncation to a third-jet background for this fourth-transfer
calculation. The code's symbol matrices and row conventions are the same
as M19's complete compatibility lemma.

The highest-stage equations are affine in variations beginning at level
six: their weight is at most nine, while the product of two level-six
unknowns has weight at least ten. Therefore (5) is the exact change in
this high affine block, not merely an approximation to a nonlinear change.

The higher background coefficients cancel from the resulting compatibility
column. The order argument explaining this cancellation is independently
given in `pressure_fourth_audit.md`: for alpha=F*(2f+(1-F)f'), the old
cleared pseudofamily residual is alpha*u, up to terms above the required
orders on Z5. The only apparent higher term alpha8 enters compatibility
via D alpha8 and is removed using

```
D alpha8=-u1.grad alpha7-u2.grad alpha6.
```

Using an arbitrary Z3 background instead of Z5 would not justify discarding
the off-shell residual terms. The full Z5 polynomial verification above
independently prevents that error.

## 3. The exact quotient calculation

Let r10 be the complete level-ten linearized cleared residual of the
constructed tail. Put Phi=Ccal10*r10. The coefficient order is M19's order
on homogeneous degree-six spatial monomials. The only nonzero coefficients
are its first seven entries:

```
Phi[0]=-112*k3_1+192*k3_2-336*k3_3-248*k3_4-864*k3_5
       +880*a-1952*b-26152,
Phi[1]=-96*k3_1+288*k3_3+3744*a-1920*b-61728,
Phi[2]=-192*k3_4+768*a-9024,
Phi[3]=4800*b+43680,
Phi[4]=7680,
Phi[5]=1920,
Phi[6]=28800.                                    (6)
```

The other 21 coefficients vanish. These identities are saved in
`runs/pressure_fourth_Q.forcing.json`. In particular all k4 and k5
dependence has cancelled before either quotient. Modulo the planar part
of the first-transfer image, the spatial polynomial in (6) is simply

```
(-192*k3_4+768*a-9024)*x^5*z
  +7680*x^4*y*z+1920*x^4*z^2.                     (7)
```

Here is a precise specification of the quotient basis, so (2) is
reproducible without guessing row conventions. Let T9 be the first-transfer
matrix of K9 at stage ten from `Direct(8).first(9)`. Its rank is nine.
Let Q be the transpose of the exact rational nullspace basis of T9^T
returned by the script's RREF convention. Thus Q has shape 19-by-28.
Let M8 be the saved direct second-transfer matrix, with shape 19-by-7.
Its columns and rows use that same Q. Set

```
I=(0,1,2,3,4,5), J=(0,1,2,3,4,6),
A8=M8[I,J],
d=det A8=-6959155094759669760000*L.
```

This is the previously proved nonzero minor on L!=0. Writing y=Q*Phi,
form the remaining 13 compatibility coefficients, with i=6,...,18,

```
h_i = y_i-M8[i,J]*A8^(-1)*y_I.                    (8)
```

The exact adjugate identity `A8*adj(A8)=d*Id` is verified. The 13 numerator
polynomials `d*y_i-M8[i,J]*adj(A8)*y_I` are saved in
`runs/pressure_fourth_Q.numerators.json`. They equal d times the 13
constants in (2), respectively. These are polynomial identities, not
just a common-gcd statement. For example the first numerator is exactly

```
-106892622255508527513600000*L = 15360*d.
```

Every nonzero numerator has exactly one factor L, which cancels the L
already inverted in the quotient; the remaining four numerators vanish.
Equations (6), the fixed rational Q recipe, the saved M8 matrix, and the
adjugate calculation give a finite exact verification of (2).

## 4. Why the quotient tests all possible later corrections

Any two extensions of (1) through stage nine differ by a homogeneous tail
starting at level seven. Off L, Theorem DT implies that a leading level-seven
tail surviving through nine is its pressure line. X24's pressure-tail lemma
extends that line through ten, so it supplies no new compatibility image.
Tails starting at eight contribute precisely the rank-six M8 image modulo
the first-transfer image from K9. Tails starting at nine contribute precisely
that rank-nine T9 image. Level-ten unknowns do not enter Ccal10 compatibility.

Thus (8) is the complete remaining obstruction to extending the level-six
pressure direction, independent of the selected representative through nine.
The c6,c7 gauges remove only pressure tails already extendible through ten
and do not change this image. The nonzero first coordinate of (2) therefore
proves Theorem P4. The argument is restricted to L!=0; on L=0 the additional
level-seven survivor can change the image, so cancellation of L in (8) must
not be extrapolated to that branch.

## 5. A 24-coordinate stage-ten core with no new guard

**Corollary P24.** On LW!=0 over this fixed second jet, the stage-ten problem
has a component-preserving presentation by at most 26 rational equations
in 24 low coordinates. Its only nonconstant denominator guard is L!=0;
W!=0 is the independent geometric guard. No X24 769-minor guard is needed.

Proof. Theorem DT already reduces the system to 27 rational equations in
24 low coordinates z and one remaining pressure-tail coordinate t. The
first 14 conditions, through stage nine, are independent of t. Choose the
last 13 conditions in the quotient basis (8) and normalize t so its leading
variation is (1). They have the form

```
h_i*t+b_i(z)=0,
```

with h given by (2). The first such equation gives
`t=-b_0(z)/15360`, a division by a nonzero constant only. Substitute this
expression into the other twelve and retain the earlier fourteen
conditions. This removes one coordinate and one equation, yielding
24 coordinates and 26 conditions without changing the zero set over LW!=0.
The functions b_i(z) may have powers of L in their denominators, inherited
from the earlier six-square inversions, but no new denominator is required.
No algebraic independence of these 26 equations is asserted. QED.

The 25/27 intermediate model remains valid, and an implementation may
retain it to control polynomial growth. The specific normalized pressure
coefficient in (2) need not equal a raw coefficient in an arbitrary exported
row basis; an implementation must perform the stated row transformations
or verify a suitable unit coefficient directly. A raw coefficient is not
authorized for inversion merely by this coordinate-free nonvanishing fact.

## 6. Uniform high-block rank on the fixed-second-jet off-L chart

**Corollary P769.** At every point of the entire Z5 chart over this fixed
second jet with L!=0, the homogeneous stage-ten matrix on levels 6,...,10
has rank 769 and a 26-dimensional kernel. Its kernel has zero level-six
projection. The submatrix of levels 7,...,10 has rank 676 and the same
26-dimensional kernel. W!=0 is not needed for this linear algebra claim.

Proof. The level-six leading symbol space has dimension 13. The first
transfer reduces it to seven dimensions; the second transfer reduces it
to the pressure line off L; this line survives the third transfer but is
killed by Theorem P4 at the fourth. Every vector in the full stage-ten
homogeneous kernel therefore has zero level-six part.

Filter the remaining kernel by its lowest nonzero level. Its level-seven
projection has dimension one (the pressure line), its level-eight
projection after removing those tails has dimension one, its level-nine
projection has dimension seven, and its terminal level-ten part has
dimension 17. The upper bounds follow from the first and second transfer
ranks. Equality follows from the explicit pressure extensions at levels
seven and eight, completeness of the first transfer at nine, and the full
terminal symbol at ten. Their distinct leading levels make these tail
vectors independent. Thus the kernel dimension is

```
1+1+7+17=26.
```

There are 795 columns at levels 6,...,10 and 702 at levels 7,...,10.
Consequently their ranks are 795-26=769 and 702-26=676. The matrices are
affine high blocks at every Z5 point, and the order identities and transfer
constructions above only require the stated low compatibility. They do
not require the inhomogeneous stage-ten equations to have a solution. QED.

In particular, whenever an inhomogeneous stage-ten extension is solvable,
its level-six part is unique and can be expressed rationally using only
L and nonzero constants as denominators on this slice. This strengthens
the previous existence of a nonempty rank patch; it still does not imply
that any of the nonlinear consistency equations are solvable.

For an actual germ whose fifth jet lies in this slice, the rank statement
gives a nonzero 769-minor at that point. It persists in a neighborhood in
the full variable-base jet space. Combined with X24's structural tail
bound, its recentering argument yields fifth-jet determination and the
same conditional finite-type conclusion there. One must use that ambient
minor and recentering argument: differentiating equations while artificially
holding this fixed second jet constant would not be justified. No all-n
transfer identity, formal solution, or global equilibrium is constructed.

### 6.1. The full maximum-rank-drop locus is exactly L=0

**Corollary PD.** On the same entire fixed-second-jet Z5 chart, L=0
implies that the stage-ten 795-column high matrix has rank at most 768
and that its 702-column tail submatrix has rank at most 675. Combined
with Corollary P769, the locus where the full high rank drops below its
maximum 769 is exactly L=0. This does not claim that the rank is exactly
768 at every point of L=0.

Subsequent exact third-transfer calculations do prove equality everywhere
on this divisor: `extra_third_on_divisor_theorem.md` gives full rank768,
tail rank675, and zero level-six kernel projection. Its proof uses
additional constant row identities beyond the lower bound proved here.
It explicitly does not infer an ambient finite-type theorem on L=0.

**Proof.** On L=0 construct the following homogeneous tails through
stage ten:

1. One tail starts at level seven: X24's pressure direction and its
   three-generation extension.
2. Two independent leading tails start at level eight: Theorem DT's
   two-dimensional second-transfer kernel there. Their first responses
   and their stage-ten extensions exist by the complete symbol
   compatibility lemma. The quotient condition means that the required
   level-nine symbol adjustment is available; all its first-transfer
   pivots are constant.
3. Seven independent leading tails start at level nine: its
   first-transfer kernel, followed by a level-ten response.
4. Seventeen independent tails consist solely of the terminal symbol K10.

The hypotheses for these constructions hold at every Z5 point on the
fixed slice. They do not require an inhomogeneous high extension. The
distinct leading levels show that these spaces contribute independently;
within the level-eight and level-nine contributions their leading
vectors are independent by their respective kernel theorems. All 27
vectors lie wholly in the levels-seven-through-ten columns. Therefore

```
dim ker A_tail >= 1+2+7+17 = 27,
rank A_tail <= 702-27 = 675,
rank M <= 795-27 = 768.
```

Corollary P769 gives rank 769 at every point off L, proving the stated
rank-drop locus. Additional level-six or level-seven survivors could
lower the rank further on L=0; this argument deliberately leaves that
possibility open. QED.

**Polynomial divisibility consequence.** Every 769-by-769 minor of the
high matrix, restricted to the polynomial Z5 chart, is divisible by L
in `Q[k3_1,...,k5_11]` with the retained 29 chart parameters understood.
Indeed F0=1 on this slice, so every truncated inverse-F coefficient is
a polynomial in the jet coordinates. The chart itself is polynomial
over Q and has only constant denominators. Thus each such restricted
minor Delta is a polynomial over Q, including minors using the original
uncleared E1,Q row convention.

Divide Delta by the monic linear polynomial `a-4b-42`, treating a as
the polynomial variable. The remainder is the substitution
`Delta(a=4b+42)`, a polynomial in the other 28 independent parameters.
Corollary PD makes it zero at every parameter value. Hence it is the
zero polynomial, and L divides Delta. Equivalently, the common zero
set of all 769-minors is precisely the divisor L=0; no assertion about
their multiplicities or a particular generator of their ideal is needed.

In particular X24's specifically named nonzero-769-minor patch lies
entirely in L!=0 at this fixed second jet. That named minor can have
additional zeros off L; the converse inclusion is not asserted. The
L=0 branch belongs wholly to the named minor's complement, although it
remains necessary when seeking exclusion of the full fixed-second-jet
problem rather than only X24's retained-minor chart.

## 7. Reproduction and independent checks

`pressure_fourth.py` writes the exact force column, the 13 numerator
polynomials, their factors, and the check summary under
`runs/pressure_fourth_Q*`. All 29 low parameters are symbolic until the
identities have been established. The reference point is used only for
the independent full `Model.residual` finite-difference checks and to
cross-check X24's nonzero high-block certificate; its values are L=166/9,
W=-808/9. The low background is not claimed to solve stage ten.

`pressure_fourth_audit.md` independently checks the pseudofamily identities,
orders, corrections, and completeness of the quotient. These checks
support an exact finite-level theorem, not a numerical field candidate.
