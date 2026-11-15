# Exact force balance on the M14 family

## 1. Amplitude and pressure reduction

All statements are local on a connected product chart where h>1, g=sqrt(h^2-1), b!=0,
and M14's planar map is invertible. Put q=g/h, c=G/h, j=-b/h and

    psi = z + integral F(s) ds - integral q(t) dt.

In coordinates (s,t,psi), u=partial_s, n=partial_t, the signed volume density is j,
and alpha=n-flat=dt+c ds+q dpsi. For B=beta n, u(|B|)=0 gives beta_s=0 (beta nonzero
and hence of constant sign). Divergence freedom gives (j beta)_t=0. Thus the MOST
GENERAL amplitude for this fixed strong-QS pair is beta=Phi(psi)/j(t), Phi!=0.

The identity (curl B cross B)-flat=i_B d(B-flat) gives exactly

    force-flat = beta (beta c)_t ds
                 + beta ((beta q)_t - beta_psi) dpsi.                 (1)

In the intended equilibrium setting u(p)=B(p)=0, hence p=p(psi). The ds component
of (1) is zero precisely when G=k b for a constant k. Define

    H=1/j^2, R=(q/j)'/j.

The remaining equation is p'=Phi^2 R-Phi Phi' H. If H is nonconstant, differentiation
in t forces Phi'/Phi=lambda constant and R=lambda H+mu, with p'=mu Phi^2.
This uses a point where H'!=0 and then the original identity on the whole chart.
If H is constant, the exact unspecialized identity still applies. We do not identify
an arbitrary pressure with p(psi) unless u(p)=0 is assumed.

## 2. Lemma E: explicit non-Killing strong-QS MHS members

Let (r,phi,z) be local cylindrical coordinates with r>0 and phi a SINGLE-VALUED
local branch. Let A, alpha, k be nonzero real constants and ell be any real constant.
Set L=phi+k log r+ell and

    B = A e_phi + A alpha r L e_z,
    p = A^2 (alpha z - log r - alpha^2 r^2 L^2/2),
    J = A alpha e_r - A alpha (L+k) e_phi + A/r e_z,
    u = -J.

Then div B=0, curl B=J, J cross B=grad p, J.B=-A^2 alpha k, and

    div u=0, [u,B]=0, S_u B=0, u(|B|)=0, B cross u=grad p.

In particular the one-system profiles are C=A^2 alpha k, D=0; C is nonzero.
The generator u is not Killing. |B| varies along B wherever L!=0. The field B is
translation-invariant in z, and the pressure changes by an additive constant under
that translation. This is a local equilibrium, NOT a toroidal candidate.

Proof. The cylindrical divergence/curl formulas give div B=0 and the displayed J.
Direct cross multiplication gives

    J cross B = -A^2 [1/r+alpha^2 r L(L+k)] e_r
                -A^2 alpha^2 r L e_phi + A^2 alpha e_z = grad p.

Dot multiplication gives J.B=-A^2 alpha k. Thus div J=0 and curl(J cross B)=0 imply
[B,J]=0. The identity

    grad(J.B) = 2 S_J B

holds whenever J=curl B and [J,B]=0: write both sides in components and use
(grad B)J=(grad B)^T J, whose difference is J cross J=0. Since J.B is constant,
S_J B=0. These statements give [u,B]=0 and S_u B=0; differentiating |B|^2 along u
then gives zero. Also B cross u=J cross B=grad p. The r,z strain component is
S_u(e_r,e_z)=A/(2r^2), so u is not Killing. Finally

    B(|B|^2)=2 A^3 alpha^2 r L,

which is nonzero where L!=0, and grad p has nonzero z-component A^2 alpha.
All assertions hold identically, not merely to a finite jet order. QED.

Relation to M14: take b=b0 constant, G=k b0 constant, h g'=a!=0,
F'=a F^2 with F!=0, and c2=a,c1=c0=0. The three M14 ODEs hold identically.
Writing F=-1/[a(s-s0)], the planar map integrates explicitly to

    X=b0(s-s0) N,
    theta=F g/b0-k log|s-s0|+theta0.

On a chart with r=b0(s-s0)>0 and phi=theta+pi/2, this gives
g=-a r[phi+k log r+ell]. With Phi constant, B=Phi n/j becomes the displayed B,
with A=Phi/b0 and alpha=a. The original M14 generator differs from the pressure
normalized u=-J by the nonzero constant factor -b0^2/(a Phi).

Global failure: increasing phi by 2pi changes B_z by 2pi A alpha r. Thus B does
not descend to a full annulus around its cylindrical axis. Moreover p_z=A^2 alpha
is never zero; every local pressure surface is a graph in z and cannot be a compact
regular surface. There are no compact nested flux tori for this construction.

## 3. Classification and deformations

Classification of the twisted G=k b branch and exact tangent tests are in progress.
The proof above establishes existence within the lane but makes no assertion about
non-symmetric deformations.
