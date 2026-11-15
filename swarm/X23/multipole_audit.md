# Independent audit: homogeneous multipoles and propagation of a regular rank

Auditor: X23 pressure-classification subagent. Evidence: independent code
and proof review, not an independent rerun of the 553-by-553 determinants.
No heavy computation was run for this audit. The recorded 16 certificates
and their source construction were inspected; their nonzero modular
minors, together with X15's geometric upper bound, establish exact
characteristic-zero ranks.

**Verdict: the proposed propagation argument is sound.** It proves that
the full local analytic and formal strain space is the six-dimensional
Euclidean Killing algebra for each certified homogeneous class. It does
not assume that an unknown local mode extends across the domain. In fact
the conclusion extends to every center with R>0 in these fixed profiles,
even if that particular center fails the U guards. U is needed at the
single rank-certified center to invoke X15.

## 1. Seed and matrix audit

`multipole_certificate.py` uses

    H_l^int = rho^l P_l(z/rho), l=2,3,4,5,
    H_l^ext = rho^(-l-1)P_l(z/rho), l=0,1,2,3,
    chi=phi+H, K=partial_phi,
    x0=(3/5,0,4/5).

The `solid` routine correctly expands the Legendre polynomial: each
power `t^k` is replaced by `z^k rho^(l-k)`, and l-k is always even.
Exterior multiplication by `(rho^2)^(-(2l+1)/2)` gives the stated
exterior harmonic. Because rho(x0)=1, its binomial Taylor coefficients
are rational. The delta used for the binomial expansion has zero
constant term, so truncating after power L gives the exact L-jet.

`phi_series` integrates `(R0+x)/((R0+x)^2+y^2)` in y and fixes the
constant branch at y=0; this gives the correct angular potential jet.
The witness coefficients `(-y,R0+x,0)` are exactly the centered
rotation generator. Thus the backgrounds solve the witness system
identically. The reconstruction assertion verifies the harmonic basis
packing rather than simply assuming it.

The independent factorial equation assembly from X12 was inspected.
It encodes `div u`, `[u,grad chi]`, and `u.grad chi-1` in the same
stage layout as M16. Differentiating each quadratic monomial contributes
to both columns, including twice when they coincide, exactly as the
certificate code does. The modular residual is separately checked, and
the resulting matrix is compared entry by entry with M16's different
derivative assembly.

The pivot routine first selects independent columns, then independent
rows of that column submatrix by row-reducing its transpose. The recorded
square determinant is therefore a directly reproducible minor. All 16
records have 553 rows and columns, rank 553, nullity 41, and nonzero
determinant residue. Their residues, in prime order 40009 then 40031, are:

| Class | Residues |
|---|---|
| interior l=2 | 11746, 32734 |
| interior l=3 | 22146, 9946 |
| interior l=4 | 2195, 14389 |
| interior l=5 | 19256, 33836 |
| exterior l=0 | 708, 23468 |
| exterior l=1 | 37823, 29773 |
| exterior l=2 | 21882, 22545 |
| exterior l=3 | 37844, 39728 |

The exact symbolic guards independently use the cylindrical field
`B=(H_R,1/R,H_z)` and the correct orientation
`W=-(F_R G_z-F_z G_R)/R`; all saved G,W values are nonzero rational
numbers. A nonzero minor at either good prime proves a rational rank
lower bound of 553. X15's exact 41-dimensional symmetric-tail family at
the guarded seed proves the matching upper bound, so rank 553 is exact
over Q. No modular upper bound is being misused.

## 2. Precise propagation lemma

Let Omega be a connected open Euclidean domain, and suppose B and K are
analytic there with

    curl B=0, div B=0, K Killing, K!=0, K.B=1.

The potential chi may be defined only locally: all its positive-order
derivatives are unambiguous. Let J(x) be the stage-L linearization at the
centered jets of this fixed background. Its entries are analytic on
Omega. Assume at one point x* in U the exact X15 rank is

    r=n_L-(3L+14).

