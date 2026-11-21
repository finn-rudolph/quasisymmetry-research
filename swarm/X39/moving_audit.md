Last updated 2026-11-21 14:49 by X39 analytic subagent (Codex)

# Moving affine obstruction classes at the crossing

Evidence: the linear-algebra arguments and the explicit symbol calculation below
are complete **hand proofs, unrefereed**. They use M18's transfer identity and
M63's first/second-generation formulas, whose source evidence is recorded in
their theorem/result files. No numerical computation was run for this audit.
Nothing here proves (AX)(i), formal integrability, or an all-stage formula for
M63's complete moving fibre.

## 1. What actually differentiates in an affine extension problem

Work on a smooth local base U and let E,T be finite-dimensional trivial bundles.
Suppose a fixed-stage extension problem is

    F(y,t)=A(y)t+b(y)=0,          A:T->E.

Initially assume A has constant rank. Write I=im A, C=E/I and c=[b]. Solvability
is c=0. Let V be a specified base velocity; it must come from the contact
translation of an actual higher jet when this is applied to the PDE.

The ordinary derivative of representatives does not generally descend to C.
Indeed replacing b by b+Aq changes [Vb] by [ (VA)q ]. The second fundamental
map of the moving image is

    S_V:I->C,                 S_V(Aq)=[(VA)q].                 (1)

This is well-defined: if q is in ker A at the point, extend it to a local section
of the constant-rank kernel, differentiate Aq=0, and obtain (VA)q in I. The
ordinary quotient derivative exists precisely when S_V=0. This criterion is
about the entire image, not just one preferred column or one obstruction row.

Choose any complement E=I+J and the induced connection on C. If b=i+j is its
decomposition, then

    nabla_V c=[Vb]-S_V(i).                                   (2)

Different complements give different connections. On the zero locus c=0,
however, the derivative of the section c is intrinsic: the difference of two
connections is a tensor multiplying c, so it vanishes there.

More concretely choose a solution t_* with A t_*+b=0 at the point. The exact
first prolongation condition is

    [Vb+(VA)t_*]=0 in C.                                     (3)

Proof: differentiating F=0 requires
`A dot(t)+Vb+(VA)t_*=0`, which has a solution dot(t) exactly when (3) holds.
Changing t_* by ker A does not change (3), by the proof of (1). Thus a fibre
position is needed to evaluate this convenient formula, but the resulting
class is independent of that choice on a constant-rank chart. An arbitrary
choice of a quotient connection supplies no reason for (3) to vanish.

The phrase "specified base velocity" is essential. In a jet quotient the
physical re-centring vector may itself depend on free fibre coordinates:
differentiating a high coefficient produces a lower coefficient. Independence
of (3) under changing t_* with V FIXED does not show that this physical V
projects. For an autonomous quotient motion one additionally needs
`d pi(V_ambient)` constant along the fibres of the chosen jet projection, or,
for a weaker obstruction-only statement, independence of the resulting
obstruction derivative modulo the lower equations. For a local vertical
vector Z, projectability is equivalently `[Z,V_ambient]` vertical. This is a
separate test from preserving im A. The four/fifth split can be interpreted
as a partial test on obstruction functions, but not as proof of projectability
of the whole motion.

The same fact appears in left-kernel coordinates. If lambda A=0, then

    (V lambda)A+lambda(VA)=0,
    V(lambda b)=lambda(Vb+(VA)t_*)     when A t_*+b=0.         (4)

This is the important distinction from differentiating a full raw residual R:
when R=0, `(V lambda)R` vanishes. For a reduced affine residual b one only has
`b in im A`, and `(V lambda)b` generally does NOT vanish. It equals the image
motion correction `lambda(VA)t_*`. Frozen row differentiation omits this term.

For a specified base curve y(epsilon), higher prolongations are equally
explicit. At order r,

    A t^(r) = - b^(r)
              - sum_(j=0)^(r-1) binom(r,j) A^(r-j) t^(j).    (5)

