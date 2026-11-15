# X1 reproduction guide

Run from the repository root, one heavy process at a time. No installations
or network access are needed. All Python must use `swarm/sw run X1`.
Arb certificates require python-flint, which was installed by ORCH during
this lane (X1 did not install it). Logs and exact decimal centers are under
`swarm/X1/runs/`; do not write outside this lane.

## Positive generic-point certificates

Independent general-system residual evaluation:

```
SW_TIMEOUT=900 swarm/sw run X1 swarm/X1/verify_saved_control.py swarm/X1/runs/decimal_N4_K75_pl1_extended.json swarm/X1/runs/decimal_N5_K14_pl1_s41.json > swarm/X1/runs/recheck_positive.txt 2>&1
```

Existence of a real S4 K75 zero (all268 planar /677 general equations):

```
X1_ARB=1 X1_ARB_POINT=1 SW_TIMEOUT=3600 swarm/sw run X1 swarm/X1/certify_control.py swarm/X1/runs/decimal_N4_K75_pl1_extended.json 320 1e-150 > swarm/X1/runs/recheck_certificate_K75.txt 2>&1
```

Existence of a real S5 K14 zero (all28 planar /77 general equations):

```
X1_ARB=1 X1_ARB_POINT=1 X1_CERT_FIX=j1 SW_TIMEOUT=900 swarm/sw run X1 swarm/X1/certify_control.py swarm/X1/runs/decimal_N5_K14_pl1_s41.json 240 1e-60 > swarm/X1/runs/recheck_certificate_N5_K14.txt 2>&1
```

The written contraction argument is in `interval_certificate.md`, and the
general-system embedding in `planar_embedding.md`. These certify retained
finite jets, not an analytic equilibrium or a global torus.

The later S5K15 control includes Phi6 throughdegree3 and all92 general
equations. Its source is `runs/decimal_N5_K15_pl1_s43.json`; reproduce with

```
X1_ARB=1 X1_ARB_POINT=1 X1_CERT_FIX='' SW_TIMEOUT=600 swarm/sw run X1 swarm/X1/certify_control.py swarm/X1/runs/decimal_N5_K15_pl1_s43.json 260 1e-80 > swarm/X1/runs/recheck_certificate_N5_K15.txt 2>&1
```

The independent general check and entire-box rank-two check are
`runs/verify_phi6_K15.txt` and `runs/rank_two_N5_K15.txt`.

## Exclusions and exact structure

`certify_all_order4_failure.py` verifies the strongest neighborhood exclusion;
`all_order4_exclusion.md` proves the reduction and the cofactor residual bound.
Its existing JSON records exact binary directed endpoints. Earlier, narrower
certificates are `certify_phi6_failure.py` and `certify_phi6_neighborhood.py`.

The exact modular tests `test_port.py mod`, `check_cart_mod.py`,
`check_order4_affinity.py`, and `check_order4_gauges.py` check the arithmetic,
independent Cartesian reconstruction, fourth-order affinity and local gauges.
Their saved logs identify the cases and primes. `arithmetic.md` explains
why floating arrays used as finite-field carriers remain exact.

`rank_two_control.md` and `control_nondegeneracy.md` give the hypotheses
and proofs for the invariant-rank and nonsymmetry checks. For the S5 box:

```
SW_TIMEOUT=300 swarm/sw run X1 swarm/X1/check_saved_rank_two.py swarm/X1/runs/decimal_N5_K14_pl1_s41.json swarm/X1/runs/certificate_control_N5_K14.json > swarm/X1/runs/recheck_rank_two_N5_K14.txt 2>&1
```

## Curvature-zero K75 certificate

The saved source is `runs/decimal_N4_K75_pl1_infl_extended.json`. Its
independent general check is `runs/verify_inflection_K75.txt` (all666 rows).
Reproduce the certificate with

```
X1_ARB=1 X1_ARB_POINT=1 X1_CERT_FIX='' X1_INFL_OPERATOR=1 X1_JAC_CHUNK=64 SW_TIMEOUT=2400 swarm/sw run X1 swarm/X1/certify_control.py swarm/X1/runs/decimal_N4_K75_pl1_infl_extended.json 320 1e-120 > swarm/X1/runs/recheck_certificate_K75_infl.txt 2>&1
```

`inflection_cache.md` proves the Laurent reconstruction used here. All
nonidentity Phi and point rows are retained. The box keeps sig2,nu0,j1,P1
nonzero and has invariant coefficientH0 excluding zero
(`runs/rank_two_K75_infl.txt`). This is separate local data from the generic
control, not two pieces certified to lie on one common axis.

Higher-degree S5 search outcomes are tracked in
`NOTES.md`; only a status of converged plus the independent Decimal check
counts as a numerical zero. Iteration limits, no-descent exits and failed
interval enclosures are not nonexistence evidence.

## Projected S5 search checks

The residual-dependent derivative formula is derived in
`separable_search.md`; its actual tower directional test is recorded in
`runs/check_projected_tower.json`. The constrained linear model is proved
in `projected_trust.md` and tested by `check_projected_trust.py`. The same
file proves that dropping the normal derivative term preserves the exact
objective gradient after affine refitting. A nonzero-residual algebra
test is `runs/check_projected_gradient_identity.txt`.

`solve_projected_trust.py` accepts `X1_PROJECTED_MODEL=full` (default) or
`gradient`. Both recompute the actual affine fit at every trial and use
the ratio of actual to predicted reduction. `X1_WEIGHT_SOURCE` fixes a
shared anchor for comparisons; restarting without it changes the weights.
`X1_TRUST_OUTPUT` selects a distinct checkpoint path, and an inherited
checkpoint radius is used unless `X1_PROJECTED_RADIUS` is supplied.
`near_root_needs_refinement` is not a certified zero.

The optional mixed-operator acceleration has its proof in
`mixed_operator.md`; its modular and actual tower tests must pass before
setting `X1_MIXED_OPERATOR=1`. This flag affects only the `full` model.

The lower-order coordinate transformation is proved in `order2_gauge.md`.
`check_order2_gauge.py` tests exact map/Phi covariance at both primes;
passing a saved K15 source as its argument tests zero preservation at260
digits. `normalize_saved_order2.py SOURCE OUTPUT` transforms a nonzero
checkpoint without relabelling it as a zero. `X1_ORDER2_FIXED=1` then
asserts and fixes all four local coordinate conditions in the trust solver.
It must receive an already normalized source and matching weight anchor.

After all physical trust runs have ended, `audit_projected_runs.py`
recomputes their residuals at260 digits and checks their logs, physical
guards and coordinate conditions. `audit_artifacts.py` checks JSON
integrity, report links and the three primary certificate records. These
audits do not replace the existence proofs or turn failed searches into
obstructions.
