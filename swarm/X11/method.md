# X11 method and interpretation

This file documents numerical methodology; it is not an existence theorem.

The chart has F=b=|B|^2, G=B(F)=beta(p,b), u=partial_s, b0=1,
e_s0=1. Unknowns include C0 and |u0|. Stage-10 identities are constraints;
the new stage-11 equations are an affine least-squares problem in the high
fiber. The remaining low feasible base has numerical dimension eight.

We import X5's NormalizedStage and ExactHessian. For k=|u0| the physical
similarity is x'=kx, u'=u/k, s'=k^2 s. Row coefficients with s exponent l
scale as k^(-2l) for R1,R2; k^(1-2l) for R3pb; and k^(-1-2l) for R3ps,R3bs.
Only objective rows are weighted. Weights depend on low variables and their
first/second derivatives are included by AD. Every constraint correction is
followed by reoptimization of the high fiber. The reported objective is the
norm, and the trust model minimizes half its square. X5/reduced_hessian.md
provides the exact calculus formula under constant-rank assumptions.

b0=1 fixes the magnetic field scale. All comparisons within a run use rho=.3;
changing rho changes the row norm and requires a separate robustness audit.
Trust-ball steps use the full symmetric Hessian and include its negative
curvature. Retraction and rank decisions remain float64 computations.

## Diagnostics

With J=X_q(0), ell=1/|u0|, grad F=J^-T e_b and
 grad G=J^-T (beta_p,beta_b,0), record

- E=ell^3 |grad F cross grad G|, plus sin(angle(grad F,grad G));
- |G| ell, |grad F| ell, |grad G| ell^2;
- K4=sigma_min/sigma_max of the physical Cartesian Taylor magnetic Killing
  operator through degree four (X7/audit_mhs.py), also K2 and all six values;
- C0/|u0|, e_s0/|u0|^4, pressure margin 1-(C0/|u0|)^2, normalized strain
  after removing its flux-rescaling component;
- singular gaps and smallest-retained/largest ratios for the stage-10
  elimination and compatibility matrices;
- growth of coefficients of |u0| X(q0+J^-1 z/|u0|), using levels 3,6
  (low-only) and 4,10 (depends on the high representative).

Finite-jet growth is a proxy, not a proved radius of convergence. K4 is a
finite linear symmetry diagnostic, not distance to a nonlinear solution set.

## Guards (all imposed before seeing continuation outcomes)

E>=.003; rank angle>=.001; |G| ell>=.05; K4>=.001;
|C0|/|u0|>=.02; pressure margin>=.02; normalized non-flux strain>=.005;
low growth<=30; high growth<=40; s46/s1>=1e-11; compatibility gap>=3
orders of magnitude; M10 and fiber gaps>=4 orders of magnitude.

These thresholds restrict the search. X10 only proves an open dense rank-two
set in its stated toroidal analytic setting, not uniform lower bounds. A run
that reaches a guard is guard-limited; it does not prove that every descent
must reach the corresponding geometric boundary. Positive minima require
stationarity, an accurate positive-definite Hessian, inactive guards, and
rescaling checks. None is presumed.

Checkpoints are written as decimal coefficients as well as local numpy files,
since numpy files are ignored by the repository. Each trial's rejection cause
and each accepted point's diagnostics are written to JSONL.
