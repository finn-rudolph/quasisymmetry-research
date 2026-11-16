# M23 working memory

**Status (15 Nov, start):** reading done (X28 theorem/vacuum/higher/pressure/audit, referee M1 M3 M4 M10 X8 X28 X30,
X8 result, reference Sec. 2). Building an exact jet-variable engine for X28's recurrence (Q2, Q3 as differential
polynomials in kappa, tau, sigma). No result yet.

## Plan
1. `engine.py`: X28's recurrence (RZ, RX, RY, terminal R_N) with kappa, tau, sigma as jet variables (g = 1, i.e.
   arclength as the independent variable; eta kept or scaled to 1), exact over Q (python-flint). Validate against X28's
   helical control (vacuum_constant_control.py) and X28's circular pressure control.
2. Explicit Q2 (second order), then C3 = 0 and Q3 (third order): differential orders, leading coefficients,
   structure; linearisation about helices (dispersion relation) and about general solutions.
3. Global argument: weights, period integrals, closure of the Frenet frame.
4. Pressure; secondary: flux-torus identity from M21's strain form.

## Conventions (X28's)
Frame (n, b, t), t' = g kappa n, n' = -g kappa t + g tau b, b' = -g tau n; V1 = (a u, b u + d v, 0), a = eta/kappa,
d = 1/a, b = d sigma; Riccati sigma' + nu(1 + sigma^2 + a^4) + 2 g tau a^2 = 0.
