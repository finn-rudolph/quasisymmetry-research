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

Over the complex numbers (with `c(1+c^2)(1+2c^2) != 0`), the two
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

## 3. Universal pressure-relabel tail through three generations

This section is a proved statement, with a symbolic-in-n exact identity
check. It does **not** assert that the pressure-relabel tail survives a
fourth generation.

**Lemma R (three-generation tail).** In the above normal form assume
`c A33 !=0`. Let n>=5. At any background satisfying the lower equations
through stage four, the level-n vector

    q_n=x^n, b_(n-1)=0, gamma=n c, delta=0             (12)

extends through levels n+1, n+2 and n+3 in the homogeneous linearized
high-level block. The construction is universal in the lower jets; it
applies in particular at every actual stage-(n+3) solution. All altered
levels are >=n, and their equations through n+3 are affine when n>=5,
so at solution backgrounds these are exact finite affine tails.

**Step 1: an exact pseudofamily identity.** At a solution background
let f be any scalar function of p. Take the following infinitesimal
variation of the physical fields and of the profile functions, where
profile changes are evaluated at the old argument p:

    q=f(p), b=-f(p) B,
    gamma_profile=f'(p) C(p)-f(p) C'(p),
    delta_profile=-C(p) f'(p)-D'(p) f(p).             (13)

