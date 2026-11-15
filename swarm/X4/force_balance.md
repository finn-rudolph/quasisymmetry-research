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

## 3. Lemma R: classification of the twisted non-Killing Riccati branch

Hypotheses: the regular M14 chart above, F nonconstant, nonzero twist n.curl n,
nonzero B=beta n satisfying div B=0, u(|B|)=0, and force balance with u(p)=0.
Then, on each regular connected local chart,

    b=b0 constant, G=k b0 constant, k!=0,
    h g'=a!=0 constant, F'=a F^2,
    Phi=Phi0 constant, p'=a Phi0^2/b0^2.

Consequently, up to the coordinate constants and Euclidean motions, ALL such
fields are precisely Lemma E. In particular no additional beta(psi) branch remains.

Proof. Section 1 gives G=k b. The twist formula in M14 is
tau=-q^2 (G/g)'/j=-k q^2 (b/g)'/j, so k!=0 and (b/g)'!=0.
First work where g'!=0 and put v'=g'/b, w=b/g. Define

    Acal=h g g'/b, Bcal=h(g'+g b'/b), Ccal=h b'.

M14's three ODEs say that Acal,Bcal,Ccal are affine polynomials in v, with slopes
a=c2, d=c1/k, e=c0/(1+k^2). Direct differentiation gives

    Acal w^2-Bcal w+Ccal=0,
    w_v=w(Bcal/Acal-2w).                                      (2)

Here Acal and w are nonzero, and w_v!=0. Let

    Delta=Bcal^2-4 Acal Ccal,
    K=a Bcal-Acal d, N=a Ccal-Acal e.

K and N are constants. Differentiating the first equation of (2) and using both
equations gives the polynomial relation

    (K-Delta) w=N.                                           (3)

We claim N=0. Otherwise D=K-Delta is nonzero and w=N/D. Substitution in (2) gives
Acal N^2-Bcal N D+Ccal D^2=0. Thus D divides Acal as real polynomials. If D is
constant, w is constant, a contradiction. Otherwise Acal and D are proportional
nonconstant linear polynomials, so w=f/Acal with a nonzero constant f. Clearing
denominators in (2) gives f^2-Bcal f+Acal Ccal=0. Its quadratic coefficient is
a e=0; a!=0, so e=0. Since Delta has degree at most one, its quadratic coefficient
d^2-4 a e is zero, hence d=0. The linear coefficient of the preceding identity
then gives a Ccal=0, so Ccal=0 and N=0, another contradiction. This proves the claim.

Equation (3) now gives Delta=K constant. Write T=Bcal-2 Acal w. Since
T^2=Delta and w_v=w T/Acal!=0, T is a nonzero constant. Differentiating T gives
0=d-2w(a+T). The nonconstant w forces d=0 and T=-a. In particular a!=0, and
T^2=K=a Bcal gives Bcal=a. Thus w=a/Acal, and (2) gives Ccal=0. Returning to t,
b'=0, h g'=a, c1=c0=0, c2=a, exactly as stated.

The exceptional possibility g'=0 on an open set is incompatible with twist.
There h,g are constant. The integrability equation for the nonconstant F has
coefficients alpha1=k h g b'/b and alpha0=(1+k^2)h b', both constant in t.
Since k,h,g!=0, both b'/b and b' are constant, forcing b'=0 and hence twist zero.
Therefore the set g'!=0 is dense. Each of its connected components has h g'=a!=0
constant; continuity prevents such a component from having a boundary with g'=0
inside the chart. Thus g' never vanishes in the connected chart under discussion.

Finally H=h^2/b0^2 is nonconstant and R=h g'/b0^2=a/b0^2 is constant. The force
identity p'=Phi^2 R-Phi Phi' H, differentiated in t, forces Phi'=0, and yields
the displayed pressure derivative. This proves completeness. QED.

Dimension: in a fixed cylindrical frame the magnetic fields have four constants
(A,alpha,k,ell). Rotation around the axis absorbs ell. Including arbitrary axis
position (two parameters) and orientation (two), the local magnetic-field family
has dimension eight; equivalently three intrinsic constants plus a five-dimensional
Euclidean orbit. Pressure has one irrelevant additive constant. Without pressure
normalizing u, its constant scaling supplies one more pair parameter. This count
describes this translation-invariant branch, not all nearby solution germs.

## 4. Deformations

The full-system finite-field audit is complete; see `tangent.md`, `cubic_audit.md`,
and `result.md`. One magnetic-symmetry-breaking tangent survives to level14, and
mixed quadratic-null directions have second-order lifts. At level10 both such
branches fail the exhaustive cubic audit at two split primes. This does not prove
characteristic-zero rigidity. No inference about convergent non-symmetric solutions
follows from Lemmas E or R alone.
