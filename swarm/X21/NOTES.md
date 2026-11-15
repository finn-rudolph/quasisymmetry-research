# X21 working notes

Status: active independent second audit of round 4 (X15–X20), started 2026-11-15.

## Scope and protocol

Read README, SEARCH_INSTRUCTIONS, MISSION in that order. Only X21 files are writable; all Python uses `swarm/sw run X21`; no network or installation. Root alone syncs and runs heavy computations (4 GB maximum). No result is accepted just because the first referee accepted it.

## Current round

- Root: independently assemble Cartesian vacuum and MHS stage equations, then compute exact ranks at a prime not used in the original certificates. Seed generation may be reused, equation assembly may not.
- Sub-referee vacuum_proofs: X15, X17 and X16 Theorems 5/9; writes `vacuum_proofs_audit.md`.
- Sub-referee mhs_proofs: X18 and X20; writes `mhs_proofs_audit.md`.
- Sub-referee rotation_proofs: X19; writes `rotation_proofs_audit.md`.
- Heavy computation has not started. Next: inspect seed interfaces and equation conventions, write independent assembly, first validate residuals and low-order directional derivatives, then ranks.

## Evidence policy

Ranks computed modulo a new prime give exact rational lower bounds when the seed is rational and denominators reduce. Geometric dimension bounds supply the corresponding upper bounds; a modular rank alone is not a rational upper bound. The quadratic-extension resonance seed needs explicit treatment of its algebraic parameter. All audit conclusions will identify any dependence on existing exact certificates.
