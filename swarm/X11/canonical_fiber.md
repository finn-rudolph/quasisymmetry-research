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

## Negative numerical result and Euclidean cleanup

At C_polish4, the weighted reset increased the high norm from 9931 to
27962, and constraint error from 1.13e-10 to 1.77e-10. The quotient value
changed relatively by 1.21e-6. Weak Hessian finite differences were not
controlled (full-vector relative errors 5.4e4 and 2.4e5); adaptive strong
checks had errors 6.8% and 8.7%. This reset is rejected for this search.
Algebraic equivalence does not imply improved floating point conditioning.

There is a different exact minimum-norm construction. With N spanning
ker M, put A_f=[A N,T], and let V_0 span ker A_f. The columns of
W=diag(N,I)V_0 span precisely the high directions preserving both the
constraint vector and the full objective vector. Indeed every high
constraint-preserving direction is (N a,z), and its objective change is
A_f(a,z). Both implications follow, and injectivity of diag(N,I) gives
the stated rank. If U is an orthonormal basis for range W, all equivalent
high vectors are h+U a. Their squared norms equal
||(I-UU^T)h||^2+||U^T h+a||^2. The unique smallest high vector is therefore
h-UU^T h. This preserves the low jet and every residual in exact arithmetic.
On a constant-rank patch it also preserves the scalar quotient function
and its derivatives. `minimum_high_norm.py` implements this construction;
its numerical adequacy requires the same independent checks.

The first float orthogonal cleanup reduced high norm9930->779 but perturbed
the full residual by4.55e-8 and left stage10 error6.37e-9. This is unacceptable
for search even though the coefficients are smaller. Optional `--repair-high`
repeats the existing structured high-constraint correction and affine-fiber
optimization, always holding the low jet fixed after the initial correction.
It tests whether roundoff from the nullspace projection can be repaired;
the final vector need not be the numerical Euclidean minimizer. Raw cleanup
and repaired norms/errors are logged separately. This is not a new equation
or a relaxation of acceptance thresholds.

The repaired test restores stage10 error7.31e-11 and quotient agreement
1.12e-7 relative, with high norm779.37. It still fails the weak Hessian
control: full HVP errors1.9e4 and2.5e4 at h=.002,.0005. The strong adaptive
direction has errors.145% and1.125%, but the smaller-step constraint error
1.014e-10 slightly exceeds the search threshold. Thus coefficient compression
works approximately, while a reliable exact-Hessian continuation has not
been established. The original C search endpoint is retained as the reported
endpoint; these three cleanup audits are not accepted descent trajectories.
