# Independent audit of Theorem Z

Auditor: X32 zero-strain referee helper. Read the protocol, search brief,
X32 mission, and the complete `zero_strain_theorem.md`. This audit uses
independent hand derivations and does not infer a theorem from sampled
arithmetic. No computational run was needed or launched.

**Conclusion: Theorem Z is correct as stated for real c!=0.** Every
specified invariant second jet with normalized t=0 has an analytic
Euclidean-symmetric MHS continuation, and if delta!=0 one can choose it
on rank two. The result is existential for the higher data; it is not
rigidity of an arbitrary higher jet whose strain vanishes at one point.

## 1. Independent verification of the Killing construction

Write b=c*alpha+q, e=c*(delta+1)-alpha, kappa=(c1-d)/c,
h0=1+c^2, and u0=(0,-1,c). The proposed field

    xi=(b*y+e*z,-1-b*x,c-e*x)

has antisymmetric derivative and xi0=u0. Its derivative equals
`Du(0)-kappa*u0 tensor e_x` exactly when

    c*(2*alpha-c-d)+q-r+delta+kappa=0,

which is precisely 2t=0. Its xz entry needs no further restriction,
because `c1+gamma-c*delta-kappa*c=alpha-c*(delta+1)`.
Thus no hidden extra condition on the six low parameters occurs.
The proper half-turn I has `xi(Ix)=-I xi(x)`.

The profile normalization is internally consistent:

    a_p/a=(C_p-D)/C,  psi_p=1/a,  p=P(psi),  J=C/a.

It gives `P_psi=a` and `J_psi=C_p-C*a_p/a=D`. In particular
`P''(0)=kappa`, `J(0)=c`, and the choice C=c+c1*p, D=d realizes
all prescribed low profile data. There is no division by t, delta,
beta, d, c1, b, or e. Only c and locally nonzero analytic functions
C,a,h are inverted.

## 2. Independent curl calculation fixes the twist sign

Set h=xi.xi, tau=xi.curl(xi), A=xi/h and g=grad psi.
For the affine Killing field, curl(xi)=2*omega,
`grad h=xi cross curl(xi)`, xi(h)=0, and tau is constant. Therefore

    div A=0,
    curl A=tau*xi/h^2.

To see the second identity directly, use
`grad h cross xi=h*curl(xi)-tau*xi` in the product rule for curl.
For xi(psi)=0, differentiation gives
`(xi.grad)g=Dxi*g`; the antisymmetry of Dxi is essential for that
sign. Consequently

    (g.grad)A-(A.grad)g=-A*(grad(log h).g).

The proposed B is `A cross g+J*A`. The vector curl product rules now
give, without invoking a remembered Grad--Shafranov convention,

    curl B = -J'*B
      + A*[Delta psi-grad(log h).grad psi+J*J'+J*tau/h].

Also `div B=0`, since div(A cross g)=g.curl A=0 and
`div(J A)=0`. Thus the desired current equation
`curl B=-P'*xi-J'*B` is equivalent exactly to the displayed GS
with **plus** `J*tau/h` and **plus** `h*P'`. Both signs in the
submitted proof are correct. The cross-product relations are
`B cross xi=grad psi` and `B.xi=J`, so with u=a*xi they recover
`B cross u=grad p`, `u.B=C`, and the algebraic witness formula.
The Euclidean xi flow preserves B, p and |B|, proving quasisymmetry.

## 3. Analytic solution and second-jet matching

Since xi_z(0)=c!=0, the plane z=0 is an analytic transversal. Each
analytic f on that plane has a unique analytic xi-invariant extension.
On the plane its first z derivative is

    psi_z=Vx*f_x+Vy*f_y,
    Vx=-b*y/(c-e*x), Vy=(1+b*x)/(c-e*x).

The principal matrix of the reduced Laplacian is `Id+V V^T`,
positive definite over the reals. Hence the coefficient of f_yy is
`1+Vy^2`, positive and nonzero near the origin. Solving GS for f_yy
therefore satisfies the hypotheses of analytic Cauchy--Kowalevskaya
with data f(x,0)=g(x), f_y(x,0)=0. The involution reverses the xi
flow and preserves the transversal and GS, so uniqueness makes the
solution even in y and its full extension invariant under I.

The desired pressure Hessian corresponds to

    Hess psi=[[r-kappa,0,0],[0,q,-alpha],[0,-alpha,-beta]].

This Hessian satisfies the differentiated invariant equation
`Hess psi*u0+(Dxi)^T*e_x=0`. The Cauchy data fix its xx entry and
all mixed x entries. Invariance gives, with Q=psi_yy,

    psi_yz=(Q-b)/c,
    psi_zz=(Q-b-c*e)/c^2.

The candidate Q=q thus gives -alpha and -beta. At this candidate,
`h_x=2(b-c*e)` and `tau=-2(e+c*b)` yield

    GS(0)=r-kappa+q-beta-2*b+c*d+h0=-2*t=0.

The coefficient of Q is `1+1/c^2`, so the candidate is the unique
Hessian selected by the PDE. Composition with P adds
kappa*e_x tensor e_x and gives the required Hessian of p.

Directly differentiating the B formula gives its y and z columns
`(alpha,0,0)` and `(beta,0,0)`. Its x column before division by h0 is

    (0,-e+c*(r-kappa)-d-c*b,
       r-kappa+c*d-b+c*e).

Using t=0 gives `(0,h0*gamma,h0*delta)`, proving all of the
specified magnetic first derivatives, not merely their force-balance
combinations. B0=e_z follows directly from the same formula.

## 4. Rank-two tuning does not change the prescribed second jet

Change the free datum g'''(0) by lambda. Lower data are unchanged.
The degree-three difference solves the constant principal invariant
and harmonic equations. With s=c*y+z, their unique parity-compatible
solution having the specified x^3 coefficient is

    delta psi3=lambda*x^3/6-lambda*x*s^2/(2*h0).

Indeed every cubic even in s and invariant under u0 is a combination
of x^3 and x*s^2, and its Laplacian fixes their ratio. The resulting
leading magnetic and F changes are

    delta B2=(u0 cross grad(delta psi3))/h0,
    delta F2=lambda*x^2/h0-lambda*s^2/h0^2.

No other terms contribute to the **linear** part of delta G: terms
from delta B2 times the old grad F are quadratic. Thus

    delta grad G0=-2*lambda*(0,c,1)/h0^2.

Parity and xi(G)=0 force each original grad G0 to lie on this same
one-dimensional line. Exactly one value of lambda makes it zero.
Avoiding that value, and using grad F0=(2*delta,0,0), proves rank two
when delta!=0. Conversely delta=0 forces grad F0=0 in this fixed
normalization, so rank two at the point is impossible there.

## 5. Evidence and scope

This is a complete characteristic-zero analytic existence proof,
independent of any finite-jet dimension count or modular calculation.
It covers beta=0 and all other low-parameter degeneracies compatible
with c!=0,t=0. It provides strong positive controls for the invariant
stage-12 model. It neither propagates strain vanishing from a point
nor produces a nonsymmetric field or compact nested flux tori.
