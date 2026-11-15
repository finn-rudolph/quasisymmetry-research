# X17 structural note: formal modes, the exceptional set, and a nonlinear limit

Evidence: written local proofs. This note is independent of the numerical or
finite-field rank calculations. All fields and coordinates below are local;
there is no assertion about nested toroidal domains.

## 1. Every strain-system mode lifts, including generalized zero modes

Let chi be real analytic or formal harmonic, B=grad chi, and K a Euclidean
Killing field satisfying K(chi)=1. Thus K is nonzero at the base point. Define

    V(B)={v : div v=0, (sym grad v)B=0}.

**Lemma S1.** Projection (f,v) -> v from the full linearized normalized
vacuum witness system onto V(B) is surjective in both the local analytic
and formal categories. Its kernel consists of the harmonic functions f
with Kf=0. Consequently the quotient of full linearized germs by tangent
symmetric germs is naturally V(B) modulo the six-dimensional Euclidean
Killing algebra. No ordinary-mode or periodicity assumption is needed.

**Proof.** X15's direct linearization gives precisely

    Delta f=0, div v=0, (sym grad v)B=0, Kf=-B.v.

Its contraction identity gives Delta(B.v)=0 for every v in V(B). It remains
to show that K maps local harmonic functions surjectively onto harmonic
functions. Put h=-B.v. Choose analytic flow coordinates (y1,y2,t), K=partial_t.
As K is Killing, the coefficients of the Euclidean Laplacian in these
coordinates are independent of t. Integrating h in t gives an analytic
or formal f0 with Kf0=h. Since [Delta,K]=0 and Delta h=0,
Delta f0=a(y1,y2) is independent of t. On t-independent functions the
Laplacian is a second-order operator in y whose principal matrix is
positive definite. The equation Delta g=-a with g independent of t has
a local analytic solution by noncharacteristic Cauchy-Kowalevski, and a
formal solution by the corresponding coefficient recursion. Then f=f0+g
is harmonic and Kf=h. The kernel assertion is immediate.

For a Killing v, the lifted equations are precisely the derivative of
Delta chi=0, Kchi=1 when K is varied in the Euclidean Killing algebra.
Conversely tangent symmetric germs have Killing v. The local symmetric
parametrization in X15 supplies all these variations. Passing to quotients
proves the final assertion. QED.

This fills a small logical gap in an argument based only on nonzero
Lie_K eigenmodes: invariant v can lift to a generalized zero mode f. The
explicit exceptional example below has exactly this form.

## 2. What all-order finite-rank failure does and does not imply

Let T_L=ker J_L at a compatible infinite symmetric background and let
S_m be the tangent space to the symmetric m-jet manifold. For L>=m,
consider the projected quotient

    E_{L,m}=image(T_L -> m-jets)/S_m.

Symmetric germs extend to every order, so S_m is contained in that image.
For fixed m the spaces E_{L,m} form a descending sequence of subspaces of
a finite-dimensional vector space. Hence they eventually stabilize.

**Lemma S2.** A non-Killing formal linearized germ exists if and only if
for some fixed m the stable space intersection_{L>=m} E_{L,m} is nonzero.

**Proof.** A non-Killing formal germ has a non-Killing finite jet, giving
a nonzero compatible class at that fixed m. Conversely a nonzero class
in the stable image is realized by compatible finite linearized jets:
the images at every finite truncation stabilize, and the restrictions
between those stable images are surjective. To see this directly, fix a
truncation n and choose a stage above the finitely many stabilization
indices needed for its image and for the image at n+1; an element in the
stable n-image lifts there and projects into the stable (n+1)-image.
Choose such lifts successively. Their coefficients define a formal
linearized germ whose m-class is nonzero. Symmetric components cause no
obstruction because all symmetric jets extend compatibly. QED.

Failure of (R_L) for every L is a moving-cutoff statement: it detects
nonsymmetry at some degree <=L-2, potentially a different degree each
time. It does not by itself imply the fixed-m condition of Lemma S2.
A toy linear system makes the distinction explicit. At stage L retain
x0,...,xL and impose xj=0 for j<=L-3. A benchmark allowing only the top
two coefficients is missed by one dimension at every L. Nevertheless
all coefficients of every infinite compatible solution vanish. The
extra direction has merely moved to degree L-2.

