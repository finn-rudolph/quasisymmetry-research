# Degeneration diagnostics and their limits

All runs enforce b(0)=1 and e_s(0)=1 in the s-gauge, with C0 and |u0| free.
At the origin, compute the physical matrix X_q and its inverse. Then

    u=X_s, grad p=(X_q^-1)[0,:], grad u=X_sq X_q^-1.

The symmetric part S of grad u is measured after removing its best projection
onto sym(u tensor grad p). This removes strain generated solely by rescaling
u by a flux function. Its norm divided by |u0|² is recorded as strain_mod_flux.
Nonzero values obstruct u being a flux multiple of a Euclidean Killing field;
they are not a norm of distance to the entire nonlinear symmetric solution set.

Under x'=k x with B and p pulled back, u'=u/k, C'=C/k, beta'=beta/k,
D'=D/k, s'=k²s and e_s'=e_s/k⁴. Thus C0/|u0|, beta0/|u0|,
e_s(0)/|u0|⁴, and ||S modulo flux||/|u0|² are similarity-invariant.
The pressure-gradient margin 1-(C0/|u0|)² = |grad p|²/|u0|² follows from
B cross u=grad p and |B|=1. Going to zero is pressure-gradient degeneration.

The residual normal_objective is the stage-11 least-squares value after the
physical rescaling k=|u0| (so the rescaled |u0|=1). For a residual coefficient
with s exponent l, row scalings are k^(-2l) for R1,R2; k^(1-2l) for R3pb;
k^(-1-2l) for R3ps,R3bs. Reoptimising the same affine fiber with those row
weights is equivalent to solving the transformed high-level least squares.
This makes a fall caused only by increasing |u0| distinguishable from a fall
in the physically normalised residual. Changing rho still changes the norm.

The chart_growth is M15's finite-degree coefficient ratio (c10/c4)^(1/6)
in rho=1 units. It mixes different fields and is chart-dependent. The
normal_growth instead uses coefficients of

    X_normal(z) = |u0| X(q0 + X_q(0)^(-1) z/|u0|).

Its linear term is the identity, and it is invariant under physical similarity.
normal_growth_low uses levels 3 to 6, wholly in the nonlinear low base.
normal_growth uses levels 4 to 10, including a choice of invisible high-fiber
coefficients. The latter may depend on that representative. None of these
finite-degree ratios proves a radius of convergence of an infinite series.
All numerical growth claims will be explicitly restricted to these proxies.

The stage-10 condition's smallest retained singular value (s46), the gaps in
M10 and the active stage-11 fiber, and cond(X_q) monitor numerical/chart
degeneration. Their values depend on rho and the chosen coordinates.
