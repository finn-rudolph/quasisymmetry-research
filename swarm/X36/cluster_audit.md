# Read-only audit of the X36 cluster handoff

Reviewed `cluster/generate.py`, `cluster/solve.py`, the accompanying
README, and the new R targets in `line_model.py`. No solver or generator
was run during this review.

## Coverage and mathematical interpretation

- The generator uses the complete inherited invariant MHS model, adding
  the stated line constraints; final compatibility is existential
  elimination of the last-level linear coefficients. It does not impose
  last-level line rows in compatibility-final mode, as documented.
- The full B parameter chart fixes c=1 and keeps the five listed
  parameters free; its q expression exactly imposes normalized t=0.
  This is not a statement about every C0, and the README says so.
- R guards are P_x=beta, F_x/2=delta, and a nonzero multiple of the
  normalized strain. With the already fixed c!=0 they match the guards
  needed for the proposed finite matching statement.
- `WLineModel.targets` computes H'=p_abx-p_xx H at p_x=1 and
  V=B_x-H B0 with B0=e_z. Its Riccati and normal magnetic Hessian
  targets match the proved matching theorem. The omitted B_x component
  of the magnetic normal Hessian is identically zero by parity, as is
  the right side's x component.
- Modular unit detection requires successful solver completion and a
  literal terminal unit-basis answer. The leading-ideal mode is enough
  to establish unit ideal over that finite field; it says nothing by
  itself over Q/R. Nonunit, timeout, and abnormal exit remain distinct.
- The newer exact-Q off-cone stage12 example makes R*_p[12] false on
  that slice. It does not refute a higher-stage target or the analytical
  matching implication. Documentation should lead with this exact result
  rather than only the earlier modular observation.

## Operational review

- Solver subprocess arguments are passed as a list, with no shell
  interpolation. Timeout is bounded by 10800s. Anonymous input/output
  files and final 1.5MB chunks avoid oversized tracked artifacts.
- The manifest path is restricted to the lane. Inputs are rechecked for
  nonnegative reduced modular coefficients before launching msolve.
  Source and output hashes are recorded in the result.
- The 16-thread default is suitable for the documented cluster example;
  a local call must explicitly use --threads 6 or fewer, because sw's
  affinity pinning does not itself reduce the solver's requested worker
  count. The README can make this distinction more explicit.
- An `assert stage>=3` in the standalone generator would reject a
  meaningless empty run; this is defensive input validation, not a
  correctness problem with the documented jobs.
- The saved-input manifest has no original digest, but the solver
  records the digest of the exact bytes it executes, which is sufficient
  to identify the resulting computation. Checksums can be compared
  separately if transfer-integrity verification is desired.

Added symbolic cone/Riccati/magnetic-Hessian checks to the existing
`pressure_r_check.py` for its exact rational cylindrical control.
These added assertions were deliberately not executed during this
read-only audit because the root had assigned the computation slot to
another worker; the parent can run the script when the slot is free.
