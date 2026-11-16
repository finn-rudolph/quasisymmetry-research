# X30 final result

**Partial mathematical completion; remaining generic problem undecided.**
Task1 is proved over Q. Task2 now has a complete exact chart reduction and
characteristic-zero exclusions of every named exceptional divisor, but its
generic all-eta system remains open. Task3 supplies further pure-torsion
theorems, audited mode3/4 models and precisely scoped beta-branch results.
All computations have ended. No FOUND field, exact nonsymmetric equilibrium,
or universal quasisymmetric nonexistence theorem is claimed.

This finishes the lane at a local computational impasse, rather than treating
timeouts or modular solver reports as a decision. The remaining inputs and
replay instructions are preserved for a different elimination strategy or
an externally allocated compute job. No network or cluster job was launched.

## Hypotheses and meaning of the results

The near-axis statements concern the finite formal P5 hierarchy about a unit
circular base, B0=g=kappa0=1, psi=r^2/2, sigma0=0, stellarator symmetry,
real eta*nu!=0, and the phi-independent particular beta branch through radial
degree3. The obstruction is to a quadratic extension in axis amplitude.
Pressure, scalar-profile variations and second-order axis corrections are
allowed as specified in the individual proofs; omitted mean/closure equations
can add restrictions, not repair an inconsistency in a retained sector.

The particular branch is forced if m*nu is not an integer for m=1,2,3.
Additional resonant homogeneous beta data in a standalone finite truncation
remain outside these claims. Formal compatible coefficients would not by
themselves establish axis closure, convergence, compact nested tori or a field.

For nonzero first curvature amplitude, normalize it to1 and set

    x=nu^2, y=eta^4, w=eta^2*tau1/nu,
    D1=2y-1-w, D2=2y-2-w, D3=y-1-w,
    Z=x(y-1)(3y-2w)-y, E=y-1-3w.

Physical data have x,y>0. A zero-curvature, nonzero-torsion first variation
is treated separately; it is not lost through this normalization.

## Established results

All rows marked Q below have written proofs and exact certificates or
elementary arguments. Finite-field identities used within a Q proof have
the required characteristic-zero degree or kernel justification.

| Result | Evidence | Main files |
|---|---|---|
| Every nonzero mode2 first curvature/torsion pair at eta=+/-1 is obstructed | Q, independently audited; accepted by the earlier referee | `theorem.md`, `certificate.md`, `audit_resultant_certificate.py` |
| Pure torsion mode2, for every eta*nu!=0 | Q, independently audited | `scope_torsion_global_theorem.md`, `audit_torsion_global.py` |
| Pure torsion modes3 and4, for every eta*nu!=0 | Q, independently audited | `resume_modes_torsion_theorem.md`, `resume_modes_torsion.py`, `resume_modes_determinants.py` |
| Full D1=0 divisor, with sole xy guard | Q, independently audited | `cert_exception1_proof.md`, `audit_exception1_certificate.py` |
| Full D2=0 divisor, including its internal profile-pivot zero set | Q, independently audited | `resume_d2_proof.md`, `resume_d2_audit.py` |
| D3=0, with its special points separately retained | Q; exact high-pivot and rank-drop proofs, plus the eta=+/-1 case | `scope_pivotchart_certificate.md`, `scope_rankdrop_theorem.md`, `theorem.md` |
| Full Z=0 part of the generic chart | Q, independently audited | `resume_z0cert_proof.md`, `resume_z0cert_audit.py` |
| Full E=0 part of the generic chart, including pressure degree loss L=0 | Q, independently audited | `resume_generic_E0_main_proof.md`, `resume_generic_E0_l0_proof.md`, their `_audit.py` scripts |
| Highest Fourier mode inheritance within finite support; eta-sign gauge | Elementary exact proofs with scope qualifications | `scope_audit.md` |
| Complete formal families with nonconstant transform force the particular beta branch, including rational axis transform | Elementary Fourier/integral-domain proof; finite-truncation caveat retained | `resume_modes_scope.md` |

The theorem index states each result precisely. The cover and exact scalar
eliminations are in `scope_chart_cover.md`, `scope_lower_exceptions.md`,
`scope_z0.md`, and `resume_generic_review.md`.

The principal new certificates in this restart were:

- D2: the complete audit passed in14.37s, checking9328 modular Sylvester
  determinant values, exact source/resultant identities, rational kernels
  and boundary exclusions. No extra profile determinant was saturated away.
- Z=0: the complete audit passed in43.46s, including19326 determinant values,
  all source/coordinate/kernel identities and exact y=3,-2 boundaries. An
  additional minor omitting row0 removed an extraneous projection factor.
- E=0,L=0: the independent0.147s audit reconstructs quadratic-norm resultants
  and checks a rational boundary. Homogeneous pressure elimination retains
  an identically zero pressure equation and every leading-degree drop.
- E=0,L!=0: additional minors omitting rows0,1 removed a spurious degree92
  factor. The2.89s independent audit checks all eight signed determinants,
  rational kernels,4192 fixed-size Sylvester determinant values, an explicit
  modular Bezout identity and the y=1/3 boundary by Fraction arithmetic.
  The boundary gcd is x. Together with L=0, this closes the entire E=0 chart.

The last E0 proof also passed a separate read-only mathematical review.
The individual proof files, not elapsed times, define the evidence.

## What remains open in task2

Every remaining physical nonzero-curvature mode2 candidate must lie in

    x>0, y>0, y!=1, x*y*D1*D2*D3*Z*E !=0.