The right side must lie in im A. The derivatives of y entering A^(j),b^(j)
are additional data unless a lower-order evolution equation already fixes
them. Formula (5) is a finite calculation at each r; it does not by itself
close the nonlinear hierarchy.

### 1a. An explicit rational quotient connection on a minor chart

This is a construction, not just existence of some connection. Let rank A=r.
Choose r independent columns J and r rows P with invertible minor U=A[P,J].
Order P first and write

    A[:,J]=W=[U; V],       H=V U^(-1),
    Lambda=[-H, Id],       S0=[0; Id],       P0=S0 Lambda.     (17)

Here Id has size dim E-r. The rank assumption gives `Lambda A=0`;
`Lambda S0=Id`, `ker Lambda=im A`, and `P0^2=P0`. These formulas are rational
with guard det U!=0. The exact reduced affine coordinates and a particular
solution of the pivot equations are

    c=b_N-H b_P,
    (t_*)_J=-U^(-1)b_P,       (t_*)_(not J)=0.              (18)

The full equations evaluated at t_* are `[0;c]`. A connection on the quotient
is obtained by declaring the frame [S0] constant. Its matrix is zero in these
coordinates, but its derivative of the SOURCE is not the frozen expression:

    nabla_X c=Xc=Lambda(Xb)-(XH)b_P,
    XH=(XV-H XU)U^(-1)=Lambda(XW)U^(-1).                  (19)

Thus (19) explicitly equals `Lambda(Xb+(XA)t_*)`. It is computable directly
from one selected minor, its inverse, and the affine residual. No differentiable
choice of every free fibre coordinate is required on this constant-rank chart.
What is still required is the specified derivative X of ALL entries, including
the off-cross entries. This construction supplies no identities making (19)
zero.

For a geometric moving complement, choose any right inverse S of Lambda and
put P=S Lambda. In the associated quotient coordinates the induced projection
connection is

    Gamma_X=Lambda(XS)=-(XLambda)S,
    nabla_X c=Xc+Gamma_X c.                                (20)

Over the reals a canonical Euclidean choice is

    S=Lambda^T (Lambda Lambda^T)^(-1).

The inverse exists whenever Lambda has full row rank; its Gram matrix is
positive definite. P is then the orthogonal projector onto the annihilator
complement. This construction adds no real guard beyond the selected rank
chart, although its complexification needs the Gram determinant guard. Formula
(20) reduces to (19) at c=0, as it must. Changing a quotient frame by c'=G c
changes Gamma to `G Gamma G^(-1)-(XG)G^(-1)`; changing the complement can change
the connection itself, not merely its coordinates.

For commuting coordinate derivatives Xi,Xj the curvature matrix is explicitly

    F_ij=Xi Gamma_j-Xj Gamma_i+[Gamma_i,Gamma_j]
        =Lambda[(Xi P),(Xj P)]S.                           (21)

For noncommuting motions subtract Gamma_[Xi,Xj] in the first expression. If
the ambient row bundle already has a nonflat connection, its curvature
projected by Lambda and S must be added. The coordinate complement S0 gives a
flat connection on this chart. Therefore curvature of an arbitrarily chosen
orthogonal/projector connection is NOT an intrinsic PDE incompatibility; it
cannot by itself prove (AX). A PDE-specific transport, or an invariant property
of the affine equations, must first single out a connection.

For a specified path and compatible first fibre velocity dot(t), assume F=0
and dot(F)=0 at the base point. Direct differentiation gives the second
intrinsic consistency condition

    Lambda(ddot(b)+ddot(A)t_*+2 dot(A)dot(t))=0.             (22)

