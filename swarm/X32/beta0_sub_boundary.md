# A real excluded third-jet boundary on the beta=0 sub-stratum

Evidence: exact characteristic-zero proof and independently reproduced
symbolic certificate (2.54 seconds, root-lane run). This is a finite-stage
statement on one fixed second jet. It does not exclude the whole slice. The
independent script `beta0_sub_certificate.py` reconstructs the stage3
family, solves the full stage4 equations, and checks the necessary
stage5 identity against M19's original compatibility functional. It
does not read any X32 model export or saved jet mapping.

## Statement

Consider a real invariant MHS jet at the normal form `B0=e_z`,
`dp0=e_x` with

    (c,alpha,delta,d,c1,r,q)=(1,1/2,-1,0,0,0,0).

Here beta=0, alpha+gamma=0 and normalized t=-1/2. Define the physical
third-jet numbers

    A=(1/2)*partial_x partial_y^2 p(0),
    B=(1/2)*partial_y^2 B_y(0),
    W=B0 dot (grad F0 cross grad G0),
    F=|B|^2, G=B.grad F.

The symbols A,B here are scalars, not the full magnetic vector or
its derivative. They are exactly the export coordinates `k3v1,k3v2`.
Every such invariant jet extending through stage5 must satisfy

    P(W,A,B)=W^2-12*W*A+40*W*B+64*B^2
                    -3*W+8*A-32*B+3=0.             (1)

In particular W=2/3 is impossible over the reals, since

    P(2/3,A,B)=64*(B-1/24)^2+4/3>0.                 (2)

Thus the pivot `8-12*W` cannot vanish at a real stage5 solution
on this fixed second jet. Solving (1) for A does not remove a real
component. The conclusion does not hold over the complex numbers:
positivity is an explicitly real argument. Nor does it assert that
the surviving W!=2/3 branch extends to stage12.

## Complete third-jet coordinates

Let A0=[x^3]p, C2=[p^2]C and D1=[p]D. Solving all stage3 equations
gives the following complete affine family, with six independent
parameters `(W,A,B,A0,C2,D1)`:

    p = x-y*z/2 + A0*x^3+A*x*y^2
                  +(-W/4+2*B)*x*y*z-W*x*z^2/4 + O_4,

    B_x = y/2 +(W/4-2*B-1/2)*x*y+(W/2-1/4)*x*z + O_3,

    B_y = -x/2 +(W/8-B-D1/2-1/2)*x^2+B*y^2
                  +(-W/4+1/4)*y*z-W*z^2/8 + O_3,

    B_z = 1-x +(W/4-7/8)*x^2+(-W/8-1/8)*y^2
                  +(-W/4+1/2)*y*z-W*z^2/8 + O_3,

    C(p)=1+C2*p^2+O(p^3), D(p)=D1*p+O(p^2).

These are Taylor coefficients, so the factors of two in the definitions
of A and B are essential. The O terms are free subsequent levels,
not an asserted convergent field. Direct substitution verifies all
original stage3 rows. The invariant stage3 symbol has sixteen columns,
rank ten and hence six-dimensional kernel; the six displayed
parameters are independent, which verifies completeness.

The same substitution gives

    grad F0=(-2,0,0),
    grad G0=(0,-W/2,-W/2).

Therefore the coordinate W is precisely the stated physical triple
product, and W!=0 is equivalent to rank two on this slice. No W
denominator is used in the displayed family or the independent
certificate.

## Recovering the necessary identity from original equations

M19's genuine stage5 condition on a stage4 jet is the linear
homogeneous Taylor part of

    Phi=[Delta,u.grad]F
        +2*u.grad(|grad B|^2+B.curl(u+D*B)).

Equivalently, as an identity of the original residual fields,

    Phi=Delta(u.grad F)
         -2*u.grad((B.grad)div B-B.curl E1),
    E1=curl B+u+D*B.

Parity leaves only the coefficients Phi_y and Phi_z. At the fixed
second jet under consideration, the contribution of the seven free
stage4 symbol directions to these two coefficients has rank one.
Taking its one-dimensional left nullspace eliminates every free
stage4 coefficient. The resulting scalar is exactly

    Phi_z-Phi_y=P(W,A,B)/2,                           (3)

independently of A0,C2,D1 and every fourth-level parameter.

The script verifies this finite algebra without using the nonlinear
model's elimination routines. It forms each top-symbol column by
subtracting two evaluations of M19's original residual, solves the
complete stage4 affine system by exact rational linear algebra, and
substitutes the general solution into both displayed formulas for
Phi. It checks both formulas agree and verifies identity (3)
exactly. Consequently every stage5
solution obeys (1). Equation (2) is an elementary completion of the
square and proves the real exclusion. This argument does not
assume W!=0: the identity itself also holds on W=0.

Reproduction, from the repository root:

    swarm/sw run X32 swarm/X32/beta0_sub_certificate.py

The successful output is saved at `runs/beta0_sub_certificate.txt`:
all original stage3 rows vanish; the complete stage3 affine family has
six independent parameters; the full stage4 block is 40 by 25 with
seven free directions; both Phi formulas agree; (3) and (2) hold
exactly. This is exact rational symbolic computation, not a numerical
residual or a finite-field inference.
