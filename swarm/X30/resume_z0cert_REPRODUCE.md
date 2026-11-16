# Z0 certificate: minimal replay and file index

**Exact Q exclusion proved and independently audited, 43.46 seconds.**
Scope: the generic Z=0 chart with its original
`x*y*(y-1)*G1*G2*G3!=0` guard, inherited circular-base, stellarator-symmetric,
mode-2, particular-beta formal hypotheses. See `resume_z0cert_proof.md`.

From the repository root:

    PYTHONDONTWRITEBYTECODE=1 SW_TIMEOUT=90 SW_MEM_GB=4 swarm/sw run X30 swarm/X30/resume_z0cert_audit.py > swarm/X30/runs/resume_z0cert_audit.txt 2>&1

Expected final line: `EXACT_Q_Z0_CERTIFICATE_PASS`. The JSON evidence is
`runs/resume_z0cert_audit.json.gz`, with `verified: true`. The independent
audit requires no polynomial solver, approximate rank, network, regeneration
of a large rational resultant, or ignored `.pkl` cache.

Proof dependencies, all inside X30:

- `scope_z0.md`, `scope_z0_audit.py`, `runs/scope_z0_system.json`: exact original
  chart and its existing guard.
- `resume_z0_source_audit.py`, `runs/cert_z0_minor_{012,013,014,023,015,123}.json.gz`:
  exact signed source minors, normalized pressure resultants, and all removed
  original-guard factors. The final auditor reruns this independent source check.
- `runs/resume_z0cert_scaled_<triple>.json.gz`: invertible a=x*(y-1)/y
  transformations, verified by a distinct homogeneous Horner reconstruction.
- `runs/resume_z0cert_shift0_*`, `shift0_center1d2_*`,
  `shift1_center1d3_*`, `shift3_*`, `shiftm2_*`: shifted and centered polynomial
  data, exact dual weight bounds, final `*_factor.json` metadata and the
  explicitly named `*_factor_step*_r*.json.gz` transition matrices. Final
  certificate metadata have `initial: null`; checkpoint caches are not inputs.
- Original modular projection files `cert_z0_modx_resultant_012_<triple>_p32003.json`
  and `resume_z0cert_projection_012_123_p32003.json.gz`: complete polynomial
  identities independently rechecked on 19,326 exact determinant evaluations,
  using raw degree bounds.
- The final audit checks the quotient's modular Bezout identity and exact
  rational boundary Bezout identities: at y=3 the common root forces G3=0;
  at y=-2 there is no common root.

The superseded five-resultant msolve unit claim is explicitly refuted in
`resume_z0cert_witness.md`. Its exact modular witness is independently checked
by `resume_z0cert_witness_literal.py`. The present proof repairs the missing
row-zero degeneration with M123 and does not use that solver output.
