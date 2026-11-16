# Exact exclusion of the pressure-degree-drop subchart E=0,L=0

**LEMMA, proved over Q with an independently checked finite certificate.**
Use the finite formal P5 near-axis hypotheses of `scope_chart_cover.md`:
unit circular base, B0=g=1, sigma0=0, stellarator symmetry, nonzero pure
mode2 first curvature amplitude normalized to1, real eta*nu!=0, and the
phi-independent particular beta branch through radial degree3. Put
x=nu^2, y=eta^4, w=eta^2*tau1/nu, with arbitrary pressure and all allowed
second-order axis/profile corrections. The particular beta branch is
forced by m*nu not in Z for m=1,2,3; additional resonant branches are
outside this statement.

Within the audited generic-h chart assume

    E=y-1-3w=0,
    g0=x*y*(y-1)*(5y-2)*Zhat !=0,
    Zhat=x(y-1)(7y+2)-3y.

Let

    L=8255*x^2*y^4+5050*x^2*y^3-33090*x^2*y^2
      +23302*x^2*y-3517*x^2+41040*x*y^3-53136*x*y^2
      +5832*x*y-216*x-2916*y^2+972*y.

There is **no quadratic extension in axis amplitude on L=0** under
these hypotheses. More strongly, the exact retained polynomial system
has no complex zero on E=L=0,g0!=0. This is not a statement about the
remaining E=0,L!=0 points, about Zhat=0, or about convergent fields.

## 1. Source system and every guard

The exact generic-h system and its complete specialization w=(y-1)/3
were independently audited in `resume_generic_audit.py`. The identities
D1=(5y-2)/3, D2=5(y-1)/3, D3=2(y-1)/3 and3Z=Zhat show that its original
guard specializes precisely to g0!=0. No new open subset is introduced
by this specialization.

The full specialized equations are `runs/resume_generic_E0simple.ms`:
one polynomial F(p,x,y) and five equations

    e_i=u_i(p,x,y)*h+v_i(p,x,y)=0,  i=0,...,4,

plus the saturation equation. These exact finite coefficient files
specify every polynomial used below. No profile variable is frozen in
the new calculation. Direct coefficient extraction gives

    F=-36*y^4*(y-1)*(5y-2)*L*p^2+F1(x,y)*p+F0(x,y).

Thus on L=0 the pressure equation is exactly F1*p+F0=0. Neither F1 nor
F0 is inverted. The implementation stores the opposite sign of L;
its zero set is identical and its recorded identity has coefficient
+36*y^4*(y-1)*(5y-2).

## 2. Two necessary polynomial projections without a pressure pivot

Consistency in h requires W_ij=u_i*v_j-u_j*v_i=0, even when one or
both h coefficients vanish. Use pairs01 and02. Removing powers only
of the five original g0 factors and nonzero rational content gives
the primitive W_ij recorded in
`runs/resume_generic_E0_l0_elimination.json.gz`.

If W=sum_(k=0)^d c_k(x,y)*p^k, define

    Graw=sum_(k=0)^d c_k*(-F0)^k*F1^(d-k).

This is the homogeneous linear-pressure resultant. It is necessary
at any common solution of F1*p+F0=0 and W=0, without dividing F1.
Indeed for F1!=0 it equals F1^d W(-F0/F1). If F1=0 then the pressure
equation requires F0=0; for d>0 the displayed polynomial is0, and for
d=0 it is W, which also vanishes at a source solution. This explicitly
retains the identically-zero pressure equation and every pressure
leading-coefficient drop.

Remove only powers of the original g0 factors and nonzero rational
content from Graw to obtain G_01,G_02. Their(x,y)degrees are(26,45)
and(32,57). Define the ordinary characteristic-zero Sylvester
resultants Res_x(L,G_01) and Res_x(L,G_02). A finite common x root
forces each resultant to vanish, including specialized leading
coefficient drops. No pointwise division by the leading x coefficient
of L is made.