The term A ddot(t) is killed by Lambda. Derivatives of Lambda multiply F or
dot(F) and disappear because BOTH lower equations hold. In connection form,
when c=nabla_X c=0, `nabla_X^2 c=X^2 c` at that point; terms involving Gamma
multiply lower constraints. Mixed derivatives have the analogous two terms
`(Xi A)(Xj t)+(Xj A)(Xi t)`, together with the mixed derivative of A and b.
Their antisymmetrization is curvature times c plus the commutator-motion term;
both must be accounted for before comparing normalized line and axis flows.

At h=0 the particular M63 rank-four chart need not exist: its K and X0 pivots
vanish. One may construct (17) on each actual constant-rank stratum using a
different minor, but neither (17) nor the Gram inverse shows that those strata
carry no real solutions. This identifies exactly where a constructed connection
falls short of the all-real target.

### 1b. The connection matrix for M63's actual five stage-10 functionals

Here the preceding construction can be made completely explicit on the crossing
chart hgs!=0. Order the nine z-type rows as

    r1=x^5 z, r2=x^3 y^2 z, r3=x y^4 z,
    r4=x^3 y z^2, r5=x y^3 z^2,
    r6=x^3 z^3, r7=x y^2 z^3, r8=x y z^4, r9=x z^5.

Write H=h+2s and kappa=Omega/(2240hs). Use M63's rational left-kernel basis

    f1=b9, f2=b8, f3=3b6+b7,
    f4=b4+b5-12H b6,
    f5=b2+2b3-2H(b4-b5)-kappa b6,

where b is the full affine z-row representative. Let Lambda be this 5-by-9
matrix. With e_j denoting coordinate vectors in the nine-dimensional row space,
the following right inverse is exact:

    S=[e9, e8, e7, e5-2H e2, e2],        Lambda S=Id.       (28)

The complement spanned by S is the CONSTANT coordinate subspace with row indices
9,8,7,5,2; only its chosen quotient frame varies. Consequently its connection
is explicitly

    Gamma=Lambda dS=-2 dH E_(5,4),
    nabla f_i=df_i (i<=4),       nabla f5=df5-2dH f4.        (29)

It is flat: dGamma=0 and Gamma wedge Gamma=0. This statement concerns this
chosen chart connection, not a claim that physical contact transport is flat
on the reduced crossing variety.

In terms of the affine representative, (29) reads

    nabla f4=lambda4 db-12 dH b6,
    nabla f5=lambda5 db-4 dH b4+(24H dH-dkappa)b6,           (30)

and the first three components have constant coefficient rows. Thus even this
very simple flat connection exposes nontrivial affine terms. Vanishing of
f1,...,f5 does not force b4 or b6 to vanish, so deleting those terms would not
be justified. If instead the fifth function is the polynomial
F5=p f5, p=2240hs, its connection entries are

    Gamma_(5,4)=-2p dH,      Gamma_(5,5)=-dp/p.             (31)

All other entries remain zero. The same source condition results after this
invertible change of frame on hs!=0.

Equations (28)--(31) are an explicit construction using the ACTUAL accepted
stage-10 functionals. They are valid for velocities tangent to the parameter/
low-jet chart on which those functionals were defined. A physical x velocity
usually has a nonzero a component, and a physical axis velocity has odd
components. Their missing transverse derivatives of Lambda and S cannot be
recovered by pretending that (28) is already an extension of the PDE image to
those directions. They must be supplied by the moving off-cross block. Nor
does the connection extend through h=0 or s=0 merely because its displayed
Gamma happens not to contain those denominators: the underlying Lambda uses
kappa and its rank-four annihilator chart degenerates there.

## 2. Lower equations must be transported too

M63's five-column image is obtained after solving earlier linear equations.
A safer unreduced presentation is

    B(y)t+d(y)=0,            R(y)t+e(y)=0.                    (6)

If the first block is solvable, choose t0 with Bt0=-d and a matrix K spanning
ker B. The later obstruction is

    [e+R t0] in coker(R K).                                 (7)