The y=1 physical slice is already excluded by task1. Neither existence nor
emptiness of this remaining set has been established. No real candidate
was found, but the absence of a completed solve is not evidence of emptiness.

The principal exact formulations, all under `runs/`, are:

| Input | Variables | Meaning |
|---|---:|---|
| `generic_h.ms` |6| Exact retained generic system on g=x*y*D1*D2*D3*Z!=0 |
| `resume_generic_reduced.ms` |6| Equivalent pressure-pseudoreduced system on gE!=0 |
| `resume_generic_module.json.gz` |3 parameter variables| Exact15-by6 coefficient matrix; actual solutions force rank<6 |
| `resume_generic_minors_p32003.ms` |4 including saturation| Five necessary maximal-minor equations modulo32003, with gE guard |

The module conditions are necessary; an arbitrary kernel vector need not
have the required monomial form(hp^2,hp,h,p^2,p,1). A zero of a necessary
system is not automatically a solution of the original equations.

Distinct safely exported local attempts ended as follows:

| Run prefix under `runs/` | Outcome |
|---|---|
| `resume_generic_full_safe32003` | Native rc=-11 after299.23s; no basis |
| `resume_generic_minors_safe32003` |90.08s timeout; no basis |
| `resume_generic_minors_extended32003` | Native rc=-11 after283.52s, before600s cap; no basis |
| `resume_generic_reduced_safe32003` |90.04s timeout, rc124; no basis |

These runs used the lane's six cores and at most4GB, one process at a time.
No cause beyond the recorded native failure is asserted for rc=-11. The
extended minor run reached matrices of about109000 rows and206000 columns.

The alternative coordinates a=x(y-1)/y, b=w/(y-1), q=p*y^2, optionally
s=y-1, were exactly exported and independently audited. They increased
degrees from17..24 to24..40 and the best input from178KB to290KB, so no
solver run was justified. None of the five generic modular minors has a
y-1 factor. Details and negative results: `resume_generic_coord_plan.md`.

Other failed rational lift/projection routes are retained in NOTES and the
review files. Successful exceptional-divisor proofs supersede their failed
searches; no unsuccessful run is used as a theorem.

## Modes3/4 and scope extensions

At eta=+/-1, full nonzero-curvature mode3 and mode4 data now have an exact
three-chart cover: generic x*w*(w-1)!=0 and separate w=0,1 charts with
sole x!=0 guard. All six source reductions passed independent audits.
The w=1 pressure is n^2/2, so the mode2 boundary proof cannot be reused
without rederivation.

Every chart returns[1] at both32003 and65521 with safely reduced and
independently checked coefficients. **Evidence: two-prime solver CLAIM;
no characteristic-zero exclusion for nonzero curvature is asserted.**
Report: `resume_modes_eta1_report.md`; data prefixes
`runs/resume_modes_eta1_n{3,4}_*`.

Four exact first pressure resultants per mode are saved, with bidegrees
(w,x)=(35,24),(39,28),(43,30),(43,30). Their independent Sylvester replay
and characteristic-zero second projection remain future work. The separate
all-eta pure-torsion mode3/4 theorems are already proved over Q.

`resume_modes_scope.md` also derives the asymmetric-base first sigma
response. It does not prove an asymmetric exclusion. Arbitrary mixed or
infinite first Fourier support, general nonzero sigma0, eta=0, nu=0, and
additional resonant beta branches remain outside the completed results.

## Corrected solver-input defect

The installed msolve finite-field reader can misparse unreduced large integer
coefficients. A tiny linear example gives a false unit ideal when using
2^100+7 directly, while its exact coefficientwise reduction behaves correctly.
The orchestrator independently reproduced the defect. See
`resume_generic_parser_issue.md` and `resume_generic_parser_probe.py`.

An independent literal evaluation of an actual guarded zero disproved the
old Z0 modular unit reports: `resume_z0cert_witness_literal.py` and
`resume_z0cert_witness.md`. This was an extraneous point of a necessary
projection system, not a P5 candidate. The old unreduced reports are revoked.

`solve_local.py` now reduces every coefficient with arbitrary-precision
arithmetic before modular export and performs an independent literal
roundtrip. New status files link coefficient audits and source hashes.
All Q theorems in this result use independent algebraic certificates and
never rely on the defective solver reports. The known parenthesis parsing
restriction is also respected: all solver inputs are fully expanded.

## Reproduction and handoff

`REPRODUCE.md` indexes the independent audits; `REPRODUCE_certificate.md`
and `resume_z0cert_REPRODUCE.md` give detailed dependencies. Use only
`PYTHONDONTWRITEBYTECODE=1 swarm/sw run X30 ...`, with the stated time and
memory limits. All certificate inputs and finite rational matrix chunks are
inside X30; ignored checkpoint caches are not required.

For the unresolved core, `resume_generic_compute_handoff.md` and
`cluster/README.md` document the original, module and pressure-reduced
formulations. `cluster/run_generic.sh` has passed shell syntax validation
and supports `original`, `module`, or `reduced`; it refuses to launch
without a SLURM allocation. This is a prepared handoff, not a submitted job.

The next substantive task is a new exact elimination or geometric argument
on gE!=0, or a larger externally allocated computation followed by an
independently checkable characteristic-zero certificate. The existing
bounded local routes did not decide that set. Mode3/4 rational certificates
and genuinely asymmetric or additional resonant branches are separate
remaining projects. All root and helper processes are closed.
