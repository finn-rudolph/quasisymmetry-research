# Choice of high-fiber representative

At a fixed feasible low jet L, write the high constraints and objective as

    M(L) H + h(L) = 0,
    A(L) H + T(L) Z + f(L).

Assume the stated constant ranks and exact affine dependence. Let P be any
generalized inverse with MP acting as the identity on range M, and let N
span ker M. Since feasibility means -h is in range M, H_p=-P h satisfies
the high constraints. Every other feasible H has the form H_p+N a, and Z
is free. Thus minimizing the objective norm over (a,Z) gives exactly the
same value as minimizing from any other feasible reference H_0. Choosing
the particular solution from zero, then a weighted minimum-norm active
fiber solution, removes inherited inactive components without adding any
equation or penalty. It neither changes pi_6(Z_10) nor the stage11 zero set.

Where the rank assumptions hold smoothly, the minimized scalar function of
L is identical. Consequently its derivatives in the same low coordinates
are identical as well. Different feasible high representatives may have
different coefficient-growth proxies; this is one reason those proxies
are not intrinsic radii of convergence.

`canonical_fiber.py` implements this reset after low constraint correction.
It records the previous/new high norms, quotient-value change and actual
constraint error. Floating point cancellation can invalidate an apparent
benefit, so value/constraint/derivative comparisons are mandatory before
using the variant for descent. No interval or exact numerical certificate
is claimed by this algebraic argument.

For highly anisotropic endpoint checks, `--fd-adaptive` scales the default
steps (.002,.0005) together so the larger step is at most
0.05*f/sqrt(abs(lambda)) in the tested eigen-direction. This keeps the
quadratic predicted objective perturbation local while preserving the
4:1 step-size comparison. Default derivative controls are unchanged.
