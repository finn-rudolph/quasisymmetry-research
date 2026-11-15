# X22 pressure reductions: two routes excluded

Evidence: **LEMMA, analytic proofs below; short exact symbolic check for
Lemma 1.** Neither result proves nonlinear rigidity at the pressure seed.
They exclude two specific ways to enlarge X20's persistent singular family.
No nonsymmetric field, branch, or additional persistent family is claimed.

Use X20's Gaussian translation seed at mu=1. In its harmonic coordinates,

    w=H+iT, s=1-T, I=1+s=2-T,
    q=dw/dzeta=exp((w^2-(1+i)^2)/2), Q=|q|^2,
    zeta=x+i y, zeta(1+i)=0, K=partial_z,
    B_perp=grad H=J grad s, B_z=I,
    v_perp complex = -i conjugate(w)/(2q), R'(s)=-1/I.

Here J rotates planar vectors counterclockwise. All statements are local
analytic near H=T=1; in particular H,T,I,Q are nonzero. The planar base
strain E=S_xx+iS_xy is `-i conjugate(q)/(2q)`. Put h=H-1.

## 1. A scalar operator for invariant strain deformations

For a real flux perturbation `psi=s+epsilon f(H,s)` and a perturbation
`I(psi)R_epsilon'(psi)=-1+epsilon tau(psi)`, the first variation of the
planar trace-free strain, expressed as
`E=(conjugate(q)/q)Z`, is

    delta Z=f_H+i tau(s)/2.

The elementary identity

    partial_zeta^2[(conjugate(q)/q) Z]
        =Q[Z_ww-w Z_w-Z],
    partial_w=(partial_H+i partial_s)/2,

converts planar Saint-Venant compatibility to

    4 C(f)+H tau'=0,                                    (1)
    4 C(f)=f_HHH-f_Hss-2H f_HH+2T f_Hs-4 f_H.

This is an identity in first variations. It follows equally from
`Re(partial_zeta^2 E)=0`; the planar strain is trace free because the
invariant vector field is divergence free. The current-profile variation
is absorbed in tau; it is not being held fixed.

## 2. The second high pressure coefficient cannot be saved by CK freedom

**Lemma 1.** Let r>=4 and change X20's Gaussian pressure profile by
`sigma psi^r`, holding the underlying current profile fixed. Suppose the
flux perturbation starts at degree r+1 in (h,s) and the invariant witness
profile correction tau starts at degree r-1. Even allowing *all* harmonic
Cauchy-data freedoms in flux degrees r+1, r+2, and r+3, an invariant
strain mode cannot be preserved through compatibility degree r unless
sigma=0. Thus the missing coefficient `P_(L-4)` in X20's construction
cannot be added by a better invariant CK section when L=r+4>=8.

This is a first-order obstruction in sigma, sufficient to exclude any
analytic persistent family with that tangent and those lower jets fixed.
It is not a statement about non-invariant finite witness corrections.

**Proof.** The first variation of Grad-Shafranov is

    Delta_(h,s) f=-r sigma s^(r-1)/Q.

At the base,

    Q^(-1)=1-2h-2s+h^2+4hs+3s^2+O(3).

Write f_j for the homogeneous degree-j part. Particular solutions for the
first three equations are

    f_(r+1)=-sigma s^(r+1)/(r+1),
    f_(r+2)=2sigma h s^(r+1)/(r+1)
             +2r sigma s^(r+2)/[(r+1)(r+2)],
    f_(r+3)=A h^2 s^(r+1)+B h s^(r+2)+C s^(r+3),
    A=-sigma/(r+1), B=-4r sigma/[(r+1)(r+2)],
    C=[-3r sigma+2sigma/(r+1)]/[(r+2)(r+3)].          (2)

Every other solution at each degree differs by an arbitrary homogeneous
harmonic polynomial. Let `D3=partial_h^3-partial_h partial_s^2`.
On a harmonic polynomial of degree n>=3, D3 is `2 partial_h^3` and is an
isomorphism of the two-dimensional harmonic spaces in degrees n and n-3.
In compatibility degree r-2, equation (1) therefore says a harmonic
polynomial plus `(r-1)tau_(r-1) s^(r-2)` is zero. Since r-2>=2, its
Laplacian forces tau_(r-1)=0 and then the harmonic freedom in f_(r+1)
is zero.