Changing t0 within the lower solution fibre changes the representative by
im(RK), as it should. A moving calculation must differentiate B,d,t0 as well
as R,K. Constancy of rank(RK) alone does not make t0 or K regular across a=0.

For a one-parameter transverse family, B=B0+a B1+..., d=d0+a d1+..., the first
criterion for a particular crossing solution t0 to continue smoothly is

    [B1 t0+d1]=0 in coker B0.                               (8)

The homogeneous counterpart is `[B1 k0]=0` for k0 in ker B0. Higher a-orders
can add constraints: a rank drop may have Smith factors a^nu with nu>1, so
the first derivative alone need not determine the limiting kernel. This is
a statement over a local power-series ring, with a field of fixed remaining
parameters. A full symbolic parameter family needs its own rank charts.

Consequently record rank B, rank of the combined matrix [B;R], and the image
R(ker B), including its limiting position, rather than only a cokernel count.
The full consistency quotient coker[B;R] and the relative stage-to-stage
quotient (7) answer different questions when rank B changes.

There is a useful intermediate possibility. The special fibre may have extra
ker B directions whose R-images are redundant. Then the relative obstruction
quotient can have a regular limiting image although individual lower solution
jets fail to continue. Establishing this requires actual image comparison,
not equality of dimensions.

## 3. An explicit regular symbol basis across a=0

Use the invariant line normal form

    B0=e_z,  u0=(0,a,1),  D=a d_y+d_z,
    sym grad u = [[0,s,0],[s,0,0],[0,0,0]].

Near a=0 choose c=sqrt(1+a^2) with c(0)=1. For n>=4 set

    zeta=x+i y,  zeta_a=x+i(y-a z)/c,
    f=Im(zeta^n),  g_a=Im(zeta_a^n).

Here Im means the real harmonic component, equivalently the odd part under
formal conjugation; the formulas are polynomial/analytic identities and also
complexify locally. Define level-n symbol elements

    A_a=(f, (a z f_xy, a z f_yy, -a f_y)),
    B_a=(g_a,0).

Both satisfy the linearized constant-background equations:
`Delta chi=0`, `div u=0`, `D grad chi=d_z u`, `D chi+u_z=0`.
For B_a, `D g_a=0` and `Delta g_a=0`; the four equations for A_a follow by
direct differentiation and `Delta_2 f=0`. They have the required invariant
parity. These are M18's A and B families with the transverse axes exchanged.

They coalesce at a=0, but the divided difference

    K_a=(A_a-B_a)/(a n)                                     (9)

has an analytic limit. Since
`d_a g_a|0=-n z Re(zeta^(n-1))` and `f_y=n Re(zeta^(n-1))`,

    K_0=(z k, (z k_x,z k_y,-k)),  k=Re(zeta^(n-1)).          (10)

Thus K_0 is exactly M63's kk direction. The full level-n symbol kernel has
constant dimension; the apparent collision of the old A/B basis is removable.
The rank-changing object relevant below is the NEXT transfer, not the original
symbol Sigma_n.

## 4. The singular transfer matches an older fibre direction exactly

M18 Lemma 1 Remark 2 gives the first transfer T_(n+1). Its A_a image is z-free:
the possible z terms are z times derivatives of two-dimensional harmonic
polynomials, and their Laplacian vanishes. For B_a, M18 Lemma 2 gives

    T_(n+1)(B_a)=8s d_x d_y d_z g_a
      =8as n(n-1)(n-2)/(1+a^2) Im(zeta_a^(n-3)).             (11)

Let pi_z delete z-free terms. Expanding the harmonic polynomial at a=0 yields

    pi_z T_(n+1)(B_a)
      =-8a^2 s n(n-1)(n-2)(n-3) z Re(zeta^(n-4))+O(a^3).

Using (9), therefore,

    d_a pi_z T_(n+1)(K_a)|0
      =8s(n-1)(n-2)(n-3) z Re(zeta^(n-4)).                  (12)

