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

## Initial guards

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

Runs launched after the X5 face continuation also print each trial as it
finishes and check stop files between trials, preserving the last accepted
point. Earlier runs check stop files only between outer steps; their recorded
stopping behavior is unchanged. Wall-clock limits remain outer-step checks.

## Unit gauge and followup variations

Most subsequent runs use the equivalent |u0|=1, free positive e_s0 slice.
The proof and exact row scaling are in unit_gauge.md. The low rank becomes197
and the base remains eight-dimensional. The extra explicit guard is
e_s0/|u0|^4>=1e-5. Fixing signed beta0 beta_p/|u0|^2 adds an exact rank-cross
level constraint and gives seven low directions; its Lagrange curvature is
included in the Hessian.

The B followup deliberately tests weaker guard values K4>=.0003,
s46/s1>=1e-12, strain>=.001, at fixed E=.004. These are a documented sensitivity
test, not the original thresholds. Other guards retain their original values.

Near the exact-seed locus the reduced derivative has four much stiffer modes
than the remaining four. Optional polishing takes up to two Gauss--Newton
steps in the first k right singular directions (k=3 or4), each bounded by
5% of the trust radius. The original exact-Hessian step is capped at80% of
that radius. Acceptance checks the actual low displacement, feasibility,
physical guards and objective decrease, and uses the original Newton predicted
reduction. Earlier tests recomputed prediction on the curved polished step;
that rejected genuine descent and was corrected before pin_curve. This is an
optimization heuristic, not a new convergence theorem. Ordinary unpolished
runs use the tangent step radius, followed by nonlinear constraint retraction.

Optional predictor correction uses two chord steps with the old constraint
Jacobian, accepting them only if constraint norm improves, then uses the
fresh structured corrector and high-fiber reoptimization as usual.

## Precision audit scope

high_precision.py independently evaluates rational Taylor residuals with
mpmath at60 digits. Its stage10 iterative refinement solves each scaled
correction with float structured inverses but accumulates coefficients in
high precision; the final constraint norm is recomputed with mpmath.
The stage11 affine projection still uses a float fiber basis. This supports
numerical stability checks; it is neither a rigorous nonzero lower bound nor
a40-digit stage11 root certificate. Full stage11 residual can increase after
stage10 correction because that changes the optimal high representative;
the projected value is the relevant comparison.

All numerical findings have evidence level CLAIM. Fixed ranks, finite
precision, finite degree, and chosen chart/guard restrictions prevent global
conclusions about analytic germs, convergence, or toroidal equilibria.

## Additional guard and Cartesian audit sensitivity

After the first D run reached K4=.001 while its absolute smallest magnetic
singular value was still .197, a followup uses K4>=.0003 together with absolute
physical sigma_min>=.05. The original constraint and other guards remain.
This is a documented guard sensitivity chosen after seeing the endpoint.
Both singular values are similarity invariant: the magnetic operator uses
ell=1/|u0| on translation columns and ell^d on degree-d Cartesian derivatives;
these factors cancel x'=kx exactly. Field amplitude is fixed by b0=1.

M19's independent Cartesian Phi audit uses a different fiber/norm, so its
values are not identified with the chart objective or used as a Newton model.
At fixed k, each Phi term scales k^-4 under physical similarity, and its
degree-seven coefficient scales k^-11. Therefore multiplying the scaled
Phi norm by k^11 returns its unit-u value for our inputs. This follows directly
from two derivatives in u.grad (u itself scales k^-1) and two more in Lap;
the remaining terms have the same four inverse-length factors.
cartesian_audit.py checks expected generic matrix/coupling ranks676/17 using
gaps, column/row scaling, and direct full residual recomputation. These are
numerical diagnostics, not a new existence or nonextension certificate.

The optional `--equilibrate` flag changes the high-column coordinates used
for structured inverses and the objective affine-fiber solve. It leaves the
equation row norms and physical guards unchanged. Algebraic identities and
the numerical controls are in phi_method.md. Rank-gap diagnostics from these
runs are explicitly tagged as column-equilibrated and should not be compared
to unscaled singular ratios as if they were geometric invariants.

The search also tests M19's projector-free compatibility expression through
phi_chart.py, using a rotationally invariant physical tensor norm. This is a
distinct normalized objective; its trajectories are excluded from the main
chart-residual plot. All such outputs carry objective_name in their JSON.

Later C runs test up to six stiff-mode corrections (--polish-rounds 6),
instead of the default two, still capped individually at5% of the trust
radius. The final actual low displacement must remain within the trust ball;
six corrections are not assumed to satisfy this automatically. The original
Hessian model prediction and measured objective decrease govern acceptance.
These runs also test a larger trust cap after smaller steps agree with the
model. Failed larger trials are retained; in C the radius.6 trials fail
stage10 retraction even when radius.3 works. This is numerical algorithm
evidence, not a statement about a geometric boundary.

C corrector targets are relaxed to2e-11 and then5e-11 as post-fiber float
errors remain around3-5e-11. The accepted stage10 threshold stays1e-10.
Reported residuals are the measured values, not the requested targets.
Positive-Hessian checkpoints now log the unconstrained Newton-step norm;
a positive Hessian and a small absolute gradient are insufficient for a
minimum when that step remains large or the relative gradient is nonzero.

Rank and physical guards are checked at the accepted jets and trial endpoints.
No claim is made that every continuous interpolation between them satisfies
the same guards. Later logs also retain signed beta0 beta_p/|u0|^2.

After detecting a signed-rank jump in C, final X5/Phi followups use
`--hold-signs`: the signs of beta0 and beta0*beta_p must match the initial
jet at every accepted endpoint, with the same .05 and .003 magnitude
floors. Earlier trajectories are not retroactively claimed to satisfy this
extra guard. Matching endpoint signs still does not certify a continuous
retraction path or exclude an even number of crossings between endpoints.

The final X5 retraction sensitivity test allows twelve fresh stage10 Newton
corrections (`--retract-iterations 12`), compared with the default six. This
responds to rejected larger trials with constraint errors around1e-6 while
half-sized trials reach1e-12. Acceptance tolerances and signed physical
guards are unchanged. More iterations are an algorithmic test, not evidence
of a singular geometric limit.

Later derivative controls also report the central second difference of
half the squared minimized residual (`energy_curvature`), alongside the
gradient-difference HVP. `--fd-step` sets the larger base step (default.002;
the second is one quarter); adaptive strong-direction scaling still applies.
This adds a scalar control without differentiating numerically noisy gradient
components. Agreement is not presumed: finite retraction error, truncation,
and objective cancellation can affect it, especially away from stationarity.
