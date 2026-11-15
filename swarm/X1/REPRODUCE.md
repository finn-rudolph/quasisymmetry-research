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

Curvature-zero and higher-degree S5 search outcomes are tracked in
`NOTES.md`; only a status of converged plus the independent Decimal check
counts as a numerical zero. Iteration limits, no-descent exits and failed
interval enclosures are not nonexistence evidence.
