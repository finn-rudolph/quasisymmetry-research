# X10: rank-one invariants on compact quasisymmetric tori

This file distinguishes a regular weak-QS witness from the triple-product
equation alone. Put F=|B|^2 and G=B(F). All fields and flux functions are
single-valued. A **regular weak-QS foliation** means

    div B=div u=0,  B cross u=grad psi,  u(F)=0,

where the connected regular levels T_s={psi=s} are compact tori. Thus
B,u are independent tangent fields on each T_s and [u,B]=0. Regularity
below can be taken as B,u C2 and psi C3. A smooth proper torus fibration
over an interval suffices; all arguments are local in that interval.
Force balance is not assumed until explicitly stated.

## Theorem 1. The constant-range alternative (smooth; proved)

If dF wedge dG=0 throughout such a connected torus fibration, precisely
one of the following alternatives holds:

1. F is constant on every T_s (the constant may depend on s).
2. There are two constants m<M such that min(T_s) F=m and max(T_s) F=M
   for every s.

In particular, if the oscillation of F on a sequence of tori tends to
zero, alternative 1 holds. No analyticity, irrationality, finite-order
turning points, or common globally defined function G=g(F) is required.

### Proof

**Local scalar ODE.** At any point where dF!=0, choose coordinates
(F,y,z). The rank-one identity gives G_y=G_z=0, so G=g(F) locally with
g C1. Along a B trajectory, f'=g(f). If its initial G is zero, uniqueness
forces F to remain constant for a short time. This assertion is local;
different connected sheets may carry different functions g.

**Extremum envelopes.** A local trivialization x(s,q), q in T2, makes
f(s,q)=F(x(s,q)) C1 on a compact parameter set. Its extrema

    M(s)=max_q f(s,q),       m(s)=min_q f(s,q)

are locally Lipschitz: a bound for |f_s| is a common Lipschitz constant.
They are therefore differentiable almost everywhere and absolutely
continuous on compact subintervals. If M is differentiable at s0 and
q maximizes f(s0,q), the nonnegative function M(s)-f(s,q), vanishing
at s0, has derivative zero there. Consequently f_s(s0,q)=M'(s0).
Tangential derivatives of f vanish at a maximizer. In intrinsic form,

    dF=M'(s0) dpsi at EVERY maximizer on T_s0.              (1)

The identical assertion holds for minimizers and m'.

**Nonconstant tori have zero envelope derivatives.** Suppose T_s0 is
nonisodynamic, M is differentiable there, and M'(s0)!=0. Let E be the
nonempty compact set of all maximizers on T_s0. Equation (1) implies
dF!=0 on E, whereas G=0 there since B is tangent to T_s0. The scalar
ODE argument makes E locally invariant under B. It is also locally
invariant under u, since u(F)=u(psi)=0. At each point of E the map
(t,r) -> flow_u^r flow_B^t(x) has invertible derivative into T_s0,
because B,u span its tangent plane. Its small image lies in E. Thus E
is both open and closed in the connected torus, and E=T_s0, a
contradiction. Hence M'=0 whenever M is differentiable on a
nonisodynamic torus. Likewise m'=0.

**Across the family.** Let A=M-m>=0. On each connected component I0
of the open set {A>0}, M and m have derivative zero almost everywhere.
Absolute continuity makes both constants on I0, with A a positive
constant. Such a component cannot have an endpoint inside the base
interval: continuity there would give A=0 and the same positive value.
Thus {A>0} is either empty or the entire connected base interval.
This proves the alternative. QED.

## Corollary 2. Collapse to a constant-strength core (smooth; proved)

Suppose the tori shrink in Hausdorff distance to a compact set Gamma,
F is continuous up to Gamma, and F is constant on Gamma. If F varies
on at least one torus, dF wedge dG is not identically zero.

Proof. Uniform continuity gives osc(T_s) F -> 0 as T_s shrinks to
Gamma. Theorem 1 would otherwise force F to be constant on every
torus. QED.

Gamma need not be a regular axis, a curve, or even a manifold. No
force balance is used. A regular magnetic axis is useful for proving
the constant-strength-core hypothesis; that issue must not be omitted.

## Axis hypotheses: first facts

