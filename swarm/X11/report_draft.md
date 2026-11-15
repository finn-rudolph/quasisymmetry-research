# X11 report draft — lane still active

This is a consolidation draft, not `result.md`. X5 continuation is active;
its final endpoint, final audits and terminal status must be incorporated
before the lane is declared finished. All numerical items below are CLAIMs.

The search has not verified a stage-11 zero on U, and has not certified an
inactive-guard stationary positive minimum. Several trajectories approach
chosen rank or magnetic guards. Other trajectories remain interior and
nonstationary or reach numerical conditioning limits. These observations
do not prove that every descending path approaches a geometric boundary.
No stage-12 extension has been attempted without a verified stage-11 zero.

## Scope and evidence

The main objective is X5's physically normalized stage-11 affine-fiber
residual, at b0=|B0|²=1 and fixed chart radius parameter rho=.3. Most runs
use the equivalent |u0|=1/free-positive-e_s gauge. Stage10 is corrected and
the high affine fiber is reoptimized after each trial. The trust model uses
the exact reduced-Hessian formula, evaluated in float64; its weakest
directions can lose numerical accuracy. Full logs include actual constraint
errors, rejected trials, finite rank diagnostics, magnetic Killing singular
values, normalized C/e_s, and finite-jet growth proxies.

`unit_gauge.md` contains complete proofs of the physical similarity/gauge
equivalence, the exact rank-cross formula E=|beta beta_p|/|u0|², reflection
between nonzero e_s sign sectors, and the lower bound on non-flux strain
from nonzero e_s. `canonical_fiber.md` proves exact affine reference
invariance and orthogonal minimum-high-norm projection. `phi_method.md`
gives the physical Phi normalization, affinity argument, and algebraic
invariance of the tested inverse/basis changes, with their hypotheses.
These are calculus/algebra results, not new existence or no-go theorems.

## Completed numerical paths

| Path | Final chart residual | Main conclusion |
|---|---:|---|
| B, fixed E=.004, weaker magnetic guard |3.28675e-9|K4=.000300640 near the chosen.0003 floor; no minimum|
| Near exact seed |6.18785e-13|E=.00303001 near the chosen.003 floor; not a40-digit zero|
| Fresh E |5.58174e-10|K4=.001000194 near.001; conditioning also close to its guard|
| Fresh D, original chart path |8.47950e-9|Initial magnetic-ratio guard escaped under sensitivity test; later fiber-gap/trust-radius stall|
| M2 |1.10063e-8|Interior, nonstationary; weak Hessian not controlled|
| C |6.34951e-6|Interior, nonstationary; feasibility and weak-derivative precision limit|
| D after Phi, chart restart |3.97694e-9|Two tiny accepted steps; fiber gap4.057 and relative gradient37.4|
| X5, free E |4.48583e-9|E=.00307177 near.003; explicit rejected lower-E trials; K4=.02065|
| X5, fixed E=.004 |7.92614e-10 (checkpoint)|Tangential descent improves the free-E endpoint; precision controls remain active|

The full endpoint diagnostics and finite sequences are generated in
`endpoint_table.md`, `lineage_table.md`, `runs/lineages.json` and
`runs/trajectories.png`. Lines connect saved points; they do not certify a
continuous path in U. In particular C's signed beta*beta_p changes sign
between accepted endpoints. Later X5/Phi runs retain both beta and
beta*beta_p signs at endpoints, still without a continuous-path certificate.

The near-seed60-digit audit lowers stage10 error to7.60e-47 while the
FLOAT-fiber projected stage11 value remains6.1878568e-13. Other MP audits
are tabulated in `evidence.md`; they are not interval certificates or
40-digit stage11 roots. Full stage11 residual can increase when correcting
stage10 without reoptimizing the saved high representative.

Positive AD Hessians occur on both C and X5 at nonstationary checkpoints.
Substantial later descent, nonzero relative gradients, and large Newton
steps prevent interpreting them as positive minima. At C the Newton norm
was13.6--15.9 on a positive-Hessian segment. Weak finite-difference controls
fail at later C, M2 and X5 checkpoints. These failures are reported, not
treated as proof of a negative eigenvalue or numerical stationarity.

The X5 fixed-E control is substantive: its first14 steps reduce4.54105e-9
to7.97280e-10 while retaining E=.004. The independent60-digit audit, now
including the fixed-E equation, reaches combined error1.98e-49 with FLOAT
projected stage11 value7.972872e-10 (8.6e-6 relative change). Later gains
are smaller and require precision controls. Even a stationary positive
minimum on this seven-dimensional level set would not establish a minimum
of the unrestricted eight-dimensional problem. The normal-E direction
must be checked separately. Its audit and final stopping reason are pending.

## Alternative norm and negative controls

The M19 Phi experiment uses a distinct, physically normalized symmetric-
tensor norm. It accepts20 steps in total, .0178767->.001104857, with
E=.165579,G=.427086,K4=.000686161,e_s=.141708 and stage10 error1.37e-12.
Its Hessian is indefinite and relative gradient15.98. Seven trials hit the
fiber-gap guard; the last accepted step has radius1.25e-4 after7 trials.
The separate ledger/plot are `phi_lineage_table.md` and
`runs/phi_trajectories.png`. At the final Phi low jet, the original chart
norm is3.98550e-9 before the two tiny chart-restart steps.

Weighted high reset worsens C's coefficient norm and feasibility.
Orthogonal cleanup compresses its high coefficients but fails feasibility;
three fixed-low repairs restore feasibility without controlling weak
derivatives. QR orthonormalization at Phi lowers the fiber gap below its
guard and fails derivative controls. Block scaling removes an exact
null-basis dependence of individual column normalization, but does not
improve D's gap or weak derivatives. None of these failed variants is
included as an accepted trajectory. Details and logs are linked in
`evidence.md`, `canonical_fiber.md` and `phi_method.md`.

## Limits and remaining work

K4 is a finite linear Killing diagnostic, not nonlinear distance to a
symmetric germ. Its ratio can fall because its largest singular value
grows; D's guard sensitivity demonstrates why the absolute smallest value
also matters. Finite coefficient growth is not an analytic convergence
radius, and high growth depends on the chosen high representative.
Conditioning gaps depend on elimination coordinates and floating point;
reaching their guard is not an exact rank-loss theorem.

The search restricts positive e_s with a fixed floor. Reflection covers
negative nonzero e_s, but e_s=0 is outside that chart search. Generic
chart/Cartesian comparisons are used only at C0!=0. All expected ranks
are checked numerically, not proved globally from hardcoded values.
Nothing here constructs compact nested tori or resolves global existence.

PENDING: finish X5, perform any warranted final precision check, refresh
the artifacts, state the exact stopping reason and remaining open question,
confirm all jobs ended, then replace this draft by `result.md` and sync.
Reproduction commands and dependencies are in `reproduction.md`;
`NOTES.md` records the decisions, failed starts and current live job.