Allowing h,g,s or the other compatible low data to vary does not change this
first transverse coefficient; the expression at a=0 is zero before the
derivative. In particular, the variation of s contributes only at higher
order to this projected expression.

Now apply M63's hand second-generation formula to the preceding-level direction

    G_(n-1)=g(Im(zeta^(n-1))).

Its z image is

    pi_z Gen2(G_(n-1))
      =8s d_xx d_y Im(zeta^(n-1)) z
      =8s(n-1)(n-2)(n-3) z Re(zeta^(n-4)).                  (13)

Equations (12) and (13) are IDENTICAL, including the coefficient and sign in
the normalization (9). They give a concrete first-order mixing between levels:

    d_a(pi_z T K_a)|0 = pi_z Gen2 G_(n-1).                  (14)

At stage L=n+1 this is the canonical harmonic A_m column, m=L-7. Thus the
new off-cross top-transfer direction is already absorbed by an older fibre at
the crossing. The rank jump of the top transfer alone does NOT prove a singular
final obstruction quotient. It instead suggests pooling the generations before
forming that quotient. Along physical line re-centring, the required coefficient
of this first mixing is a'(0).

This is an actual symbol-level construction, independent of the all-stage CF
conjecture for the third-generation X0 column. It does not yet construct the
transport of X0, the affine source, or the complete lower solution fibre.

## 5. Line and axis contact motions leave different slices

M25/M27 E0 at a=0,k=1 gives

    a'(0)=2s-2h+g/2,         2a'(0)=g-4h+4s.               (15)

The x motion preserves invariant parity but normally leaves the crossing.
Consequently a family A(y),b(y) defined only on a=0 cannot supply its total
x derivative: its transverse a derivatives are needed. Two arbitrary
extensions differing by a times a matrix/source have the same crossing data
and different x derivatives when a'!=0. The PDE fixes the appropriate extension;
the frozen crossing image alone does not.

There is no first-order off-cross correction from this mechanism when a'=0,
which is consistent with the exceptional plane in X39's exact fifth-functional
defect. Tangency at first order does not imply a remains zero to all orders.
The second plane 5h+4s=0 can remove that particular defect without making the
motion tangent to a=0.

The axis motion has a different geometry. Frenet re-centring remains axis-type
to first order but leaves the invariant fixed locus. At an invariant crossing,
M40 Lemma 1 gives

    (dot P,dot u11)=(q+4hs, -q+(g-4h)s),
    dot P+dot u11=gs.                                      (16)

For gs!=0 it is therefore impossible to represent this as a vector field
tangent to the invariant crossing cover. One must include the odd directions
of the full axis-type jet scheme. M63's exact identity is already the correct
unreduced contact test:

    c [Phi6]_(a,b,c)=[D Phi5(y)[xi(y)]]_(a,b,c-1), c>=1,
    xi=(d_z+rho)y.

The three z-free rows are solvable using top stream coordinates; the remaining
rows are the odd stage-9 system on this SPECIFIED vector xi. Keeping only the
two coordinates (16) and asking for some odd tangent vector with that projection
is the weaker M40 condition. It does not compute the same affine obstruction.

At first order xi can be computed from a given sufficiently high raw jet; it
does not require guessing an independent odd velocity. But it is tangent to
the full stage-9 equations only when the extension obstruction vanishes. Using
that tangency as a premise in constructing a flow on Z9 would assume the
condition being tested. Higher axis derivatives require the next jets, exactly
as in (5), unless another evolution theorem supplies them.

### 5a. Exact line/axis comparison before and after elimination