After removing powers only of y,y-1,5y-2 and nonzero rational content,
the two univariate polynomials R01,R02 have degrees105 and129.
Exact division gives

    R01=c1*(3y-1)^6*A(y),
    R02=c2*(3y-1)^6*B(y),

where c1,c2 are nonzero rationals and A,B are primitive integer
polynomials of degrees99,123. The certificate
`runs/resume_generic_E0_l0_certificate.json` stores all coefficients,
the two contents and explicit finite-field Bezout multipliers.

Both degrees survive reduction modulo1009, and the stored polynomials
U,V satisfy U*A+V*B=1 in F_1009[y]. A nonconstant primitive common
rational factor would retain its degree under this degree-preserving
reduction and divide1, which is impossible. Thus A and B are coprime
over Q and have no common complex root. Every original solution on
g0!=0 therefore has y=1/3.

## 3. Independent verification of the rational resultants

The producer uses FLINT multivariate resultants. The independent audit
does not call that resultant implementation. Write its signed L as
A0(y)x^2+B0(y)x+C0(y). For each G of x-degree d it performs exact
pseudo-division, obtaining

    A0^k*G=Q*L+r1(y)*x+r0(y).

The elementary quadratic-root norm gives

    Res_x(L,G)=A0^(d-2k-1)
                 *(A0*r0^2-B0*r0*r1+C0*r1^2).

This formula is first an identity in Q(y), where A0 is invertible.
When its exponent is negative, the audit performs exact univariate
polynomial division and verifies zero remainder. It consequently
proves an identity in Q[y], valid at all y, including A0=0. It does
not discard that specialization.

The reassembled raw resultants have degrees148 and184, before their
recorded unit-factor removal. Every source minor, homogeneous
pressure-resultant identity, removed factor, resulting exact norm,
quotient division and Bezout identity passes independently.

## 4. The final rational boundary is inconsistent

At y=1/3, the signed L used in the coefficient file is

    -(69872/81)*x^2+2656*x.

Its roots are x=0 and x=13446/4367. The first is excluded by g0.
At the second, all five g0 factors are nonzero, and

    F1=-154685718175522560/363691178934721 !=0.

Only now is a pressure coefficient inverted. The unique pressure is

    p=-3327961904274080412666/9255657706033628747.

Substituting these three rational numbers into the original first two
geometric equations gives coefficient signs

    u0>0, v0>0, u1<0, v1>0.

Their determinant u0*v1-u1*v0 is therefore strictly positive, in
particular a nonzero rational number. The full rational values are
in `runs/resume_generic_E0_l0_boundary.json`, including the determinant;
there is no numerical sign estimate. Thus the two affine h equations
are inconsistent over C as well as over R. This excludes the final
possible boundary and proves the lemma. QED.

## Replay and scope

The scripts run only through `swarm/sw run X30`, with
`PYTHONDONTWRITEBYTECODE=1`:

1. `resume_generic_E0_l0_prepare.py` derives the source projections.
2. `resume_generic_E0_l0_boundary.py` records the final rational point.
3. `resume_generic_E0_l0_audit.py` independently reassembles the proof.

The last audit passed in0.147s; its log is
`runs/resume_generic_E0_l0_audit.txt` and its certificate records
`verified=true`. It additionally re-evaluates the boundary with Python
Fraction arithmetic, independently of the producer's FLINT arithmetic.
The complete work requires no msolve result and is unaffected by the
large-integer input-reader defect documented elsewhere in X30.

The complementary E=0,L!=0 chart is now separately excluded by
`resume_generic_E0_main_proof.md` and its complete independent audit.
Together the two proofs exclude the entire E=0 chart on g0!=0; no
uncertified solver report is used in either conclusion. The Zhat=0
intersection belongs to the separate Z=0 chart. Lower D1,D2,D3
exceptions likewise retain their own proofs. Formal compatibility
does not supply an exact spatial equilibrium or a general
nonexistence theorem.
