# X14 reproduction

Run from the repository root; every Python command uses `swarm/sw run X14`.
All outputs below stay in X14. No packages or network are required.

## Validated K16 control

```
SW_TIMEOUT=300 swarm/sw run X14 swarm/X1/verify_saved_control.py swarm/X14/runs/decimal_N5_K16_pl1_s103.json > swarm/X14/runs/recheck_general_K16.txt 2>&1
X1_ARB=1 X1_ARB_POINT=1 X1_CERT_FIX='' SW_TIMEOUT=600 swarm/sw run X14 swarm/X14/certify_control.py swarm/X14/runs/decimal_N5_K16_pl1_s103.json 200 1e-45 > swarm/X14/runs/recheck_certificate_K16.txt 2>&1
SW_TIMEOUT=300 swarm/sw run X14 swarm/X1/check_saved_rank_two.py swarm/X14/runs/decimal_N5_K16_pl1_s103.json swarm/X14/runs/certificate_control_N5_K16.json > swarm/X14/runs/recheck_rank_two_K16.txt 2>&1
```

The reused X1 verification scripts only print to stdout. The certificate
is an X14-local copy with its output path changed. Proof: certificates.md,
with read-only references to the X1 contraction and planar embedding proofs.

## Validated K17 control

```
SW_TIMEOUT=300 swarm/sw run X14 swarm/X1/verify_saved_control.py swarm/X14/runs/decimal_N5_K17_pl1_s2017.json > swarm/X14/runs/recheck_general_K17.txt 2>&1
X1_ARB=1 X1_ARB_POINT=1 X1_CERT_FIX='' SW_TIMEOUT=600 swarm/sw run X14 swarm/X14/certify_control.py swarm/X14/runs/decimal_N5_K17_pl1_s2017.json 220 1e-55 > swarm/X14/runs/recheck_certificate_K17.txt 2>&1
SW_TIMEOUT=300 swarm/sw run X14 swarm/X1/check_saved_rank_two.py swarm/X14/runs/decimal_N5_K17_pl1_s2017.json swarm/X14/runs/certificate_control_N5_K17.json > swarm/X14/runs/recheck_rank_two_K17.txt 2>&1
SW_TIMEOUT=300 swarm/sw run X14 swarm/X14/audit_cert_units.py > swarm/X14/runs/certificate_unit_bounds.txt 2>&1
```

The original K17 independent general check used 300 digits and is recorded
in `runs/chain_scaled_index.json`; the standalone recheck above uses at
least 260 digits. Both evaluate all 122 general rows.

## Exact structural checks

```
SW_TIMEOUT=300 swarm/sw run X14 swarm/X14/check_radial_gauge.py > swarm/X14/runs/radial_gauge.txt 2>&1
SW_TIMEOUT=300 swarm/sw run X14 swarm/X14/check_scale.py > swarm/X14/runs/check_scale.txt 2>&1
SW_TIMEOUT=300 swarm/sw run X14 swarm/X14/check_inactive_columns.py > swarm/X14/runs/check_inactive_columns.txt 2>&1
SW_TIMEOUT=300 swarm/sw run X14 swarm/X14/check_axis_shift.py > swarm/X14/runs/check_axis_shift.txt 2>&1
SW_TIMEOUT=300 swarm/sw run X14 swarm/X14/selfsimilar_exact.py > swarm/X14/runs/selfsimilar_exact.txt 2>&1
SW_TIMEOUT=300 swarm/sw run X14 swarm/X14/selfsimilar_eliminate.py > swarm/X14/runs/selfsimilar_eliminate.txt 2>&1
SW_TIMEOUT=300 swarm/sw run X14 swarm/X14/check_selfsimilar.py > swarm/X14/runs/check_selfsimilar.txt 2>&1
SW_TIMEOUT=300 swarm/sw run X14 swarm/X14/euler_g2.py > swarm/X14/runs/euler_g2.txt 2>&1
SW_TIMEOUT=300 swarm/sw run X14 swarm/X14/circular_leading.py > swarm/X14/runs/circular_leading.txt 2>&1
SW_TIMEOUT=300 swarm/sw run X14 swarm/X14/audit_circle_proof.py > swarm/X14/runs/audit_circle_proof.txt 2>&1
SW_TIMEOUT=300 swarm/sw run X14 swarm/X14/reduced_chart.py > swarm/X14/runs/reduced_chart.txt 2>&1
X14_NORMALIZED_CHART=1 SW_TIMEOUT=300 swarm/sw run X14 swarm/X14/reduced_chart.py > swarm/X14/runs/reduced_chart_normalized.txt 2>&1
```

`circular_profile_obstruction.md` proves the reciprocal-speed/circular-axis
interval obstruction with arbitrary order-two data. Its proof does not
rely on the timed-out full arctangent Phi4 expansion. The simple
`selfsimilar_obstruction.md` is a special case. Both require a fixed
axis profile on an interval; neither excludes general finite K30 jets.

`reduced_chart.md` states the exact affine elimination equivalence on one
open chart and identifies the unproved step: nonlinear compatibility and
rank-drop charts. Its 99 equations are not asserted independent.

`prolongation_singularity.md` proves the exact necessary singular-K25
condition for a K26 or K30 zero. Its axis-shift check evaluates the
coefficient identity over two primes, independently constructing towers
at K and K+1. These checks support implementation fidelity; the written
proof, rather than sampled ranks, establishes the theorem.

## Numerical continuation and negative runs

`solve_decimal.py` is an X14-local copy of X1's numerical solver with the
five-gauge option added. `normalize_saved.py` combines the proved local
time gauges with `radial_gauge.py`. `continue_chain.py` advances by one
Taylor degree only after both its numerical target and a separate
300-digit general check pass. Its index and individual logs record
status exactly; iteration limits and no-descent exits are not obstructions.

The fresh K16 run seed101 ended without a zero. The later path starts
from X1's certified negative-P1 K14 control and changes its pressure sign
during continuation. It is not a pressure-sign-constrained search. The
radial gauge and different numerical seed path were changed together;
no controlled experiment attributes success to either one alone.

Every positive statement is about finite jets, not a field, periodic
closed axis, or compact nested tori. Final endpoint and evidence levels
are recorded in result.md when the lane is complete.

`check_scale.py` verifies the local physical similarity used to normalize
sigma1. Its written proof is `scale_normalization.md`; it is distinct
from the five coordinate gauges. `chain_scaled_index.json` preserves
the next segment, with separate seeds/logs from `chain_index.json`.
Only independently checked converged stages are passed to a higher K.

Final saved-point and artifact audits:

```
SW_TIMEOUT=300 swarm/sw run X14 swarm/X14/audit_endpoints.py > swarm/X14/runs/audit_endpoints.txt 2>&1
SW_TIMEOUT=300 swarm/sw run X14 swarm/X14/audit_artifacts.py > swarm/X14/runs/audit_artifacts.txt 2>&1
```
