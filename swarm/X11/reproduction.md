# Reproduction and artifact map

Run commands from the repository root. Every Python invocation must use
`swarm/sw run X11`; it selects the environment, affinity and thread limits.
Do not run these examples concurrently. Outputs stay in `swarm/X11/runs/`.
All numbers reported in this lane are numerical CLAIMs unless accompanied
by a complete written proof. Decimal coefficient files are the persistent
inputs; local `.npy` caches are optional.

`reproduce.sh` bundles the already exercised B Hessian control, the near-seed
and new-E mpmath constraint checks, reflection control, and summary tools.
The individual components were run; the convenience bundle itself has not
been re-run as a batch. It can take several minutes per numerical audit.

Representative derivative control:

```sh
MALLOC_ARENA_MAX=2 SW_TIMEOUT=1800 swarm/sw run X11 swarm/X11/unit_chart.py \
  swarm/X11/runs/unit_B_fd_coefficients.txt repro_B \
  --unit-input --check --fd > swarm/X11/runs/repro_B.txt 2>&1
```

Independent 60-digit constraint evaluation and iterative refinement:

```sh
MALLOC_ARENA_MAX=2 SW_TIMEOUT=1800 swarm/sw run X11 swarm/X11/high_precision.py \
  swarm/X11/runs/pin_curve_coefficients.txt repro_pin_mp \
  --dps 60 --refine 8 > swarm/X11/runs/repro_pin_mp.txt 2>&1
```

The final projected stage-11 norm still uses a FLOAT fiber basis. This command
is not a 40-digit stage-11 root verifier or an interval certificate.

For the X5 level-set checkpoint, add `--E-face .004` and use
`runs/face_x5_coefficients.txt` as input. That option independently evaluates
the extra signed beta0*beta_p equation and preserves it during MP refinement;
the JSON records both chart-only and combined constraint norms. The audited
combined error reaches1.98e-49 while the FLOAT projected value is7.972872e-10.

The constrained Hessian control uses `unit_chart.py` with that same input,
`--unit-input --equilibrate --E-face .004 --check --fd --fd-adaptive
--retract-iterations 12 --tol 3e-12`. These are derivatives on the seven-
dimensional level set, not the unrestricted eight-dimensional search.

The retained final X5 input is `runs/face_x5_2_coefficients.txt`; its final
MP audit is `runs/face_x5_final_refined_mp.json` (combined2.87e-48,
FLOAT projected7.9261508e-10). The normal-direction control can be rerun as:

```sh
MALLOC_ARENA_MAX=2 SW_TIMEOUT=900 swarm/sw run X11 swarm/X11/face_normal.py \
  swarm/X11/runs/face_x5_2_coefficients.txt repro_normal \
  > swarm/X11/runs/repro_normal.txt 2>&1
```

This control reports an unresolved normal derivative, not accepted descent.
`final_audit.py` checks saved-artifact syntax, finite coefficients, recorded
endpoint guards/feasibility, dimensions, accepted counts and report links.
It does not certify the mathematical conclusions.

The C cleanup failure can be reproduced with:

```sh
MALLOC_ARENA_MAX=2 SW_TIMEOUT=900 swarm/sw run X11 swarm/X11/unit_chart.py \
  swarm/X11/runs/unit_C_polish4_coefficients.txt repro_C_cleanup \
  --unit-input --equilibrate --minimize-high-norm --repair-high 3 \
  --check --fd --fd-adaptive --tol 5e-11 \
  > swarm/X11/runs/repro_C_cleanup.txt 2>&1
```

This is deliberately a negative control: the coefficients compress and
feasibility improves after repair, but the weak Hessian is not controlled.

The last X5 continuation uses the saved round5 endpoint:

```sh
MALLOC_ARENA_MAX=2 SW_TIMEOUT=3600 swarm/sw run X11 swarm/X11/unit_chart.py \
  swarm/X11/runs/unit_x5_equil5_coefficients.txt repro_x5 \
  --unit-input --equilibrate --predict-correction --polish-strong 4 \
  --polish-rounds 6 --retract-iterations 12 --hold-signs \
  --its 100 --seconds 3000 --tr .09375 --tr-max .1875 --tol 3e-12 \
  > swarm/X11/runs/repro_x5.txt 2>&1
```

Wall-clock checkpoint limits can change the final iteration count. JSONL
records retain every trial, rejection cause and accepted step; `_last.json`
is the authoritative final checkpoint, including any final step absent from
an iteration's pre-step metrics. The trace audit counts accepted steps
directly instead of interpreting the zero-based iteration index as a count.

The first X5 followup was intentionally checkpointed after seven steps to
test the retraction iteration limit. The next test starts from
`runs/unit_x5_equil_coefficients.txt`, adds `--retract-iterations 12`, uses
`--tr .4 --tr-max 1 --seconds 600`, and otherwise keeps the same options.
This distinction matters: the first run did not exhaust its900s time budget.

`phi_chart.py` uses a different, physical symmetric-tensor norm of M19's
compatibility expression. Never compare its numerical residual magnitude
with the original chart norm. Its independent Cartesian control and
normalization proof are described in `phi_method.md`.

`summarize.py` excludes the infeasible original E attempt and separates the
Phi objective. It produces `runs/summary.json`, `runs/lineages.json`,
`lineage_table.md` and `runs/trajectories.png`. `trace_audit.py` produces
`runs/guard_rejections.json`; a trial may violate multiple guards.
`endpoint_table.py` writes selected final chart endpoints to `endpoint_table.md`.

`summarize_phi.py` separately writes `runs/phi_summary.json`,
`phi_lineage_table.md`, and `runs/phi_trajectories.png`. Its fiber-gap plot
mixes explicitly documented elimination-coordinate choices; those gaps are
numerical diagnostics, not physical invariants. Snapshots made during an
active run are checkpoints without terminal status and are refreshed at
completion. The plots have been visually inspected for labels and coverage.

Import dependencies are read-only code in X5, X7, M15, M2 and, for the
independent Cartesian checks, M19. No other lane's code was edited. Exact
assumptions, guard changes and failed starts are retained in `method.md`,
`evidence.md`, `canonical_fiber.md` and chronological `NOTES.md`.