Thus a proof that V(B) contains only Killing germs would not, without
an additional uniform finite-tail argument, prove that (R_L) eventually
holds. The actual example below avoids this issue because its strain
is already nonzero at the base point.

## 3. Independent verification of the inverse-Gaussian exceptional mode

Let w=H+iT be the local holomorphic coordinate determined near
w0=1+i, zeta=x+iy=0 by

    zeta = integral_(1+i)^w exp(-(t^2-(1+i)^2)/2) dt.

The derivative of this map at w0 equals 1, so the holomorphic inverse
exists. Write q=dw/dzeta=exp((w^2-(1+i)^2)/2). Thus q(w0)=1. The physical
Euclidean metric in coordinates (H,T,z) is

    g=m(dH^2+dT^2)+dz^2,  m=|q|^(-2)=exp(-H^2+T^2).

The potential and symmetry are

    chi0=H+z, K=partial_z, B=m^(-1)partial_H+partial_z.

Define

    v=-(T/2)partial_H-(H/2)partial_T+T partial_z,
    f=-zT/2.

Equivalently v_x+i v_y=-i conjugate(w)/(2q), v_z=T.

**Lemma S3.** This is a real analytic non-Killing solution of the full
linearized witness equations. At the base point it lies on U, with
G=2 and W=det(grad F,grad G,B)=4. Therefore this one symmetric analytic
germ belongs to Exc: every (R_L), L>=6, fails.

**Proof.** H and T are harmonic conjugates, so chi0 and f are harmonic.
The coordinate divergence of v is zero and v(log m)=HT-HT=0; hence
its Euclidean divergence, m^(-1)partial_i(m v^i), is zero. Directly,
L_v g has the only nonzero entries

    (L_v g)_(HT)=(L_v g)_(TH)=-m,
    (L_v g)_(Tz)=(L_v g)_(zT)=1.

This tensor annihilates B=(1/m,0,1), but is not zero. Furthermore
B.v=dchi0(v)=T/2, while Kf=-T/2. Lemma S1's displayed linear equations
are therefore all satisfied.

Let A=|q|^2=exp(H^2-T^2). Then F=1+A and
G=B(F)=2H A^2. At H=T=1, A=1 and G=2. The coordinate determinant is

    det partial(F,G)/partial(H,T)=4T A^3.

Since the (x,y)->(H,T) Jacobian equals A and B_z=1, W=4T A^4=4 at the
base point. Both units are nonzero.

For every L>=6 the truncation of (f,v) lies in ker J_L. Its nonzero
base-point strain means its projection through L-2 is not tangent to
the symmetric locus, so it is outside the tangent of X15's exact tail
family N_L. That family already contributes dimension 3L+14 to the
kernel. Adding this independent direction gives

    rank J_L <= n_L-(3L+15),

and proves failure of (R_L) at every stage. This is an all-order exact
argument, independent of any sampled rank. QED.

## 4. Second-order equations and the limit of an affine ansatz

For expansions chi=chi0+e f+e^2 g2+... and
u=K+e v+e^2 w2+..., the second-order equations can be reduced to

    div w2=0, S_(w2) B=-S_v grad f.                 (1)

Indeed the identity used in X15 LM2, applied separately to the harmonic
potentials chi0 and f, gives

    Delta(B.w2+v.grad f)
       =2 div(S_(w2)B+S_v grad f)=0.

Lemma S1's harmonic lifting construction then finds harmonic g2 with
K g2=-B.w2-v.grad f. Conversely every second-order solution satisfies
(1). Thus no zero-frequency compatibility is lost by this reduction.

For this specific mode, write w2=(P,Q,R) in the (H,T,z) coordinate basis
and l=-2HP+2TQ. Equations (1), multiplied by 2 for the strain equation,
are explicitly

    2P_H+l+mP_z+R_H = -z/2,
    P_T+Q_H+mQ_z+R_T = T/2,
    P_z+R_H/m+2R_z = z/(2m),
    P_H+Q_T+R_z+l = 0.                            (2)