There is a common explicit comparison in the FULL residual row spaces. Let
R_d be the homogeneous degree-d part of Psi=Delta(u.grad|grad chi|^2), without
restricting its parity sector. Let P_i be the constant monomial matrix for
partial_i from degree d+1 to degree d. On ambient jets translation covariance
gives `D_i R_d=P_i R_(d+1)`. If the re-centred jet is also rotated/scaled back
to normal form, let Omega_i^d be that infinitesimal action on degree-d rows.
Then, with X_i the normalized contact motion,

    X_i R_d=P_i R_(d+1)+Omega_i^d R_d,
    X_i(Lambda R_d)
      =Lambda P_i R_(d+1)+(X_i Lambda+Lambda Omega_i^d)R_d.  (23)

This is the actual comparison formula; all matrices are explicit once the
normalization is specified. M63's rho is Omega_z in this notation. At a full
lower solution R_d=0, the second term vanishes. For i=x the invariant sector
is preserved; for i=z it changes to the opposite parity sector and gives
M63's odd-linearized system. Thus the two tests are related by the SAME raw
translation identity, but they do not define two vector fields on the same
invariant quotient chart.

At second order, differentiation of (23) introduces terms multiplying R_d
and R_(d+1), including derivatives of Lambda and Omega. They all vanish if
BOTH full residual levels vanish, leaving

    X_j X_i(Lambda R_d)=Lambda P_i P_j R_(d+2)              (24)

at such a jet, with the specified normalized contact motions. If the normalized
motions do not commute, their commutator action must be included when comparing
orders; at the stated lower solution it acts through the corresponding lower
residual/gauge terms. With only the REDUCED obstruction Lambda R_d=0, neither
(23)'s last term nor the second-order corrections can be omitted. Equations
(19) and (22) are their explicit Schur-complement versions.

An additional projectability issue persists even if (17) is regular. On the
unreduced jet tower, Cartesian total derivatives commute, but a total derivative
maps a jet one level higher into the tangent space of the lower jet space.
It is not already a vector field on a fixed finite truncation. A proposed
finite quotient flow must prove that its observable derivatives depend only
on retained coordinates and that the necessary upper-jet choices are compatible.
On M25's regular chart the ODE proves this; at the crossing it is precisely
one of the missing statements.

### 5b. What M64's row dictionary adds to the construction

M64's current NOTES (items 1--3) gives the exact slaved-witness identities

    u=(grad F cross grad G)/W,
    W^2[u,B]=T(B cross grad F),       W^2 div u=-D,

and a hand top-row dictionary in the witness residual gauge:

    E=d_z^2 eps,  Delta E=d_z Phi,
    T=W0 d_z E,        D=2 W0 d_y E.                       (25)

The stated degree shifts and the inverse-Laplacian/Dirichlet prescription are
important: (25) is a map of appropriate residual columns/rows modulo the lower
equations, not an identification of T, D and Phi as the same scalar function.
M64 is verifying the exported-row correspondence; this audit does not promote
an unchecked affine correspondence to a theorem.

This dictionary supplies a concrete way to compute a change of quotient frame.
If its induced row map J(y) is verified on the COMPLETE affine residuals so
that `c_line=J c_jet` on a rank chart, their constructed connections are related
by

    Gamma_line,X=J Gamma_jet,X J^(-1)-(XJ)J^(-1).            (26)

Hence their covariant derivatives agree under J. Verifying only J A_jet=A_line
is insufficient: the affine sources must agree modulo the images as well.
The term XJ is exactly what a frozen dictionary omits.

One coefficient of this correction is available without a large computation.
On the line, `W=2 k g b^6` and `b'/b=k`, so

    X_x W / W = k'/k+g'/g+6k.                              (27)

On an actual axis with u parallel to B, `X_z W=0` by M37 Lemma C. Consequently
the W factors in (25) have a nontrivial line connection term and a vanishing
axis term on compatible axis data. Dividing T,D by their indicated W factors
removes this simple row scaling. It does not remove the derivative of the
inverse-Laplacian gauge, the contact-frame motion, or the moving-image term.
This is a usable normalization for the affine comparison, not a closure proof.

## 6. What M25's regular phase chart supplies, and what it does not

