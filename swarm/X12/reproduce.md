# Minimal reproduction and artifact map

Run from the repository root. All Python must use swarm/sw run X12; all
writes and logs below stay in X12. No package installation or network is
needed. python-flint is already present. Keep one heavy process at a time.

## Validated local nonextension

    SW_TIMEOUT=900 swarm/sw run X12 swarm/X12/extension_certificate.py > swarm/X12/runs/extension_certificate_recheck.txt 2>&1

Expected: CERTIFICATE PASSED. The radius1e-3 weighted Neumann test proves
raw maximum level10 residual>.33008 for arbitrary new186 coefficients.
The radius1e-2 attempt is inconclusive. Algebraic proof and precise box
hypotheses: extension_certificate.md; inequalities/indices: the JSON with
the same script stem. The square minor is chosen numerically, then checked
by outward Arb; numerical pivoting itself is not proof.

## Independent high-precision formulations

    MALLOC_ARENA_MAX=2 X12_DPS=80 SW_TIMEOUT=1200 swarm/sw run X12 swarm/X12/check_projection.py swarm/X12/runs/hp_predict.json > swarm/X12/runs/check_projection_recheck.txt 2>&1

Expected: PASS, comparing value/gradient/Hessian of all235 equations with
the equivalent28 explicit conditions, and checking reconstruction of the
new coefficients. Theory: compatibility.md (credits M18's identification
of Phi), highprec.md. This is an arithmetic/derivative check, not an
existence certificate for a stationary point or root.

    MALLOC_ARENA_MAX=2 X12_DPS=80 X12_EXPLICIT=1 SW_TIMEOUT=1200 swarm/sw run X12 swarm/X12/check_highprec.py swarm/X12/runs/hp_predict.json 1e-7 hp_explicit_hessian_recheck > swarm/X12/runs/hp_explicit_hessian_recheck.txt 2>&1

Expected: PASS for a finite-difference Hessian-vector check. Earlier full
formulation audit: runs/check_highprec_retry.txt. Optional Gauss-Newton
trial model has its independent residual-Jacobian check in
check_residual_derivative.py and runs/check_residual_derivative.txt.

## Continuation

    MALLOC_ARENA_MAX=2 X12_DPS=80 X12_EXPLICIT=1 SW_TIMEOUT=3600 swarm/sw run X12 swarm/X12/highprec.py swarm/X12/runs/hp_predict.json new_exact_round 12 .0015 > swarm/X12/runs/new_exact_round.txt 2>&1

Default trial steps use the exact9-coordinate chart Hessian. X12_STEP=gn
changes only the trial model to Gauss-Newton; it still computes/reports
the exact Hessian. X12_DPS defaults to120 and must be at least80. The
fourth script argument is initial trust radius. HP-source guard thresholds
are preserved on resume. Source artifacts store full780 coefficient vectors;
explicit28 checkpoints reconstruct the level10 coefficients before saving.

The graph corrector takes midpoints. Tiny constraint residuals do not imply
an interval Newton existence theorem was applied. A budget or small trust
radius does not prove stationarity. Positive pointwise LDL pivots likewise
are insufficient without stationarity and neighborhood control.

## Other evidence

- hessian.md/newton.py: exact affine-envelope calculus, all rows.
- manifold.md/manifold.py: stage9-constrained float implementation and fixed-K experiments.
- audit_fixed.py and runs/audit_fixed.json: the fixed-K positive minimum
  descends when K is released, so it is not a minimum of the requested problem.
- scaling.md: objective and U-guard invariance under spatial dilation.
- search_evidence.md: starts, endpoints, failed/resource-limited attempts.
- summarize.py: independent FLOAT64 raw residual/metric cross-check on saved
  endpoints; this does not replace the Arb evaluations.
- NOTES.md: current run/status and chronological reasoning.

## Strongest original-center and optimized-center certificates

    X12_CENTERED=1 SW_TIMEOUT=900 swarm/sw run X12 swarm/X12/row_certificate.py swarm/X3/runs/certcenter_decimal.json row_certificate_centered > swarm/X12/runs/row_certificate_centered.txt 2>&1

Expected: radius.01 passes with raw residual>3.276; .02 is inconclusive.
This supersedes the earlier Neumann box in size, with an independent proof.

    MALLOC_ARENA_MAX=2 X12_DPS=120 SW_TIMEOUT=1800 swarm/sw run X12 swarm/X12/validate_best.py swarm/X12/runs/hp_guard.json optimized_certificate > swarm/X12/runs/optimized_certificate.txt 2>&1
    bash swarm/X12/certificate_queue.sh

The first command validates a normalized stage9 zero, U and nonsymmetry.
The serial queue certifies its positive minimum over the new coefficients
with the lower jet FIXED and the uniform neighboring-box obstruction, then
reruns the original-center bound. Neither establishes a minimum over Z9.
All successful proof artifacts, scope and constants are described in
optimized_certificate.md and extension_certificate.md.
