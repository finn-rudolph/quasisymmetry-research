# X21 working notes

Status: active independent second audit of round 4 (X15–X20), started 2026-11-15.

## Scope and protocol

Read README, SEARCH_INSTRUCTIONS, MISSION in that order. Only X21 files are writable; all Python uses `swarm/sw run X21`; no network or installation. Root alone syncs and runs heavy computations (4 GB maximum). No result is accepted just because the first referee accepted it.

## Current round

- Root: independently assemble Cartesian vacuum and MHS stage equations, then compute exact ranks at a prime not used in the original certificates. Seed generation may be reused, equation assembly may not.
- Sub-referee vacuum_proofs: X15, X17 and X16 Theorems 5/9; writes `vacuum_proofs_audit.md`.
- Sub-referee mhs_proofs: X18 and X20; writes `mhs_proofs_audit.md`.
- Sub-referee rotation_proofs: X19; writes `rotation_proofs_audit.md`.
- `independent_ranks.py` now assembles both systems from scratch, with a new monomial order, its own harmonic recursion and forward differentiation. MHS rows are polynomial-cleared by the unit F. Stage-4 smoke checks at the new prime 40009 pass (vacuum rank 56, MHS rank 66); `runs/smoke.{txt,json}`.
- Three reviews so far find the central geometry sound. Vacuum reviewer flagged overbroad report wording about homogeneous branches and transverse first variations; details pending in its audit. No central theorem error found so far.
- Rotation reviewer independently recomputed the 25 exact pencil minors and a Hilbert check at new prime 100019; passes, `runs/rotation_pencil_check.*` and `runs/rotation_pencil_singular.txt`.
- Next computation: the requested stage-9/10 regular ranks, Gaussian mixed/pure ranks, and stage-11 algebraic resonance ranks. These are exact finite-field checks, not numerical estimates; characteristic-zero upper bounds will be audited separately.

## First notable computational result

- Independent assembly at NEW prime 40009 reproduces all three X15 regular seeds at stages 9/10: 553/736, all three X18 types (rotation, nonzero-pitch screw, flux-scaled translation): 673/901, and X17 Gaussian stage 10: J=735, J+mixed=749, J+mixed+pure=750 (pure alone 736). Seed/mode residuals and direct quadratic evaluation pass. Nonzero minors with explicit rows/columns and hashes are in `runs/primary_ranks.json`.
- The primary batch stopped deliberately at the resonance seed because 11 is a nonsquare modulo 40009; no rank was attempted for that seed. This is a prime-selection failure, not a failed theorem. `runs/prime_selection.txt` identifies 40031 as a new split prime. Resonance is now running separately, output `runs/resonance_ranks.txt`.

## Evidence policy

Ranks computed modulo a new prime give exact rational lower bounds when the seed is rational and denominators reduce. Geometric dimension bounds supply the corresponding upper bounds; a modular rank alone is not a rational upper bound. The quadratic-extension resonance seed needs explicit treatment of its algebraic parameter. All audit conclusions will identify any dependence on existing exact certificates.