These are unrestricted local PDEs. No polynomial ansatz is imposed.

There is an elementary negative result for a much smaller ansatz.
Consider affine vector fields in these fixed (H,T,z) coordinates that
preserve Euclidean volume. Their H and T components must be

    u^H=aT, u^T=aH,

and their z component bH+cT+e, with constants a,b,c,e. To verify this,
insert a general affine field in div_g u=partial_i u^i-2H u^H+2T u^T=0;
the independent quadratic, linear and constant coefficients force the
stated form. Their strain tensor has only entries

    (L_u g)_HT=2am, (L_u g)_Hz=b, (L_u g)_Tz=c.

**Lemma S4 (restricted ansatz obstruction).** There is no normalized
witness solution with such an affine u near K+e v and nonzero a,c.

**Proof.** The determinant is 4abc m. A nonzero gradient in the strain
kernel forces abc=0, so near the candidate, where a and c are nonzero,
b=0. The strain kernel has T-component zero. Therefore a gradient in
that kernel has chi_T=0 and chi_z=-(2a/c)chi_H. Hence
chi=P(H-(2a/c)z). Harmonicity is

    (m^(-1)+(2a/c)^2) P''=0,

so chi=A H+Bz+constant with B=-2aA/c. But

    u(chi)=aA T+B(cT+e)=-aA T+B e,

which cannot be the nonzero constant 1 unless aA=0; this would also
force B=0 and is impossible. QED.

This excludes only the displayed affine-coordinate ansatz. It is not
an unrestricted second-order obstruction, and cannot replace the
parent's exact Jacobian/augmented-rank calculation for (2).

## 5. Nonlinear cautions at an exceptional point

A failure of the rank criterion, even with a genuine analytic mode,
does not prove a nonlinear branch. If a finite stage has kernel
T N_L plus one exceptional direction e, a local Lyapunov-Schmidt
reduction may be written schematically as

    a C(s,a)=0,

where a is the non-symmetric amplitude and a=0 parametrizes the exact
symmetric-low-jet family. A quadratic obstruction for the pure e
direction excludes a branch with precisely that tangent. To exclude
all transverse tangents one must also allow mixed second derivatives
with every symmetric tangent. Even if those cannot cancel the pure
quadratic obstruction, branches with higher contact to the symmetric
locus require a further argument: their first tangent may be entirely
symmetric and their non-symmetric amplitude may start at higher order.
No unrestricted nonlinear rigidity claim is made in this note.

## 6. A divided-equation rigidity theorem at a corank-one exceptional point

The following finite-dimensional statement resolves the higher-contact
issue in Section 5 whenever its explicit hypotheses are verified. It is
not restricted to quadratic polynomial systems, though that is the
application here.

**Theorem S5.** Let E:O subset R^n -> R^m be real analytic, with E(x0)=0.
Suppose N is an embedded analytic d-dimensional manifold of exact zeros
through x0 and

    rank DE(x0)=n-d-1.

Choose e in ker DE(x0) outside T_(x0)N. Let H=D^2 E(x0). Suppose

    rank [ DE(x0), H(e,T_(x0)N), H(e,e) ]
         -rank DE(x0)=r.                          (3)

Here brackets mean the span of the displayed vectors in the target;
H(e,TN) may be represented using any basis of TN. Suppose furthermore
that there is an embedded analytic (d+1-r)-dimensional manifold D,
through x0 and contained in N, such that at every x in D near x0
there is a vector in ker DE(x) transverse to T_x N.

Then after shrinking O,

    {E=0}=N.

In particular there is no analytic, smooth, or continuous branch of
actual zeros leaving N in this neighborhood, including branches with
arbitrarily high contact to N.

**Proof.** Select n-d-1 components of E with independent derivatives.
Their common zero set M is an analytic (d+1)-manifold containing both
N and {E=0}. Since N has codimension one in M, choose analytic local
coordinates (s,a) on M in which N={a=0}, with the a-coordinate vector
at x0 equal to e modulo TN. Each remaining component of E restricted
to M vanishes at a=0, so analytic division gives

    E_j|_M=a h_j(s,a).                             (4)