On a s h k g!=0, M25 Proposition 5 supplies a rational vector field on twelve
phase coordinates. There the correct motion and its affine source derivatives
are fixed by the ODE. Each substituted transverse constraint f_j has an
unambiguous total derivative Xf_j, and the Noetherian invariant-ideal argument
in structure.md applies. No arbitrary quotient connection is needed.

Its pivots include s a, h a, and h a^2. Therefore that explicit phase vector
field cannot simply be evaluated at a=0. Returning to polynomial L13 avoids
division by these factors but restores implicit equations and compatibility
conditions for the derivative data. A removable-pole claim must check the
numerators, or use an enlarged regular presentation such as (6).

The first exact mixing (14) shows that at least one singular elimination pivot
can be a filtration artefact. It is reason to try the combined presentation,
not evidence that all poles or all affine compatibility conditions disappear.

## 7. Exact real scope of the target

M27's finite (AX)(i), as needed for Theorem A/Theorem 1, is the following:

Every REAL invariant stage-10 vacuum witness jet at an axis-type point,
normalized by k=1 and a=0, with real h,g,s and g!=0, has s=0.

Equivalently there is no such jet with g s!=0. This includes h=0 and imposes
no ellipticity or sign condition on the transverse flux Hessian, h-s, 5h+4s,
2h+s, 8h+g, or 16h+g. The geometric theorem uses special axis hypotheses to
reach this finite statement, but the statement itself has the larger scope.

On hgs!=0 M63 makes the assertion equivalent to absence of a REAL common zero
of the five complete affine consistency functions on the REAL stage-9 cover.
The h=0 locus requires a separate complete formulation. A complex-algebraic
emptiness certificate is sufficient for the real assertion but stronger than
necessary. A real proof may use positivity; it may not discard real exceptional
strata merely because a chosen rational chart divides by their defining factor.

An all-order formal/analytic nonexistence result need not imply this finite
statement. Nor does arbitrary extension of a stage-9 obstruction connection
across a=0 prove the real common-zero set is empty.

## 8. Concrete next tests and their interpretation

1. Check (14) in an independent normal-form engine, with the analytic divided
   difference normalization (9). It is a small, exact identity at any one n and
   tests the proposed generation-mixing interpretation rather than a count.
2. Pool levels 7,8,9 for the stage-10 problem, retain both B and R in (6), and
   compare their ranks and images as a varies through zero. Keep hgs fixed first.
   Compute `[B1 k] mod im B0` on the crossing kernel; if fewer directions are
   lost than the generic rank difference predicts, continue to the next a order.
3. Add the affine source derivative. For an actual lower solution use (8), then
   (3) for the final block. Compare against differentiating the full Cartesian
   residual before elimination. Equality of image dimensions is not this test.
4. Use an actual stage-9 solution for the physical x comparison, or retain all
   lower residual terms symbolically. A random low background need not extend
   far enough to define the required contact velocity. Substituting equations
   that do not hold at the background would falsely remove affine terms.
5. If the pooled image extends with constant rank, construct a rational local
   projector using a nonvanishing minor and differentiate its Schur residual.
   Record the minor as a guard. Test whether the resulting x transport includes
   precisely the a' mixing (14) and the missing X0/5h+4s term.
6. If this succeeds on a regular chart, ask whether the constraints are invariant
   under the resulting SPECIFIED motion. That last question concerns affine
   source identities, not just a connection or a finite symbol module, and is
   where a genuinely smaller route to (AX)(i) would have to appear.

Sources: M18 theorem.md Lemma 1 Remark 2 and Lemma 2; M25 theorem.md Lemma 3,
Propositions 2 and 5; M27 theorem.md sections 1--3; M32 theorem.md Lemma 5;
M40 theorem.md Lemma 1 and Theorem 2; M63 result.md sections 2--5 and the
accepted fact d23b8cb5; current X39 structure.md for the canonical frozen model.
