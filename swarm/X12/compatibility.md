# Explicit compatibility map: all-level real proof and canonical quadratic form

This builds on M18's identity and proposed compatibility map in
`swarm/M18/theorem.md` (read2026-11-14 23:03). M18 discovered the explicit
map; the argument here replaces its finite modular row-rank check by a
surjectivity proof valid at every level over the reals. X12's exact symbol
rank lemma is in extension_certificate.md.

LEMMA. Let L>=4, let B0,u0 be real with B0!=0 and u0.B0=1, and let X be a
stage-(L-1) vacuum witness jet. Then X extends to stage L if and only if

    [Delta(u.grad |grad chi|^2)]_(L-4) = 0.

There are C(L-2,2) scalar coefficients. No generic-rank assumption on X is
needed in this one-level extension statement.

Proof. Write level-L equation values as (d,b,e), where d=div u and b=[u,B]
have homogeneous degree L-2 and e=u.B-1 has degree L-1. Define

    S(d,b,e)=div b+B0.grad d,
    C(d,b,e)=Delta(B0.grad e+B0.b).

Both annihilate the homogeneous symbol. The first assertion follows from
div[u,B]+B.grad(div u)=0. For the second, the curl-free identity

    u.grad |B|^2 = B.grad(u.B-1)+B.[u,B]

follows by expanding both terms on the right. On the homogeneous symbol,
the expression inside Delta is2(u0.grad)(B0.grad)chi_L, which is harmonic.
On a stage-(L-1) zero the lower equation contributions vanish, so S of the
level-L inhomogeneity is zero and C of it is exactly the displayed Phi.

The combined map (S,C) is ONTO its target P_(L-3) x P_(L-4). First choose
b with prescribed divergence (integrate one polynomial component), set d=0,
and leave e free. Next choose e to correct C to any desired polynomial.
This is possible because B0.grad:P_(L-1)->P_(L-2) is onto, and
Delta:P_(L-2)->P_(L-4) is onto. A nonzero directional derivative is onto
by integration in a coordinate along B0. For Laplacian surjectivity, let I
be double integration in z with zero integration constants and D=partial_x^2
+partial_y^2. For a homogeneous target f, the finite sum

    H=sum_(k>=0) (-1)^k I^(k+1) D^k f

satisfies Delta H=f by cancellation; the sum terminates as D lowers planar
degree. Every summand has the required homogeneous degree. Thus S,C are
independent and have total rank C(L-1,2)+C(L-2,2)=(L-2)^2.

By the proved real symbol-rank lemma, (L-2)^2 is the full cokernel dimension
for every nonzero B0,u0. Hence S,C span that cokernel. S is automatically
zero on the inhomogeneity of a lower solution, and C=Phi; Phi=0 is therefore
necessary and sufficient for the affine level-L equations to be solvable.
QED. This proves real one-level sufficiency for every L>=4; it does not assert
that successive Phi conditions have a common zero or force Killing symmetry.

## Canonical quadratic representative

In the normalization B0=e_z used in X12's searches, the constant linear
operator C is simply

    C(d,b,e)=Delta(partial_z e+b_z).

Compute the level10 equation residual with the186 new coefficients set to
zero. These equations are quadratic in the594 lower coefficients. Applying
this fixed28-row operator therefore gives a QUADRATIC polynomial map Psi
of the lower coefficients. On Z9 it equals M18's intrinsically cubic map
Phi; off Z9 the two representatives differ by lower residual terms in the
identity. The canonical representative is sufficient for a constrained
stage9 search and has constant contracted Hessians.

Levels6..9 enter Psi affinely: no product of two variables of level>=6 can
occur in a level10 quadratic equation because2*6>10+1. Thus the same stage9
constraint-fiber elimination can minimize28 explicit equations on19 high
fiber directions, rather than235 equations on205 fiber directions. The
active rank14 is a numerical observation to check, not an assumption of
the lemma. Changing to this objective changes the norm on the compatibility
cokernel and hence can change positive minima; zeros are exactly equivalent.

## Preserve the original weighted objective exactly

The explicit reduction need not change the objective norm. Let T=[S;C]
be the64x235 full cokernel operator at B0=e_z, and W the original positive
diagonal row weights. The symbol image is ker T by the proved rank statement;
in particular it is independent of u0 as long as u0!=0. For a stage9 point
with Phi=C b, the minimal weighted level10 residual over new coefficients is

    min_y ||W (A y+b)||^2 = Phi^T H Phi,
    H = lower-right28x28 block of (T W^(-2) T^T)^(-1).

Proof. Write r=A y+b. Its constraints are T r=(0,Phi). Orthogonal least
norm solution in the W metric is

    r*=W^(-2) T^T (T W^(-2) T^T)^(-1) (0,Phi).

Every other admissible r differs by an element of ker T=im A. Pythagoras
in the positive W metric proves the formula. T has full row rank, hence
its weighted Gram matrix and its inverse are positive definite; so is the
stated principal block H. QED.

projection.py builds integer S,C, computes this metric in Arb, and uses a
Cholesky factor R with R^T R=H. The28 residuals R*Phi therefore represent
the SAME squared objective as the original235 residuals after eliminating
the186 new variables, on Z9. Only14 of the19 stage9 high directions need
be eliminated numerically. The code reconstructs the level10 coefficients
for saved artifacts using a171-column square symbol solve and explicitly
checks agreement of the full235 weighted residual with the28-row objective.
The polynomial graph Hessian remains the same Schur/Lagrange formula.

The formula is proved; its implementation requires comparison against the
independent all235 implementation before use. Current implementation and
validation status are recorded in NOTES.md and runs/.