For example h_j(s,a)=integral_0^1 partial_a E_j(s,ta) dt is analytic.
Since every component derivative of E vanishes on T_(x0)M, h(x0)=0.

The derivative of h at x0 consists, modulo im DE, of the mixed Hessian
H(e,TN) and one half of H(e,e). Corrections from the second derivatives
of the parametrization of M lie in im DE. Projection of the remaining
equation coordinates identifies the target quotient by im DE, so (3)
is exactly rank Dh(x0)=r. A different choice of e modulo TN gives the
same rank: H(TN,TN) lies in im DE because N consists of exact zeros.
Consequently the change in the pure term lies in the span of the mixed
terms, and the mixed span itself is unchanged modulo im DE.

At any point x of N, the tangent derivative of E on M in the s-directions
vanishes and its derivative in the a-direction is h(s,0). Thus the
assumed extra kernel vector at a point of D implies h(s,0)=0 there.
Hence D is contained in {h=0}. Choose r independent components of h.
Their common zero set P is a manifold of dimension d+1-r containing
{h=0} and D. The inclusion of the embedded manifold D into P has equal
dimension and is locally open. After shrinking the neighborhood,
{h=0}=D, and in particular every h-zero has a=0. By (4), an E-zero with
a!=0 would be an h-zero, a contradiction. Thus every E-zero lies in N;
the reverse inclusion was assumed. QED.

There is also a formal consequence. In the coordinates on M, the
independent h-components are part of an analytic coordinate system.
As a vanishes on their zero set P=D, analytic division in these
coordinates gives a=sum c_j h_j. Multiplying by a and using (4),

    a^2=sum c_j (E_j|_M).                          (5)

Thus the square of the transverse coordinate belongs to the local
analytic ideal of E, modulo the selected equations defining M. After
substitution into a formal power-series solution over R or C, the
selected equations vanish, (5) gives a^2=0, and the integral-domain
property gives a=0. This treats formal solutions without assuming
convergence of their coefficients.

### Application data at the inverse-Gaussian seed

The parent's characteristic-zero matrix audit records

    n=780, d=44, rank J10=735,
    rank [J10,H(e,TN)]=749,
    rank [J10,H(e,TN),H(e,e)]=750.

Thus r=15 and the required family D has dimension45-15=30. The exact
source of these ranks is `runs/mixed_rational.json`; this note itself
contains no numerical rank claim. The exceptional translation family
proved in `translation.md`, Proposition 4, has dimension10. It is
embedded already in the potential four-jet and therefore in Sym_8.
The remaining proposed dimensions are five persistent level9 transfer
kernel directions and fifteen level10 symbol directions. The proof that
these form a 30-dimensional D with the required extra kernel is the
separate tail-family construction. The theorem applies only after that
construction is proved; the dimension sum alone is not sufficient.

Once that construction is established, Theorem S5 gives Z10=N10 locally
at this exceptional seed, despite its one-dimensional excess tangent
kernel. Since N10 has symmetric projection through level8, every nearby
stage10 zero has zero base-point strain. Translating the base point of
an actual smooth solution then sets the strain to zero in a spatial
neighborhood, proving Euclidean symmetry. For formal germs, substitute
the formally translated jets into (5); the formal-domain argument gives
the same conclusion. This is local rigidity at the specified exceptional
seed and its neighborhood, not a classification of every point of Exc.

The construction is now completed in `tail30.md` and has been independently
checked against M18's explicit formulas. Its five level9 directions are
ker T10 within stream plus A, and the normalized exceptional mode has
zero level1. Therefore its interaction with those tails first appears
at level10 and stays in the seven-dimensional stream image. It is
cancelled by a level9 symbol correction and then a level10 correction;
all fifteen top-symbol parameters remain free. This proves the exact
30-dimensional D required above. Combined with the exact-Q ranks,
Theorem S5 therefore applies at the inverse-Gaussian seed, with no
remaining conditional step in this local conclusion.
