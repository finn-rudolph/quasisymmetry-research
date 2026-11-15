# Reproducing X28

Run from the repository root. Every Python command must go through `swarm/sw run X28`; set `PYTHONDONTWRITEBYTECODE=1` to keep imported modules from writing caches into other lanes. The commands below write only X28 data. No package installation or network is needed.

## Short exact identities and complete formal controls

```
PYTHONDONTWRITEBYTECODE=1 swarm/sw run X28 swarm/X28/audit_kernel.py
PYTHONDONTWRITEBYTECODE=1 swarm/sw run X28 swarm/X28/pressure_checks.py
PYTHONDONTWRITEBYTECODE=1 swarm/sw run X28 swarm/X28/vacuum_constant_control.py
PYTHONDONTWRITEBYTECODE=1 swarm/sw run X28 swarm/X28/pressure_control.py
PYTHONDONTWRITEBYTECODE=1 swarm/sw run X28 swarm/X28/vacuum_near_circle.py
```

The corresponding `runs/*.txt` files contain the completed outputs. These use exact SymPy polynomial/rational identities, not floating-point tolerances. The written all-n proofs, rather than the finite check n2..8, justify arbitrary levels.

## Fixed regular slice and its independent audit

Run the sequence in `circular_theorem.md` Section5, then

```
PYTHONDONTWRITEBYTECODE=1 swarm/sw run X28 swarm/X28/audit_circular_certificate.py
```

Use the exact parameters `-1 1/4 1/8` in the generator. Its generated caches have fixed filenames; other parameter values must use separate paths or the parametric generator. The final scripts verify rational branch identities, irreducibility, determinant certificates, exceptional denominators, the four-real-root count, and the full implicit-function Jacobian. JSON/text certificates are tracked; pickles are regenerable caches.

## Symbolic eta=-1 equations and exceptional strata

The exact parameter generator takes a few minutes for epsilon degree2:

```
PYTHONDONTWRITEBYTECODE=1 SW_TIMEOUT=300 swarm/sw run X28 swarm/X28/circular_parametric.py nuP 1 4 > swarm/X28/runs/circular_parametric_nuP_e1.txt 2>&1
PYTHONDONTWRITEBYTECODE=1 SW_TIMEOUT=300 swarm/sw run X28 swarm/X28/circular_parametric.py nuP 2 4 > swarm/X28/runs/circular_parametric_nuP_e2.txt 2>&1
```

Each completed order exports JSON and a pickle cache. These are sufficient input for the elimination, obstruction, exceptional-stratum, and audit scripts; their exact names and commands are recorded in `circular_parametric.md`, `circular_exceptional.md`, and `audit_z0.md`. The generic pipeline is

```
PYTHONDONTWRITEBYTECODE=1 SW_TIMEOUT=300 swarm/sw run X28 swarm/X28/circular_parametric_eliminate.py
PYTHONDONTWRITEBYTECODE=1 SW_TIMEOUT=300 swarm/sw run X28 swarm/X28/circular_parametric_obstruction.py
```

The normalization and pressure pseudo-remainder scripts export exact-Q Singular inputs. Their successful generation is not an ideal-emptiness certificate. The bounded exact-Q solve attempts and their outcomes are recorded separately in `runs/*_Q_status.txt` and `NOTES.md`; an empty output at timeout proves nothing about the zero set.

## Evidence discipline

`circular_rational_seed*.py` and `circular_projection_audit.py` are failed/limited numerical experiments retained for provenance. They support no lemma and are unnecessary for reproducing the exact results. No script here produces a nonsymmetric equilibrium satisfying the full search acceptance tests. The vacuum helix and pressure circle are finite formal controls with Euclidean symmetry.