Let Gamma be a connected closed regular magnetic axis: B is nonzero
and tangent there, psi=0, dpsi=0, and the Hessian of psi is positive
definite on the two-dimensional normal bundle. Let u extend C2 to
Gamma. Since B cross u=0, u=h B on Gamma. Restricting [u,B]=0 to the
axis gives B(h)=0, so h is one constant on Gamma. If h!=0, u(F)=0
implies B(F)=0 on Gamma and hence F is constant there. Corollary 2
then applies.

The alternative h=0 is real in the weaker closed-line framework:
u may vanish on Gamma. It cannot simply be discarded by saying
"C=u.B is nonzero away from the axis". Nor can one assume without
proof that C is a flux function on rational tori.

Further axis and force-balance consequences are developed below.

## Theorem 3. The standard flux-C axis case (smooth; proved)

Assume a regular weak-QS foliation extends to a regular closed magnetic
axis as above. Assume equilibrium

    (curl B) cross B=grad p,   p=P(psi),

including constant p (vacuum or force-free). Suppose C=u.B is a C1
function c(psi) up to the axis. Then h!=0 and F is constant on Gamma.
If F varies on a flux torus, dF wedge dG is not identically zero.

In fact the flux-C hypothesis can be weakened to: if h=0, then
dC=0 on Gamma. Dense field lines on a sequence of tori approaching
Gamma suffice for this weaker condition. Neither analyticity nor
nonzero current is assumed.

### Proof

Only h=0 must be excluded. Fix an axis point, write B=b t with b>0,
and let Q be the positive definite transverse Hessian of psi. Since
u vanishes on the axis, for a normal displacement r one has

    u(x+r)=L r+O(|r|^2),   grad psi(x+r)=Q r+O(|r|^2).

There is no tangential first derivative of u, because u=0 all along
Gamma. Differentiating B cross u=grad psi gives

    L_perp=-J Q/b,

where J rotates the normal plane by 90 degrees. It is invertible.
If dC=0, differentiation of C=u.B gives t.Lr=0. The first-order
part of u(F)=0 is therefore

    (L_perp r).grad_perp F=0 for every r,

which forces grad_perp F=0 on Gamma. Force balance gives

    (B.grad)B=grad(p+F/2),

and grad p=0 on the axis. Its normal component is

    F kappa=(1/2)grad_perp F=0.

Thus Gamma has zero curvature everywhere, impossible for a regular
closed curve in Euclidean space. Hence h!=0; the earlier axis
argument and Corollary 2 finish the proof. If C=c(psi), then dC=0
on the axis directly.

For the dense-line version first note the equilibrium identity

    B(C)=B(u.B)=(u.grad B).B+u.grad(p+F/2)=u(F)=0.       (2)

Here commutation and u(p)=0 were used. C is constant on every torus
with a dense B trajectory. Suppose such tori approach Gamma and
h=0. On a normal section at any axis point, their intersections
have the form r=sqrt(2s) Q^(-1/2) v+O(s), |v|=1. Since C=0 on
Gamma, its linear term takes the same value for every v on a
sequence s->0. A linear form constant on an ellipse is zero.
Thus d_perp C=0; its tangential derivative is also zero. The
preceding argument again gives a contradiction. QED.

This proof extends the flux-C part of L4's axis lemma, and explicitly
accounts for the possibility c(0)=0. Merely assuming c is nonzero
on the punctured torus is not the justification.

## Theorem 4. Vacuum: no axis is needed (smooth; proved)

Let B be vacuum (curl B=div B=0) on a connected open Euclidean
toroidal shell carrying a regular weak-QS foliation. If F varies
on a torus, then dF wedge dG is not identically zero on the shell.
This includes every regular-axis vacuum configuration satisfying
the witness definition, regardless of whether C is a flux function.

Proof. Vacuum gives Delta B=0 componentwise and

    Delta F=2 sum_(i,j) (partial_i B_j)^2 >=0.

If rank one held, the nonisodynamic alternative of Theorem 1 would
give one common maximum M throughout the shell. A maximizing point
on any interior torus is an interior local maximum of the
subharmonic function F. The strong maximum principle makes F
constant on the connected shell, a contradiction. QED.

No magnetic-symmetry classification, C7's resonant-vacuum theorem,
or near-axis expansion is used. The result also covers a shell
without an enclosed axis and does not require C!=0.

