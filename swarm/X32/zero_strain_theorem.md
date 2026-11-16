# Every zero-strain invariant pressure second jet has a symmetric extension

Evidence: characteristic-zero proof below, using the analytic
Cauchy--Kowalevskaya theorem. This is a local germ theorem. It does not
construct compact tori or a field without continuous Euclidean symmetry.

## Theorem Z

Fix arbitrary real numbers

    c != 0, alpha, delta, d, c1, r, q,
    beta=delta+1, gamma=alpha-c-d,
    kappa=(c1-d)/c,
    2*t=c*(alpha+gamma)+q-r+delta+kappa.

Suppose t=0. Then there are real-analytic germs B,p,C,D at the origin
which satisfy the full one-system exactly, are invariant under the
stellarator involution `I(x,y,z)=(x,-y,-z)`, and have

    p(0)=0, dp0=e_x, B0=e_z,
    C(0)=c, C'(0)=c1, D(0)=d,
    DB(0)=[[0,alpha,beta],[gamma,0,0],[delta,0,0]],
    Hess p(0)=[[r,0,0],[0,q,-alpha],[0,-alpha,-beta]].

Their algebraic witness u is a nonvanishing pressure-function multiple
of a nonzero affine Euclidean Killing field xi. In particular these
germs have a continuous Euclidean symmetry. If delta is nonzero,
the germ can additionally be chosen to satisfy

    dF wedge dG != 0 at the origin,
    F=|B|^2, G=B.grad F.

Every such second jet therefore extends through every finite invariant
stage, including stage12; if c*delta is nonzero it has an extension
passing the rank-two guard. Higher profile coefficients and higher
field coefficients are supplied by the construction, not fixed
arbitrarily in advance.

## 1. The Killing field forced by the normalized second jet

Set

    b=c*alpha+q, e=c*beta-alpha,
    u0=(0,-1,c), omega=(0,e,-b),
    xi=u0+omega cross (x,y,z)
       =(b*y+e*z,-1-b*x,c-e*x).

Thus xi is a Euclidean Killing field with xi0=u0. It transforms as
`xi(Ix)=-I xi(x)`. Put `h=|xi|^2`; then h0=1+c^2>0, so xi and h
remain nonzero in a neighborhood of the origin.

The derivative of the algebraic witness specified by the second jet
is, directly from `u=(CB+dp cross B)/F`,

    U=[[0,c*alpha+q,c*beta-alpha],
       [c*gamma-r+delta,0,0],
       [c1+gamma-c*delta,0,0]].

Since t=0,

    U-kappa*u0 tensor e_x
       =[[0,b,e],[-b,0,0],[-e,0,0]]=Dxi.

This verifies that xi is exactly the Killing derivative prescribed
by the normalized zero strain; no independent infinitesimal-symmetry
assumption has been added.

## 2. Profiles and the pressure normalization

Choose, for definiteness, analytic profiles

    C(p)=c+c1*p, D(p)=d.

Since c is nonzero, these are regular near p=0. Let a be the unique
analytic solution of

    a'(p)/a(p)=(C'(p)-D(p))/C(p), a(0)=1.

Equivalently a is the exponential of the local integral of the
analytic right-hand side. In particular `a'(0)=kappa`, and a is
nonzero near zero. Define

    psi(p)=integral_0^p 1/a(s) ds,
    p=P(psi), J(psi)=C(P(psi))/a(P(psi)).

The analytic inverse P exists because psi'(0)=1. Differentiation gives

    P'(0)=1, P''(0)=kappa, P'(psi)=a(P(psi)),
    J(0)=c, J'(psi)=D(P(psi))=d.

Thus J=c+d*psi. The letter J in this section denotes the scalar
current profile; the vector current below is written curl B.

We seek a xi-invariant scalar psi and set

    B=(xi cross grad psi+J(psi)*xi)/h,
    p=P(psi), u=a(p)*xi.

These formulas give B cross xi=grad psi and B dot xi=J. Consequently
B cross u=dp and u dot B=C(p); wherever F is nonzero the algebraic
witness formula is exactly u.

## 3. The local generalized Grad--Shafranov equation

For an affine Killing field xi,

    div xi=0, grad h=xi cross curl xi,
    xi(h)=0, tau=xi dot curl xi=constant.

For any xi-invariant psi, direct vector identities imply
div B=0. Indeed the divergence of `J*xi/h` is zero, and that of
`xi cross grad psi/h` is

    (curl xi dot grad psi)/h
      -(grad h dot (xi cross grad psi))/h^2=0,

because xi dot grad psi=0 and grad h=xi cross curl xi.

The magnetic field is preserved by the xi flow: this flow is an
orientation-preserving Euclidean isometry preserving xi, h and psi.
Cartan's identity for the one-form B-flat therefore gives

    xi cross curl B=grad(B dot xi)=J'(psi)*grad psi.

Since xi cross B=-grad psi, the vector `curl B+J'*B` is parallel to
xi. Its scalar component follows from

    xi dot curl B=div(B cross xi)+B dot curl xi
                 =Delta psi+B dot curl xi.

The desired one-system `curl B=-P'*xi-J'*B` is therefore equivalent
to the single scalar equation

    Delta psi-grad(log h).grad psi
       +J(psi)*J'(psi)+h*P'(psi)+J(psi)*tau/h=0.       (GS)

Here we used
`(xi cross grad psi).curl xi=-grad h.grad psi`.
This proves both necessity and sufficiency of (GS) for the displayed
construction. When it holds, u=a(p)xi, D(p)=J' and the one-system
holds. Also div u=0 and u(F)=0 since xi preserves p and B, so all
quasisymmetry and force-balance equations follow directly.

## 4. Analytic invariant solution with the prescribed second jet

