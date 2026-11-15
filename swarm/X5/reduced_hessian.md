# Exact reduced Hessian for an affine high fiber

This is a calculus identity, not an existence or nonexistence claim for QS jets.

Let y=(L,H,Z), c(y)=(c_lo(L),c_hi(L,H)), f(y)=f_new(L,H,Z) be twice continuously
differentiable. Assume c_hi and f are affine in (H,Z), all the ranks below are locally
constant, the feasible low data form an embedded manifold M, and the minimum of
|f| over the feasible high fiber exists. Equip M with the Euclidean metric in L.
At a feasible fiber-optimal representative y, put r=f(y). Let Q have orthonormal
columns spanning T_L M. Pick a full tangent lift V, with V_L=Q and Dc V=0, adjusted
by active high fiber directions so that Df V is orthogonal to the image of the high
fiber. Let W span the active high fiber, normalised so that (Df W)^T(Df W)=I.
Invisible fiber directions are quotiented out; the value is independent of them.

Choose lambda so that

    Df^T r - Dc^T lambda = (Q g, 0, 0),  g=(Df V)^T r.

Such lambda exists because the objective gradient vanishes along the high fiber,
and subtracting its tangent low component leaves a normal covector. Define

    R = sum_a r_a D² f_a - sum_j lambda_j D² c_j,
    K = V^T R W.

Then the Riemannian Hessian of phi(L)=min_{c(L,H)=0} |f(L,H,Z)|²/2 is

    Hess_M phi = (Df V)^T(Df V) + V^T R V - K K^T.                 (1)

## Proof

Use local geodesic coordinates t on M at L. For any tangent extension with first
derivative V, differentiating c=0 twice gives Dc y_ij = -D²c[V_i,V_j]. Since
the low acceleration of a geodesic is normal to M, (Qg) dot (y_ij)_L=0.
Twice differentiating |f|²/2 therefore gives

    V_i^T(Df^T Df + R)V_j.

If a high fiber derivative W a_i is added to V_i, the second variation is the
quadratic form of the same Lagrangian Hessian on V dt + W da. Because c and f are
affine in the high variables, W^T R W=0. Thus its high-high block is I. The
low-high block is K because (Df V)^T Df W=0 by the chosen lift. Stationarity
of the optimal high fiber derivative gives da=-K^T dt. Substitution gives (1).
Any invisible fiber vector has zero cross block by differentiation of the fact
that phi is independent of its coordinate, so passing to the active quotient is
legitimate. This proves the formula.

The implementation in `exact_hessian.py` uses M15's separated SVDs to construct
Q, V, W and lambda without forming the badly conditioned full constraint inverse.
It evaluates R V by JAX forward-over-reverse differentiation with fixed weights
(r,-lambda). The Hessian formula is exact; float64 arithmetic and singular-rank
decisions still require numerical validation and are not interval-certified.

## Why the high representative matters for the gradient

Projecting f onto the cokernel of the active high block gives the correct value
at every representative of a feasible high fiber. It does NOT make the projected
Jacobian at an arbitrary representative the derivative of that value. The block
itself depends on L. One can differentiate its projector, or evaluate Df at the
fiber-optimal representative and use the envelope theorem. X5 uses the latter.
M15's constraint corrector generally leaves that representative; it must be
followed by a new fiber optimisation before differentiating. At the saved b1
endpoint, the high correction is 0.01146 and the gradient changes by 81.4%, even
though the projected objective value is unchanged. This is a numerical audit
of that endpoint, not a bound on every M15 gradient.

## Application limits

The expected stage-10 ranks are assumed (lo=198, M10=572, conditions=46, active
fiber=233), and their gaps are monitored. The formula ceases to apply across a
rank change. A finite positive eigenvalue estimate only supports a local
minimum after stationarity and numerical error have also been established.
