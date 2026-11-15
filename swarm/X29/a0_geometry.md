# X29: a=0, rank-one transverse flux Hessian

Status: **exact necessary identities proved; no characteristic-zero
stage-eleven exclusion derived**. The modular exclusion of the selected
slice (a,h,k,r,t)=(0,1,1,2,1) must retain its computational evidence level.
This note does not assume a closed axis, definite flux Hessian, or nested
tori. It does not produce a vacuum QS germ.

## 1. The common field line and its transported linearization

Let B=grad chi and u be a C3 solution of the normalized vacuum witness
system near a point with a=0 in the invariant second-jet normal form.
Write H=DB, v=u-B and N=Dv. Since [v,B]=0 and v=0 at the point, v
vanishes on the B integral curve gamma through it: along that curve
v'=H v, and the initial value is zero. Consequently u=B and |B|^2=1
on gamma, using u.B=1. The curve is parametrized by unit speed when
its parameter lambda is chosen by gamma'=B.

At the initial point,

    H0=[[0,h,k],[h,0,0],[k,0,0]],
    N0=[[0,r-h,0],[t-h,0,0],[-2k,0,0]].                    (1)

Differentiating [v,B]=0 and evaluating where v=0 gives

    N'=[H,N].                                             (2)

Also v.B=1-F throughout the neighborhood, F=|B|^2. Differentiating
at gamma gives

    N^T B=-grad F=-2 H B,    N B=0,    B'=H B.             (3)

The symmetry and trace-free properties of H follow from curl B=div B=0.
Equations (2)-(3) are necessary along any such common field line.

If B cross u=grad psi, then dpsi=0 on gamma. At its initial point the
normal plane is span(e_x,e_y) and the transverse flux Hessian is

    Q=diag(h-t,r-h).                                      (4)

This follows by differentiating B cross v=grad psi and using v=0:
the normal Hessian is e_z cross N restricted to the normal plane.

## 2. What the stratum t=h actually means

On t=h and k(r-h)!=0, Q has rank one, whereas rank two of (F,G) remains:

    W=4k^2(h-r)!=0.

The matrix N0 is nilpotent of index three:

    N0^2 has sole nonzero entry (3,2)=-2k(r-h),   N0^3=0.

Thus this stratum is not excluded by the second-jet rank guard, and
nilpotency is preserved by the transport equation (2).

Let A solve A'=H A with A(0)=I. Then

    B=A e_z,        N=A N0 A^-1.

Put M=A^T A. Equations (3) imply

    (M e_z)'=-N0^T M e_z,
    M e_z=exp(-lambda N0^T)e_z.

For t=h this last vector is exactly

    M e_z=(2k lambda, -k(r-h)lambda^2, 1).                (5)

This is an exact necessary transport identity. It is not locally
inconsistent with positive definiteness of the Euclidean pullback
metric M.

## 3. The transport identities alone have no local contradiction

The following construction concerns only matrix data along a curve,
not an actual three-dimensional vacuum witness solution. It shows why
(1)-(5), including positivity, are insufficient for the desired exclusion.

Set

    w(lambda)=(2k lambda, -k(r-h)lambda^2),
    C(lambda)=exp(2 lambda [[0,h],[h,0]]),
    M(lambda)=[[C+w w^T, w],[w^T,1]].                    (6)

For real lambda, C is positive definite with determinant one. By its
Schur complement, M is positive definite with determinant one and has
the required third column (5). Moreover M(0)=I and M'(0)=2H0.

There is a local analytic matrix A with A(0)=I satisfying

    A'= (1/2) A^-T M'.

Indeed this is an analytic ODE near I. Differentiating A^T A shows
A^T A=M. The matrix

    H=A'A^-1=(1/2)A^-T M' A^-1

is symmetric and trace free, the latter because det M=1. It has initial
value H0. Define B=A e_z and N=A N0 A^-1. Then |B|=1, B'=HB,
N'=[H,N], NB=0 and N^T B=-2HB, the last identity following from the
third-column differential equation in (5). All the necessary transport
identities above therefore hold with precisely the desired initial data.

Again, (6) supplies only a compatible one-dimensional path of first
spatial derivatives. The full three-dimensional equations and their
higher compatibility conditions are not checked and may fail. In
particular this is not a counterexample to a potential stage-eleven
nonexistence theorem. It explains the negative result of this analytical
attempt: the common-field-line identities, nilpotency and real positivity
do not themselves yield that theorem. A polynomial certificate or an
additional transverse compatibility identity is still needed.