Because xi_z(0)=c is nonzero, its flow maps a neighborhood of the
plane z=0 diffeomorphically onto a neighborhood of the origin. A
xi-invariant analytic psi is uniquely determined by an analytic
function f(x,y)=psi(x,y,0) on that plane. Substitution into (GS)
gives a second-order analytic scalar PDE for f.

Its principal part is elliptic: it is the Euclidean Laplacian of
the invariant extension of f. More explicitly, on z=0,

    psi_z=Vx*f_x+Vy*f_y,
    Vx=-b*y/(c-e*x), Vy=(1+b*x)/(c-e*x).

The principal second-derivative coefficient of f_yy in Delta psi
is `1+Vy^2`, positive near the origin. Thus (GS) can be solved
analytically for f_yy, and the Cauchy--Kowalevskaya theorem applies
to the data

    f(x,0)=g(x), f_y(x,0)=0,
    g(0)=0, g'(0)=1, g''(0)=r-kappa.                 (CD)

For example initially choose `g=x+(r-kappa)*x^2/2`; a cubic term
will be used below to obtain rank two. The reduced equation is
preserved by y->-y. To see this without coordinate assumptions,
the original involution satisfies `I Phi_s=Phi_{-s} I` for the xi
flow, preserves the plane z=0, and preserves every term of (GS).
Both Cauchy data in (CD) have the required parity. Uniqueness in
Cauchy--Kowalevskaya therefore makes f even in y. Its invariant
extension is even under I. Hence p is even and B is stellarator
symmetric, since xi is odd in the vector sense and grad psi is even
in the covector sense under the proper rotation I.

It remains to check the second derivatives, including compatibility
with (GS). The Cauchy data give

    psi0=0, dpsi0=e_x,
    psi_xx=r-kappa, psi_xy=psi_xz=0.

Let Q=psi_yy(0), temporarily unknown. Differentiating xi(psi)=0
in y and z yields

    psi_yz=(Q-b)/c,
    psi_zz=(Q-b-c*e)/c^2.                           (H)

If Q=q, these values are respectively -alpha and -beta. Evaluate
(GS) at that candidate Hessian. Since

    h0=1+c^2, h_x(0)=2*(b-c*e),
    tau=-2*(e+b*c), J0=c, J'_0=d, P'_0=1,

the left-hand side is

    (r-kappa)+q-beta-2*b+c*d+(1+c^2)
      =r-kappa-q-delta-2*c*alpha+c*d+c^2
      =-2*t=0.

The coefficient of Q in the actual equation is `1+1/c^2`, nonzero.
Consequently the unique Hessian selected by (GS) has Q=q. Formula
(H) gives the required remaining entries. Since P''(0)=kappa,
Hess p=Hess psi+kappa*e_x tensor e_x, which is exactly the prescribed
pressure Hessian.

Substituting these derivatives and Dxi into the formula for B gives

    DB(0)=[[0,alpha,beta],[gamma,0,0],[delta,0,0]].

For explicit checks, the y and z columns are respectively
`(alpha,0,0)` and `(beta,0,0)`. The x column before division by h0
has entries

    0,
    -e+c*(r-kappa)-d-c*b,
    (r-kappa)+c*d-b+c*e.

Using t=0 reduces the last two entries to `h0*gamma,h0*delta`.
Also B0=e_z, so F stays positive after shrinking the neighborhood.
This completes the proof of the extension assertion.

## 5. Obtaining rank two whenever delta is nonzero

The choice of g'''(0) in (CD) is free. Change it by a real number
lambda while keeping all lower data, xi and the profiles fixed.
The difference of the resulting psi germs begins in degree three.
Its leading homogeneous term is invariant under the constant vector
xi0 and harmonic for the Euclidean Laplacian: subtracting (GS) at
degree one eliminates every lower-order term because the lower jets
coincide. With `s=c*y+z` and `h0=1+c^2`, the Cauchy data and parity
therefore give uniquely

    delta psi3=lambda*x^3/6-lambda*x*s^2/(2*h0).

One can check uniqueness directly: a cubic even in s and invariant
under xi0 is `A*x^3+B*x*s^2`; harmonicity gives `6*A+2*h0*B=0`,
while its value on y=z=0 fixes A=lambda/6.

At degree two the induced magnetic change is

    delta B2=(xi0 cross grad(delta psi3))/h0,
    delta F2=2*(delta B2)_z
             =lambda*x^2/h0-lambda*s^2/h0^2.

There is no change of lower magnetic or pressure data, so the
degree-one change of G=B.grad F is simply

    delta G1=d_z(delta F2)=-2*lambda*s/h0^2,
    delta grad G0=-2*lambda*(0,c,1)/h0^2.            (R)

For every constructed symmetric germ, G is preserved by xi and is
odd under I. At the origin these facts force grad G0 to be a scalar
multiple of `(0,c,1)`: parity kills its x component and xi0(G)=0
gives `G_y=c*G_z`. Formula (R) therefore lets us avoid the unique
value of lambda for which grad G0 vanishes. Since
`grad F0=(2*delta,0,0)`, delta nonzero then gives dF wedge dG nonzero.
This proves the rank-two assertion and the theorem. QED.

## Scope

- The condition is normalized t=0, not raw sym Du=0.
- The theorem allows arbitrary real low profile data c!=0,c1,d.
- It includes beta=0 and all other zero-strain second-jet strata.
- It proves existence of symmetric analytic germs realizing every
  listed second jet; it does not say that every germ with H(0)=0 is
  symmetric, nor that H must propagate from a single point.
- Any finite-jet elimination which excludes an entire t=0 second-jet
  slice with c*delta!=0 while leaving higher data free is inconsistent
  with this theorem. On that slice there are real rank-two analytic
  solutions at every stage.
