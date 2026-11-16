# Exact generic inputs for a larger approved compute job

This is a compute handoff, not a claim that more memory will settle the
problem. No cluster connection or external job was launched by this
review. The repository checkout already contains every input; copying
the same polynomials into another directory is unnecessary.

Current decision: the entire E=0 subchart is excluded over Q under its
original guard, by `resume_generic_E0_l0_proof.md` and
`resume_generic_E0_main_proof.md`. Both have complete independent
audits. Further decision work should target E!=0; the E0 inputs below
are retained for reproducibility, not as unresolved compute targets.

Use the orchestrator's cluster launch policy and an explicitly configured
core/memory allocation. The commands below are local reproducibility
commands preserving X30's six-core,4GB wrapper. Do not silently increase
local memory or bypass the wrapper. For a cluster execution the
orchestrator must supply its authorized equivalent resource controls.

## Main targets

| Input under `swarm/X30/runs/` | Variables | Bytes | Domain |
|---|---:|---:|---|
|`generic_h.ms`|6|177628|g!=0, all pressure degrees|
|`resume_generic_reduced.ms`|6|196390|gE!=0, pressure degree<=2|
|`resume_generic_E0simple.ms`|5|36729|E=0,g0!=0, no L split|
|`resume_generic_E0minors.ms`|3|171550|E=0,g0L!=0, necessary only|
|`resume_generic_E0lc0.ms`|5|36866|E=0,L=0,g0!=0|

The exact guard definitions and proofs are in `resume_generic_review.md`.
All `.ms` inputs are fully expanded; msolve silently misparses parentheses
in polynomial input, so use these saved files without manual refactoring.
The second line0 means rational characteristic. `solve_local.py` writes
an exact independent copy with the selected finite characteristic.

Example bounded local probe, with a fresh output prefix:

```
PYTHONDONTWRITEBYTECODE=1 SW_TIMEOUT=3600 SW_MEM_GB=4 \
  swarm/sw run X30 swarm/X30/solve_local.py \
  swarm/X30/runs/generic_h.ms --prime 32003 --seconds 3500 \
  --prefix swarm/X30/runs/cluster_generic_h_p32003 \
  > swarm/X30/runs/cluster_generic_h_p32003_driver.txt 2>&1
```

Run one heavy job at a time. Poll its output and do not declare completion
while a process remains live. Prefixes must remain in X30. Repeating at
65521 and0 gives useful solver evidence; it is not a characteristic-zero
certificate. If a rational computation reports a unit ideal, save an
explicit rational ideal-membership certificate or the exact elimination
data needed for a degree-preserving resultant proof.

## Structured alternative

The exact15-by6 matrix `resume_generic_module.json.gz` removes pressure
and the last geometric variable by necessary maximal-minor conditions
in(w,x,y). This matrix is a substantially different formulation from
another six-variable Groebner run. The independent source audit is
`resume_generic_audit.py`.

`resume_generic_determinants.py` is a bounded exporter for6-by6 minors.
Its finite-field batch completed in27.24s; the rational mode remains
untested. It supports `--prime 32003` or
`--prime 0`, and a six-element `--rows` list. Its default rows
0,1,2,5,6,4 have nonzero determinant at three guarded modular points.
It prints intermediate term counts and writes compressed output only
after exact fraction-free divisions pass. `--batch` selects five varied
row groups, including groups omitting the first one or two original
equations. The completed necessary input is
`runs/resume_generic_minors_p32003.ms`(four variables, six equations,
1638185bytes); it contains coefficients already reduced modulo32003.
The five individual compressed determinant files are retained too.
A timeout is not an emptiness result.

For example, under the same resource wrapper:

```
PYTHONDONTWRITEBYTECODE=1 SW_TIMEOUT=600 SW_MEM_GB=4 \
  swarm/sw run X30 swarm/X30/resume_generic_determinants.py \
  --prime 32003 --rows 0,1,2,5,6,4 \
  > swarm/X30/runs/cluster_generic_minor_012564_p32003.txt 2>&1
```

Selected minors plus saturation gE form a necessary three-parameter
problem. A unit ideal excludes that open chart. If it is nonempty,
the points can be extraneous(projective geometry or inconsistent
monomial ratios), and must be checked in the original five affine
equations. The complementary E=0 branch, including L=0, has now been
excluded by the exact proofs named above, so a characteristic-zero
decision of the gE!=0 chart would complete this mode2 chart cover.
