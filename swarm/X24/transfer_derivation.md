# X24 transfer calculations

Evidence levels are stated separately. Section 1 is a proved all-level
statement over the reals (and a precise complex rank statement). Section 2
is an explicit first-generation junk vector and a response formula, not an
assertion of second-generation injectivity.

## 1. Full first-generation transfer, with the correct strain

Use M19's Cartesian one-system and weighted levels. Assume
`B0 != 0`, `dp0 != 0`, `C0 != 0`, `G0 != 0`. Physical similarities and a
rotation put the first jet in the normal form

    B0=e_z, dp0=e_x, c=C0, u0=(0,-1,c), D0=d.

Write `B=e_z+A x+...`, `p=x+p2+...`, `U=Du(0)`, and

    beta=(C'(0)-D(0))/C(0),
    H=sym U-beta sym(u0 tensor e_x).

Here `sym(v tensor w)=(v tensor w+w tensor v)/2`. The lower equations
imply

    tr A=0,
    A23=A32=c A33,
    A31=A13-1,
    A21-A12=-(c+d),
    d_z p2=-(A x)_1,
    tr U=0,       2(sym U)e_z=(C'(0)-d)e_x.

For completeness, the last two identities follow from the algebraic
witness formula, the degree-zero `Q=0`, and the degree-one equation
`B(p)=0`; equivalently use `div u=0`, `[u,B]=0` at the point and the
Cartan identity `L_u Bflat=(C'-D)dp`. The relevant divergences and
bracket at this order follow from `B cross u=dp` through degree one
and the degree-zero algebraic divergence identity in M19. Therefore

    H=[[s,t,0],[t,-s,0],[0,0,0]].                       (1)

This is the strain of the normalized witness `u/a(p)` times `a(0)`,
where `a'/a=(C'-D)/C`. Raw `sym Du` is not the appropriate magnetic
symmetry defect: flux-scaled Killing witnesses can have nonzero raw
strain and zero H, as proved in X18.

Let `n=L-1>=5`. A level-n symbol vector consists of
`(q,b,gamma,delta)=(delta p_n,delta B_(n-1),delta c_(n-1),delta d_(n-2))`.
Its equations are

    curl b=-delta x^(n-2)e_z,
    div b=0,
    (u0.grad)b3=0,
    d_z q=-b1.                                      (2)

Write it as

    b=grad h+delta b*,   b*=(0,-x^(n-1)/(n-1),0),
    Delta h=0,          (u0.grad)d_z h=0,
    q=q0+psi(x,y),       Delta q0=0, d_z q0=-d_x h.  (3)

The harmonic h-space has dimension four: the direct sum of harmonic
`h_B(x,y)` and harmonic `h_u(x,cy+z)`. Indeed d_z maps the second
space isomorphically onto the degree-(n-1) harmonic polynomials
independent of u0; subtract its preimage from h. For h_B use
`q0=-z d_x h_B`; for a pure isotropic power h_u use the harmonic
primitive in z. This proves (3) and gives the full n+7-dimensional
kernel, including the n+1 free coefficients of psi and the two
profile directions.

**Theorem T1 (full transfer formula).** At such a lower second jet the
first-generation transfer `T_(n+1):K_n -> P_(n-3)` is

    T(q,b,gamma,delta)
      = w.grad Delta q
        +4(u0.grad)(A:Hess h)
        +2 A33(n-2)[(n-1)gamma-(1+c^2)delta] x^(n-3)
        +4 H:Hess(d_z h),                           (4)

where

    w=(-2c A33,2 A13,0)=e_z cross grad(F+2p)(0).

In particular the transfer does not depend on the pure flux-scaling
part of the witness strain.

**Proof.** Linearizing the witness at degree n-1 gives

    v=(c b1+q_y, c b2-q_x+b3,
       b2-c b3+gamma x^(n-1)).

The coupling into level-(n+1) E1 and Q is

    e=v+d b+delta[x^(n-2)A x+(n-2)x^(n-3)p2 e_z],
    r=v.grad F0+2(u0.grad)((A x).b)+2(U x).grad b3.

The E2 coupling vanishes. Applying the complete M19 compatibility
functional gives

    T=Delta r+2(u0.grad)(e_z.curl e).                (5)

Since `grad F0=2(A31,c A33,A33)`, direct differentiation yields

    e_z.curl e=-Delta q
       +delta[(n-2)x^(n-3)(A x)_2-2(c+d)x^(n-2)],

    Delta[2(u0.grad)((A x).b)]
       =4(u0.grad)(A:Hess h)
        -2delta(n-2)U23 x^(n-3),

where `U23=A11+(1+c^2)A33`, from differentiating the algebraic witness.
The last delta term cancels its counterpart in (5). The pressure
terms in `Delta(v.grad F0)` and the curl combine into
`w.grad Delta q` because `d_z Delta q=-Delta b1=0`. The remaining
profile terms are exactly the third term of (4). Finally b3=d_z h
is harmonic, so

    Delta[2(U x).grad b3]=4(sym U):Hess b3.

The flux part contracts to
`4 beta (u0.grad)d_x b3=0` by (2); only H remains. This proves (4).
The proof is the full-jet extension of X18's symmetric calculation:
its last term was zero there because H=0. No symmetry of the lower
jet was used here. QED.

**Theorem T2 (image, rank and first degeneracy factor).** Put

    m=n-3, rho=sqrt(1+c^2), zeta=i rho x+c y+z,
    D_H=(1+2c^2)^2 s^2+4c^2(1+c^2)t^2.               (6)

For real lower data and n>=5:

- If H is nonzero, the image is exactly
  `P_m(x,y)+span_R(Re zeta^m,Im zeta^m)`, of dimension `m+3=n`.
  Hence the first-generation junk has dimension seven.
- If H=0, the image is exactly `P_m(x,y)`, dimension `m+1=n-2`,
  and the junk has dimension nine.

Over the complex numbers (with c nonzero and `1+c^2 != 0`), the two
extra directions are multiplied by the respective linear factors

    -(1+2c^2)s +/- 2i c rho t.                       (7)

Thus precisely one extra direction is lost on `D_H=0` away from
`s=t=0`; both are lost at H=0. The pressure-stream surjectivity below
also requires w nonzero. These complex qualifications matter in any
finite-field elimination or saturation.

**Proof.** Every term in (4), except the last one for h_u, is
independent of z. For h_u, the second term vanishes because
`u0.grad h_u=0`; for h_B it is visibly z-independent, and the last
term vanishes. The pressure-stream map is
`psi -> w.grad Delta psi`. Since `c G0=2c A33 !=0`, w is nonzero.
The two-dimensional Laplacian and a nonzero planar directional
derivative are onto successive homogeneous spaces. Hence pressure
streams already span all of `P_m(x,y)`.

For `h_u=zeta^n`, its only remaining output modulo that planar space
is

    4n(n-1)(n-2)[-(1+2c^2)s+2i c rho t] zeta^m.      (8)

The conjugate has the conjugate factor. Because m>=2, these two
powers are independent modulo the planar space: differentiating in
z gives independent powers `zeta^(m-1)` and `bar zeta^(m-1)`.
For real data D_H is positive unless s=t=0, since c!=0. Formulae
(7)-(8) prove all rank assertions. QED.

The annihilator description from M21's first transfer now follows
word for word: under H!=0 the nonabsorbed degree-m functionals are

    xi_z (xi.u0, |xi|^2)_(m-1).

This uses only the all-level image just proved, not M21's
uncompleted second-generation calculation.

**Independent exact check.** `transfer_symbolic.py` compares (4)
against the explicit coupling (5) on every symbol-kernel basis
column at n=5,6, with c=3/4 and nine independent symbolic lower-jet
parameters over Q(i). All 12 and 13 columns agree identically.
`runs/transfer_symbolic.txt` records the check. This supplements the
all-n proof above; it is not the basis for its universal quantifiers.

## 2. Explicit junk directions and an elementary ridge response

Besides the three-dimensional pressure-stream kernel and the two
corrected h_B directions, the generic seven-dimensional junk has two
profile contributions. One particularly simple exact junk vector is

    b=(0,-delta x^(n-1)/(n-1),0), q=0, h=0,
    gamma=(1+c^2)delta/(n-1).                       (9)

Formula (4) makes its first transfer zero. Its induced witness
increment of degree n-1 is

    v=(c delta/(n-1)) x^(n-1) u0.                  (10)

Thus it begins as pure flux scaling of the witness, although this
alone does not prove survival at the second generation and does not
supply an actual gauge transformation of the magnetic equilibrium.
The physical pressure is not freely relabelable in MHS.

There is also a simple all-n response for the ridge direction. Put

    kbar=(A13,c A33), l=kbar.(x,y), psi=l^n.

The level-n vector has q=psi and b=gamma=delta=0. It is in the junk
because `w.grad psi=0`. Set the next-level magnetic and pressure
responses to

    b_next=-psi e_z,
    q_next=-z[(A11 x+A12 y)psi_x+(A21 x+A22 y)psi_y]
            -(z^2/2)[A13 psi_x+A23 psi_y],          (11)

and set both next-level profile responses to zero. The level-(n+1)
equations hold: curl b_next cancels the witness increment
`grad psi cross e_z`, its divergence is zero, its Q row becomes
`w.grad psi=0`, and d_z q_next cancels `(A x).grad psi`.
This response is useful for an exact second-generation calculation;
no second-generation pivot formula is asserted here.