The profile-argument variation must be included. Thus
`delta C_total=f'C` and `delta D_total=-C f'`. Direct differentiation
of the algebraic witness gives

    delta u=(f'+f)u, delta F=-2fF,
    delta E2=delta E3=delta Q=0,
    delta E1=a u,       a=2f+(1-F)f'.                (14)

For example
`curl(-fB)=-fJ-f' grad p cross B` and
`grad p cross B=F u-CB`; inserting the profile changes proves the
last identity. The other identities follow from `B(p)=u(p)=div B=Q=0`.
Consequently `u(a)=0` as well, since a is a function of p and F.
This is only a pseudofamily: a generally does not vanish. It is not
an actual arbitrary pressure relabel symmetry of MHS.

The same algebra at an off-shell background gives

    delta E1=a u-f E1,
    delta E2=-f E2-f' E3,
    delta E3=(f'-f)E3,
    delta Q=(f'-f)Q-2C f'E3.                        (15)

These identities show that the subsequent calculation only needs a
stage-four background: terms multiplying the lower residuals lie above
the degrees used through level n+3. For E3, whose row degree is one
higher, stage-four vanishing through degree three is sufficient.

Set f=p^n. The leading retained terms of (13) are exactly (12).
Because F0=1, the first nonzero a-term is homogeneous of degree n,
so this pseudofamily already extends the vector through level n+1.
Its first magnetic response is `B_n=-x^n e_z`, its pressure response
is `p_(n+1)=n x^(n-1)p2`, and its new D coefficient is
`delta d_(n-1)=-n c`.

**Step 2: cancel the degree-n E1 residual.** Put

    r2=1+c^2, tau=cy+z, kappa=A13-1, h=A33.

The lower equations give

    F1=2 kappa x+2h tau,
    a_n=(2-2n kappa)x^n-2n h x^(n-1)tau,
    D a_n=0,        D=u0.grad=-d_y+c d_z.

Define the homogeneous degree-(n+2) polynomial

    mathcalH=r2[(2-2n kappa)x^(n+2)/((n+1)(n+2))
                 -2h x^(n+1)tau/(n+1)].             (16)

It is D-invariant and satisfies `Delta mathcalH=r2 a_n`.
Append, at level n+2, the correction

    b_corr=(mathcalH_z,-c mathcalH_x/r2,
                          -mathcalH_x/r2),
    q_corr=-mathcalH,
    gamma_corr=delta_corr=0.                        (17)

Equivalently `b_corr=-u0 cross grad mathcalH/r2`. Its top equations
are

    curl b_corr=-a_n u0, div b_corr=0,
    D(b_corr)_3=0, d_z q_corr=-(b_corr)_1.

Thus it cancels the sole degree-n residual of (14) and extends the
vector through level n+2. Formulae (16)-(17) are checked by direct
differentiation, with no inversion or rank assumption.

**Step 3: the next compatibility value is planar.** Let `U=Du(0)`,
`u1=U x`. Since `u(a)=0`,

    D a_(n+1)=-u1.grad a_n.

The degree-(n+1) part of the old residual a u is
`a_n u1+a_(n+1)u0`. Its contribution to the level-(n+3) complete
compatibility functional is therefore

    R_old=2[(Uu0)_2 d_x a_n-(Uu0)_1 d_y a_n
            +(U e_x).grad a_n+u1.grad(d_x a_n)].     (18)

Indeed the functional is `2D(e_z.curl e)` when E2 and Q vanish.
Expand `e_z.curl(a_n u1+a_(n+1)u0)`, commute D with partial
 derivatives, and use the displayed equation for D a_(n+1) to obtain
(18). This eliminates all unknown degree-(n+1) coefficients of a.

For the response b=b_corr, q=q_corr, define

    v=(c b1+q_y, c b2-q_x+b3, b2-c b3),
    e=v+d b,
    r=v.grad F0+2D((A x).b)+2u1.grad b3.

Its coupling contribution is `R_corr=Delta r+2D(e_z.curl e)`, exactly
as in (5), now with its explicit inhomogeneous top response. Inserting
(16)-(17) into this formula and (18) and collecting gives

    R_old+R_corr
      =4hn[2 A12 c^2-c^3-c^2d+c A13-c p_xx
                           +c p_yy-c+C'(0)-d]x^(n-1)
      =8 c h n t x^(n-1),                            (19)

where `t=H12` is the normalized strain entry from (1). To verify the
second equality directly, differentiation of the witness gives

    2c H12=2c^2 A12-c^3-c^2d+c(p_yy-p_xx+A13-1)
                 +C'(0)-d.

All steps in (19) are identities of rational functions of n and the
free second-jet data. `relabel_symbolic.py` implements exactly the
four displayed expressions (16)-(19) with symbolic n and all ten
normal-form parameters, representing the common factor x^n formally;
its polynomial identity check returns the first line of (19) and
identically zero z derivative. The elementary derivative identities
in (18) and the explicit expressions make this an exact symbolic
verification of an all-n formula, not a check at sample integer n.
The only denominators are powers of x used for bookkeeping, r2,
n+1 and n+2; restoring x^n gives polynomial identities for n>=5.

Finally, add the pressure-stream symbol at level n+2

    psi_corr=4t x^(n+2)/((n+1)(n+2)).                (20)

By Theorem T1 its next transfer is

    w.grad Delta psi_corr=-8 c h n t x^(n-1),

which cancels (19). All lower rows remain zero. M19's symbol-cokernel decomposition now supplies a level-(n+3) response: the Ccal compatibility is zero as just shown, and the divergence syzygy is automatic. For a full solution background this is precisely M19's extension lemma. For a background known only through stage four, linearize M19 identity (I1): field and profile coefficient variations start at degree at least n-1 (the variation of F starts at n), and variations of differentiated profiles start at n-2. Background E1,E2,Q vanish through degree two, E3 through degree three, and div E1 through degree one. Therefore every product with a background residual lies above the degree-n syzygy being tested. Thus the same automatic-syzygy argument applies, and the full symbol cokernel is zero. This proves Lemma R.
The proof does not need H nonzero; c h !=0 is already assumed in our
normal-form regular patch, and the explicit formula (20) itself has
no division by c h. QED.

**Corollary R10 (the universal tail rank bound).** At every real
stage-ten solution on the regular patch `c G0!=0`, `H!=0`, the kernel
of the homogeneous block consisting of levels 7,8,9,10 has dimension
at least

    17+7+1+1=26.                                    (21)

The same holds for this block at any stage-four background on the
patch, because all block coefficients and the preceding construction
only use the lower equations specified above.

Proof: K10 has dimension17. The first-transfer kernel in K9 has
dimension7 by Theorem T2; each has a level10 response by completeness.
Lemma R supplies a one-dimensional direction starting at level8 and
surviving through10, and one starting at level7 and surviving
through10. These 26 vectors are independent by their distinct lowest
nonzero levels; at level9 and10 independence follows from their
respective symbol bases. QED.

This lower bound is the structural ingredient needed to turn a
nonzero rank minor into an open finite-type patch. A finite-field
rank sample alone does not establish such openness, because ranks
of the tail block could otherwise increase away from the sample.
`runs/relabel_symbolic.txt` records the symbolic proof check.

## 4. Remaining second-generation degeneracy: a bounded observation

No universal factorization of the full second-generation rank is proved
in this note. In particular, seven first-generation junk directions do
not all die two levels later: Lemma R proves one always survives at
least three generations. Any two-generation finite-type inference
copied directly from the vacuum calculation is therefore false here.

There is a structural reason to inspect `H(dp,dp)` as a further pivot.
At an exact solution in the normal form, consider the infinitesimal
pseudofamily

    q=0, b=f(p)(u-CB),
    delta C_profile=(1+C^2)f, delta D_profile=f'.

Its leading vector, for `f=p^(n-1)/(n-1)`, is exactly (9).
Direct algebra gives

    delta(div B)=0, delta(B.grad p)=0,
    delta Q=f[(1+C^2-|u|^2)/F]G.

The coefficient in square brackets vanishes at the normalized base
point. Since `|u|^2=(C^2+|grad p|^2)/F` and u annihilates p and F,

    u(|u|^2)=-2 H(grad p,grad p)/F.

Thus the transverse normalized strain `H11` enters the next variation
of this residual. These are exact identities, but they are **not** a
proof that `H11` is a factor of the reduced second-generation determinant:
that determinant includes response corrections and quotienting by all
other absorbed directions. Identifying those factors remains open.
