# X30 reproducibility index

Run from the repository root. Every Python command below uses the X30
wrapper; set `PYTHONDONTWRITEBYTECODE=1` to prevent imported reference
modules from writing caches outside this lane. All listed scripts write
only X30 outputs. No network or package installation is required.

## Completed exact-Q certificates

The existing committed coefficient and kernel data suffice for these
independent replays; no expensive Groebner search must be repeated.

```
PYTHONDONTWRITEBYTECODE=1 SW_TIMEOUT=30 swarm/sw run X30 swarm/X30/audit_resultant_certificate.py
PYTHONDONTWRITEBYTECODE=1 SW_TIMEOUT=10 swarm/sw run X30 swarm/X30/audit_torsion_global.py
PYTHONDONTWRITEBYTECODE=1 SW_TIMEOUT=30 swarm/sw run X30 swarm/X30/audit_exception1_certificate.py
PYTHONDONTWRITEBYTECODE=1 SW_TIMEOUT=30 swarm/sw run X30 swarm/X30/audit_pivotchart_certificate.py
PYTHONDONTWRITEBYTECODE=1 SW_TIMEOUT=90 SW_MEM_GB=4 swarm/sw run X30 swarm/X30/resume_d2_audit.py
PYTHONDONTWRITEBYTECODE=1 SW_TIMEOUT=10 swarm/sw run X30 swarm/X30/audit_exception2_y1.py
PYTHONDONTWRITEBYTECODE=1 SW_TIMEOUT=10 swarm/sw run X30 swarm/X30/resume_modes_torsion.py 3 audit
PYTHONDONTWRITEBYTECODE=1 SW_TIMEOUT=10 swarm/sw run X30 swarm/X30/resume_modes_torsion.py 4 audit
PYTHONDONTWRITEBYTECODE=1 SW_TIMEOUT=10 swarm/sw run X30 swarm/X30/resume_modes_determinants.py
PYTHONDONTWRITEBYTECODE=1 SW_TIMEOUT=90 SW_MEM_GB=4 swarm/sw run X30 swarm/X30/resume_z0cert_audit.py
PYTHONDONTWRITEBYTECODE=1 SW_TIMEOUT=10 swarm/sw run X30 swarm/X30/resume_generic_E0_l0_audit.py
PYTHONDONTWRITEBYTECODE=1 SW_TIMEOUT=30 SW_MEM_GB=4 swarm/sw run X30 swarm/X30/resume_generic_E0_main_audit.py
```

For the eta=+-1 certificate's producer chain and precise data dependencies,
see `REPRODUCE_certificate.md`. Statements, hypotheses and proof links are
in `theorem.md`. The elementary complete-family resonance argument is in
`resume_modes_scope.md` and requires no computation.

## Exact reductions that do not yet decide their zero sets

```
PYTHONDONTWRITEBYTECODE=1 SW_TIMEOUT=30 swarm/sw run X30 swarm/X30/resume_z0_source_audit.py
PYTHONDONTWRITEBYTECODE=1 SW_TIMEOUT=10 swarm/sw run X30 swarm/X30/resume_generic_audit.py
```

The first checks six Z=0 augmented minors and exact pressure resultants,
including the row triple123 that repairs the original choice of minors.
The second checks generic pressure reduction, its15-by6 module, the E=0
specialization and10-by4 module, and five signed4-by4 determinants.
These are exact necessary-system reductions; successful replays do not
assert emptiness or construct fields.

For the eta=+-1 mode3/4 extensions, the generic audits are
`resume_modes_eta1_audit.py 3` and `resume_modes_eta1_audit.py 4`.
The four exceptional-chart audits are
`resume_modes_eta1_exceptional_audit.py n w`, with n in {3,4} and
w in {0,1}. Run each through the same wrapper with SW_TIMEOUT=10.
All six audits pass; `resume_modes_eta1_report.md` proves their chart
coverage and distinguishes solver reports from rational exclusions.

## Solver-input regression and superseded outputs

```
PYTHONDONTWRITEBYTECODE=1 SW_TIMEOUT=10 swarm/sw run X30 swarm/X30/resume_generic_parser_probe.py
PYTHONDONTWRITEBYTECODE=1 SW_TIMEOUT=10 swarm/sw run X30 swarm/X30/resume_z0cert_witness_literal.py
```

The installed msolve finite-field reader misparses sufficiently large
integer coefficients. The first script demonstrates this on two linear
polynomials. The second independently evaluates a guarded zero of the
old Z=0 necessary input by literal integer arithmetic, contradicting its
old reported unit ideal. This is not a physical or characteristic-zero
solution. See `resume_generic_parser_issue.md`.

`solve_local.py` now performs exact modular coefficient reduction before
export and independently roundtrips the emitted small coefficients. New
status records link a `.coefficient_audit.json` and source hashes. Old
unreduced huge-coefficient modular solver outputs are retained as historical
failures and cannot support exclusion claims. All completed Q proofs above
use independently verified algebraic certificates, not those solver reports.

Keep the declared nonzero guards and all complementary charts. A numerical
root, a finite-field point, a necessary-system point and an exact field are
different evidence levels. No script in this lane verifies a FOUND field.
