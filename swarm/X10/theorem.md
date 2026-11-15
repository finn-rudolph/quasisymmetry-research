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