## Lemma 5. Closed-line rank one fixes period and action (analytic; proved)

Let an analytic B and a smooth flux function psi carry a smooth family
of closed B trajectories gamma_s, with psi(gamma_s)=s. Assume B!=0,
dF wedge dG=0 in a neighborhood of the family, and F is nonconstant
along each trajectory. Suppose their positive traversal periods T(s)
are smooth, with fixed winding/multiplicity. Then locally in s:

    T(s)=constant,
    A(s)=integral_(gamma_s) B-flat=integral_0^T F(gamma_s(t))dt
         =constant.                                      (3)

All F profiles agree up to a translation of B-flow time. If moreover
force balance holds with p=P(psi), then P'(s)=0.

### Proof

Choose smooth initial points q(s), with G(q(s0))!=0, and set
x(s,t)=flow_B^t(q(s)), f(s,t)=F(x(s,t)). Pulling back the rank-one
two-form to (s,t) gives

    f_s f_tt - f_t f_st=0.                               (4)

Near t=0, f_t!=0, so f_s/f_t=a(s) is independent of t. Both f_s
and f_t are real-analytic in t (analytic B and its variational
flow); the identity theorem extends

    f_s=a(s) f_t                                         (5)

through every turning point, around the whole closed line. This
requires no division at a turning point and handles arbitrary
finite-order degeneracy. At a base point with f_t!=0, differentiate
f(s,T(s))=f(s,0). Equation (5) and periodicity of f_t imply T'=0.
Integrating (5) over the now fixed period gives A'=0. Integrating
the first-order transport equation (5) yields the asserted time
translation of profiles.

For force balance, set beta=B-flat and Y=partial_s x. The standard
variation of a closed line integral follows from Cartan's formula:

    A'=integral_0^T d beta(Y,B) dt
       =-integral_0^T dp(Y)dt=-T P'(s),                  (6)

since d beta(Y,B)=(curl B).(Y cross B)=-dp(Y) and psi(x)=s.
The exact derivative term from Cartan's formula integrates to zero.
Equations (3) and (6) give P'=0. QED.

Analyticity is used only for continuation of (5) across turning
points. Finite-order turning points with enough differentiability
give the same result by matching derivatives. No blanket smooth
version of Lemma 5 is asserted for profiles flat to all orders.

## Theorem 6. Nonconstant pressure: the rational-axis exception is excluded

Assume the regular-axis setting of Theorem 3, B real-analytic, and
P'(s)!=0 on all sufficiently small positive flux levels. No flux-C
hypothesis is imposed. If F varies on any torus in the connected
foliation, dF wedge dG is not identically zero.

### Proof

Assume rank one. Theorem 1 makes every torus nonisodynamic. If h!=0,
Corollary 2 already gives a contradiction. Suppose h=0. Equation (2)
and the last argument in Theorem 3 show that no sequence of tori with
dense B trajectories can approach the axis. Thus, in a whole
punctured collar, B has no dense trajectories on any torus.

For completeness, independent commuting B,u on a compact torus give
a transitive R2 action: the orbit map is locally a diffeomorphism,
its stabilizer is a lattice, and the torus is R2/lattice. Therefore
B is linear in the associated angular coordinates; its trajectories
are either all dense or all closed. The lattice, and thus the B
direction in a fixed homology basis, depend smoothly on the flux
parameter. One way to see this is to take the leafwise closed
one-forms dual to B,u; their periods over a transported homology
basis are a smooth invertible period matrix.

In the collar the B direction is always rational. A continuous map
from an interval into rational directions in RP1 is constant (in
each affine chart this is the elementary fact that a connected
subset of Q is a point). Hence the primitive closed-line homology
and multiplicity are fixed, and the positive B periods depend
smoothly on s. Choosing q(s) supplies the families in Lemma 5.

F is nonconstant along each such line. Otherwise u(F)=0 and the
commuting transitive B,u action would make it constant on the
whole torus: translate that closed line by the u flow. Lemma 5
therefore gives P'(s)=0 throughout the collar, contradicting the
pressure hypothesis. QED.

More generally it suffices that P' is not identically zero in any
collar. If P is analytic and nonconstant this follows automatically.
The theorem is not an all-closed-field-line obstruction in general:
the rank-one identity is essential to (4).