At degree r-1 the particular residual is `-2r sigma s^(r-1)`. The same
argument forces the harmonic freedom in f_(r+2) to vanish and uniquely
sets `tau_r(s)=2sigma s^r`.

At degree r, using (2) and allowing `tau_(r+1)=c s^(r+1)`, equation (1)
has residual

    4r sigma h s^(r-1)+(r+1)(4sigma+c)s^r
          + an arbitrary harmonic polynomial of degree r.            (3)

Apply the planar Laplacian. The first term gives
`4r(r-1)(r-2)sigma h s^(r-3)`, while the second gives a multiple of
`s^(r-2)` and the harmonic term gives zero. These monomials are linearly
independent. Thus sigma=0, proving the claim. QED.

`pressure_profile_check.py` verifies all displayed GS and compatibility
identities exactly with SymPy for r=4,...,10. The argument above, rather
than this finite check, proves the general integer-r statement.

## 3. Axial screw drift: an exact first-order reduction

Consider symmetric equilibria whose magnetic Killing generator has

    K_epsilon=partial_z+epsilon partial_phi+O(epsilon^2),
    partial_phi=-y partial_x+x partial_y.

Allow arbitrary analytic variations of flux, current, and pressure
profiles. Require the additional strain mode to remain invariant under
the same generator, `[K_epsilon,v_epsilon]=0`, and to equal the displayed
Gaussian extra mode at epsilon=0, modulo invariant Killing fields.
Adding an invariant Killing field can be removed before the argument:
it is a known exact strain mode for every symmetric background.

**Lemma 2.** There is no such first-order deformation. In particular the
missing persistent dimension is not supplied by an axial screw parameter
with an invariant continuation of the Gaussian extra mode.

The invariance requirement is substantive. A non-invariant extra mode,
including a mode with a changing Lie_K eigenvalue, is not excluded.

### 3.1 Flux and witness variables

It suffices to evaluate on z=0; screw invariance determines every omitted
z derivative. Let `rvec=(x,y)`, `g=grad s`, `hvec=Jg=grad H`, and write
`U=q zeta`. The helical field representation is

    B=(K cross grad psi+I(psi)K)/|K|^2.

Since `|K_epsilon|^2=1+O(epsilon^2)`, its geometric first variation with
f=0 and no current-profile variation is

    delta B_perp=I J rvec, delta B_z=-rvec.g.         (4)

At first order the helical GS equation is the translation GS equation
with an additional source `2 I`. Arbitrary variations of P and I absorb
that source and leave

    Delta_(H,s) f=V(s)/Q                            (5)

for an arbitrary analytic scalar function V. Its sign is immaterial;
(5) defines V. One can also verify the `2I` source directly from
`K.curl K=2epsilon+O(epsilon^2)`. Nothing below constrains V in advance.

A screw-invariant divergence-free witness may be written

    v=(K cross grad eta+R K)/|K|^2,

where eta and R are invariant scalars. This is the local two-dimensional
stream-function representation. At epsilon=0, `v_perp=J grad eta`.
Let delta R denote the geometric change of `v.K`. The K component of
`S_v B=0` gives

    hvec.grad(delta R)+hvec.rvec+H=0,

using `v_perp.g=H/2` and `I R'=-1`. Integration in H yields

    delta R=-|rvec|^2/2+1/(2Q)+F(s).                (6)

The arbitrary function F is the geometric witness-profile freedom.
The equality follows because `Q_H=2HQ` and
`hvec.grad=Q partial_H` on functions of (H,s).

Let W be the geometric variation of the planar witness. Its divergence
is fixed by the screw z derivative:

    div_2 W=(hvec.rvec)/I.                         (7)