Fix row and column sets I,J0 of a nonzero r-minor there, and write

    A(x)=J(x)[I,J0], Delta(x)=det A(x).

For one scalar component of the variation strain `S_v(x)`, let q be
its fixed row in the finite stage coordinates. Near x*, the rank is
exactly r by the nonzero minor and X15's upper bound. Moreover
`ker J=T N_L`, and q annihilates this kernel because N_L has symmetric
low projection. Hence q is in the span of the selected rows. Explicitly,

    Delta q = q[J0] adj(A) E_I J,                (A)

where E_I selects the rows I. Both sides are analytic throughout Omega,
and they agree on a nonempty open neighborhood of x*. The real analytic
identity theorem extends (A) to all of the connected domain. This is
applied to every strain component.

No assertion about the rank at singular centers is used in this
continuation. In particular it is not being inferred that Delta stays
nonzero, or that the stage-L rank criterion holds at every center.

## 3. Every local strain mode lifts, including zero/generalized modes

For completeness the lift needed in applying (A) does not require a
spectral decomposition or a finite-type theorem. If

    div v=0, S_v B=0,

then h=B.v is harmonic by X15 LM2. In local analytic flow coordinates of
the nonvanishing Killing field K, integrate `Kf=-h`. Since K commutes
with the Euclidean Laplacian, `K(Delta f)=-Delta h=0`, so Delta f is
K-invariant. Add a K-invariant f0 solving

    Delta f0=-Delta f.

On the local two-dimensional quotient this is a scalar analytic
elliptic equation. Cauchy-Kowalevski, using a noncharacteristic quotient
coordinate, supplies a local analytic solution; its coefficient
recursion also supplies a formal solution. The corrected f is harmonic
and still satisfies Kf=-B.v. X15 LM1 then gives a full linearized
solution `(f,v)`.

This construction applies at every center with K nonzero, even outside
U. It also deals with arbitrary generalized or zero Lie_K modes.

## 4. Cancellation at a possibly singular target center

At any target x0, use the preceding lift of a local analytic or formal
v. Insert its translated finite jet into (A). The linearized equations
vanish identically, giving

    Delta(x) S_v(x)=0

as an analytic or formal identity near x0. Although Delta(x0) may
vanish, its Taylor series at x0 is not the zero series: Delta is a
nonzero analytic function on a connected domain, since Delta(x*)!=0.
The formal power-series ring is an integral domain, hence S_v=0.
The Euclidean Killing equation implies that v is an affine Euclidean
Killing field. Every Killing field satisfies the strain system, proving
the exact six-dimensional result.

This is a statement about actual analytic/formal modes. Finite stage-L
tails at a singular target are not ruled out by the cancellation argument
unless they extend to an all-order formal solution. Nor does this alone
give an ambient nonlinear neighborhood theorem at a rank-singular target.

## 5. Domain and amplitude normalization

For each of the eight multipoles, use

    Omega={(x,y,z): R=sqrt(x^2+y^2)>0}.

It is connected. Although phi itself is multivalued, all derivatives of
positive order are single-valued analytic there, and the constant chi
coefficient is omitted from the stage coordinates. The matrices J and
the fixed minor Delta are therefore global analytic functions on Omega.
Exterior radial powers are also real analytic there because rho>0.

For the general member `chi=C phi+a H_m`, assume `C a!=0` and homogeneity
degree `m!=0`. Multiplying the field by a nonzero constant does not
change V(B). Divide chi by C, then make a positive spatial dilation
`x=lambda y` with `lambda=|C/a|^(1/m)`. The potential becomes
`phi+epsilon H_m`, where epsilon is the sign of a/C. Spatial similarities
preserve the strain system after the natural vector pullback. If
epsilon=-1, reflection of the angular coordinate sends phi to -phi and
leaves the axisymmetric H_m fixed; multiplication by -1 then gives
`phi+H_m`. Thus all nonzero amplitudes in each fixed homogeneous class
are covered by the single normalized profile.

The proof does not cover sums of different homogeneous degrees, nor
uncertified degrees. It does not claim the exceptional set in all
axisymmetric data is empty.
