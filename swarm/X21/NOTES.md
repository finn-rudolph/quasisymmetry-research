# X21 working notes

Status: FINISHED, 2026-11-15. See `result.md` and `audit.md`; all runs ended.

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

## Completed principal audit checks

- Resonance run completed: new p40031, k=14676 satisfies 11k²=1; independent ranks 953/973/974, pure954, TN47. All residual/mode/quadratic checks pass (`runs/resonance_ranks.*`).
- Extended independent run completed at p40009: all X15 regular stage11 ranks954; all FOUR X18 regular seeds stages9/10/11 ranks673/901/1174; both X20 exceptions stage9 rank672 and stage10 ranks900/916/917. MHS mixed Hessians were obtained by exact polynomial interpolation of the fresh first derivative, not imported second-order AD (`runs/extended_ranks.*`).
- All three written proof reviews completed: `vacuum_proofs_audit.md`, `mhs_proofs_audit.md`, `rotation_proofs_audit.md`. Central statements ACCEPTED under source hypotheses. The condensed report needs scope corrections: transverse first variations; three finite-stage bad directions versus two for spatially analytic parameter families; homothety character and degree-zero homogeneity.
- Independent X20 20x20 invariant prolongation over Q(h) completed, rank19 and full factorized minor reproduced (`mhs_invariant_recheck.py`, `runs/mhs_invariant_recheck.*`).
- Final checks planned/running: derivative interpolation check, fresh original-k1 rotational Cartesian quotient ranks, and independent exact sparse check of X15's saved tail polynomial data. No long-lived process from the principal/extended runs remains.

## Final completed checks and verdict

- `auxiliary_checks.py` exited successfully. Stage10 MHS row-value interpolation matches the independently generated first derivative. Original k=1 vacuum seed at new p40009: J951, mixed-union974, mixed-plus-six-pure980; stacked mixed quotient rank20/common kernel27; generic/log/P2/zero-strain directional increments20/19/19/18 and pure raises each by one. Files `runs/auxiliary_checks.txt`, `runs/original_rotation_ranks.json`, `runs/derivative_check.json`.
- `tail_data_audit.py` independently checks X15's saved polynomial DATA with own Fraction convolution/differentiation. All amplitude stage10 identities hold exactly, Phi7[y6z]=-20160*t, symmetry coefficient=-9, guards -2/-24. `runs/tail_data_audit.*`.
- Combined statement-by-statement verdict and characteristic-zero rank reasoning are in `audit.md`. Main theorem proofs ACCEPTED; report wording ERROR for unqualified all-first-variation and homothety assertions; GAP in report's unqualified reduction to only two rotational directions. Precise counterexamples/fixes are given. These do not invalidate source theorems.
- Every computation has exited. No ongoing Python/Singular process belongs to X21. No substantive theorem counterexample or nonsymmetric candidate found. Next action: write final result, final sync, stop.

Final inventory passed: 27 principal stage/seed records, 21 regular records,
37 principal nonzero minors, all auxiliary checks, and every artifact below
2 MB. `result.md` is the final handoff. No continuation work is required.
X22's newer announcements are explicitly outside this audit snapshot.

## Evidence policy

Ranks computed modulo a new prime give exact rational lower bounds when the seed is rational and denominators reduce. Geometric dimension bounds supply the corresponding upper bounds; a modular rank alone is not a rational upper bound. The quadratic-extension resonance seed needs explicit treatment of its algebraic parameter. All audit conclusions will identify any dependence on existing exact certificates.