Its trace-free strain E_delta is fixed by the planar components of
`S_v B=0`. Substitution of (4)-(6) gives

    E_delta=(I^2-Q) zeta/(2I q)
                      +i I F'(s) conjugate(q)/(2q).                 (8)

Here two Gaussian identities make the cancellation elementary:
`v_perp=(-T hvec+H g)/(2Q)` and
`J v_perp=grad Q/(4Q^2)`.

For a planar strain with trace Ttrace and trace-free representation E,
Saint-Venant compatibility is

    Re(partial_zeta^2 E)=Delta_2 Ttrace/8.

Put `tau=I F'` and use (7)-(8). After division by Q, the result is

    H tau'=4 I H/Q+2 Re[(I+i w/2)U]/Q=:Rgeom.        (9)

For clarity, an exact way to check (9) is to set
`Z=I zeta/(2 conjugate(q))-q zeta/(2I)+i tau/2`, so that
`E_delta=(conjugate(q)/q)Z`. Apply `L=partial_w^2-w partial_w-1`.
For I=2-T, the real part of
`L[-q zeta/(2I)]` is exactly half the mixed derivative
`partial_w partial_conjugate(w)` of the trace in (7), and cancels its
Saint-Venant right side. The remaining real part of L is
`-IH/Q-Re[(I+i w/2)U]/(2Q)+H tau'/4`, giving (9).

Adding the arbitrary flux/profile variation superposes equation (1), so
the full necessary compatibility is

    4 C(f)+H tau'=Rgeom,                            (10)

with f satisfying (5).

### 3.2 Elimination and contradiction

A direct differentiation of the operator in (1) gives

    Delta[4 C(f)+H tau']
      =[D3-2H partial_H^2+2T partial_H partial_s-8partial_H]Delta f
           +H tau'''.                              (11)

Substitute (5). Since `Q=exp(H^2-T^2)` at this base, the left side becomes

    H/Q[-16H^2 V+(36+16T^2)V+2V''-12T V']+H tau'''. (12)

The harmless constant in Q is one because `Re((1+i)^2)=0`.
Differentiating the right side of (10), using `U_H=w U+1`, gives

    Delta Rgeom
       =H/Q[16(H^2+T^2)I-24I-16T]
                         +(8/Q) Im[(H-iT)U].        (13)

Fix any real T close to one and define `P(H)=Im[(H-iT)U(H+iT)]`.
Equations (12)-(13) imply

    P(H)=a_3 H^3+a_1 H+c H exp(H^2-T^2),            (14)

where the coefficients depend on the fixed T. Terms involving V,V',V'',
and tau''' are constants in H; this is why (14) has this restricted form.

On the other hand, write U=A+iB. Its analytic ODE yields

    A'=HA-TB+1, B'=TA+HB,
    P=HB-TA, P'=(1+H^2+T^2)B-T.

Eliminating A and B gives the exact scalar ODE

    D P''-2H(D+1)P'+D^2 P=2TH(D+1),
    D=1+H^2+T^2.                                   (15)

For the exponential part of (14), the differential operator on the left
of (15) gives

    L[H exp(H^2-T^2)]
      =H exp(H^2-T^2)[D^2+2+4T^2],                 (16)

which is nonzero. Polynomial and exponential-polynomial functions are
linearly independent on any interval: an identity extends along the real
line, and exponential growth excludes a nonzero polynomial coefficient.
Consequently c=0. For a nonzero polynomial P of degree n, the term D^2P
has degree n+4, exceeding every other term on the left. If n>=0 this
cannot equal the cubic right side. Thus P would have to vanish. But the
right side of (15) is nonzero because T!=0. This contradiction proves
Lemma 2. QED.

## 4. What these reductions leave open

Lemma 1 excludes the improved invariant CK section suggested by the
one-dimensional finite-family deficit. Lemma 2 excludes the natural
axial screw family with an invariant extra mode, even with arbitrary
first-order pressure and flux changes. Neither excludes non-invariant
finite witness corrections, a non-invariant family of exceptional modes,
other symmetric drift directions, or higher-contact nonsymmetric solution
branches. They cannot replace the missing divided-equation argument.
