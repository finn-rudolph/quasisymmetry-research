# X33 result: exact rank stratification and smaller cores; stage ten undecided

Local work ended on15November2026 at a computational impasse. **The requested
stage-ten existence/exclusion decision is still open.** No local process is
running. The orchestrator confirmed submission of the two priority cluster
generators; no outcome was recorded in `swarm/ORCH/cluster/JOBS.md` at the
last check,23:56EST. Those external computations remain with the orchestrator.

All statements below concern **X24's fixed generic rational second jet**,
not arbitrary second jets:

```
p=x+x^2+2xy+3y^2-xz-yz-z^2+...,
B=(x+y+2z,-4x-2y+2z,1+x+2y+z)+...,
C=2+p+..., D=3+... .
a=k3_6, b=k3_7, L=a-4b-42, W=216-8a+16b.
```

**Established over Q, with written proofs.** The complete fixed-second-jet
problem admits the following presentations before inverse-guard auxiliaries:

| Branch | Low coordinates | Compatibility conditions | High-matrix rank | Tail rank | High kernel |
|---|---:|---:|---:|---:|---:|
| L!=0 |24 |26 rational |769 |676 |26 |
| L=0 |23 |27 polynomial |768 |675 |27 |

The equations' zero sets remain undecided. These are presentation counts,
not dimensions or algebraic-independence claims. Add W!=0 for the geometric
rank-two problem. The linear rank statements themselves do not need W!=0.
Every high kernel has zero level-six projection. No additional fifth-jet
minor is assumed in these results.

The proofs proceed through these independently checked steps:

- `structure.md` and `audit_reduction.md`: a degree-at-most-seven polynomial
  lift with45 equations in43 effective variables, using constant first-transfer
  pivots and two finite pressure-tail gauges. Nineteen variables occur jointly
  affinely. This preserves the extension locus after terminal freedoms are
  forgotten; it is not an identification with the entire jet variety.
- `second_transfer_theorem.md` and `direct_transfer_theorem.md`: at each
  n=6,7,8 the second-transfer rank is exactly six off L and five on L.
  Explicit constant kernels and nonzero minors give pointwise proofs.
  At n=6 the six-minor ideal is `(L)`; the literal seven-minors vanish.
  The fixed-seed identity is
  `4L=G0^2-B0 dot(grad(p+F/2)_0 cross gradG0)`.
- `pressure_fourth_theorem.md`: the remaining n=6 pressure direction has
  an explicit constant nonzero fourth obstruction off L, giving the24/26
  core. Uniform rank769 follows throughout this fixed-seed off-L chart,
  extending X24's coverage beyond its one named minor.
- Every769-minor is divisible by L. Thus the maximum-rank drop locus is
  exactly L=0, and **X24's specified Delta!=0 chart lies entirely off L**.
  A particular named minor may have additional zeros off L.
- `pressure_on_divisor_theorem.md` and `extra_third_on_divisor_theorem.md`:
  constant row identities remove the remaining pressure and extra directions
  on L=0. The final two-column certificate is
  `diag(-9600,53760)`. This gives23 low coordinates and27 polynomial
  conditions, with no new guard, and proves rank768 everywhere on the divisor.
- `degenerate_control.py` gives an exact rational Z7 family on
  a=42,b=0, other k3 coordinates zero, with W=-120. Every cleared residual
  coefficient through7 vanishes identically. The divisor therefore meets
  real earlier-compatible data; this is not a stage-ten solution or a field.

Proofs and limitations are consolidated in `theorem.md`. Independent audits
are `final_audit.md`, `pressure_fourth_audit.md`, and
`extra_third_on_divisor_audit.md`. The off-L maximal-rank result supports the
ambient-minor finite-type argument described in its proof. **No ambient
finite-type conclusion is claimed on L=0:** nearby tail rank can increase,
so fixed-second-jet rank information alone is insufficient.

**Implementation and evidence.** `model.py`, `localized_model.py`, and
`export_solver.py` implement the reductions and safe expanded solver inputs.
Every parameter-dependent inverse is checked as a permitted unit; eliminated
equations and adjugate identities are checked. Modular coefficients are reduced
below the prime, avoiding the known msolve large-coefficient parser bug.
The guards retain W, G0=2, normalized-strain numerator norm544, and chart
denominator480; the off-L lifting additionally retains L. No claim about
raw strain is substituted for the normalized-strain guard.

Validation includes all1045 raw rows against both X24's saved circuit and
M19 at three random full-chart/tail points at each of32003 and32009
(`runs/validation_raw.*`), reconstructed finite-jet controls, and210 exact-Q
affine-basis comparisons certifying the second-transfer operator identities
(`runs/transfer_direct_all.txt`). Later transfer scripts retain the full Z5
chart, check all unprojected cleared rows, and compare full-model finite
differences. Original/cleared high-block equivalence uses the written
triangular multiplication and order argument. The identities are exact;
random validation alone is not treated as a proof.

Completed full L=0 solver inputs at **both** primes are under
`cluster/generated_reduced/`:

| Manifest prefix | Physical variables/equations | Degree | Guarded variables/equations | Input size |
|---|---:|---:|---:|---:|
| `reduced_zero_pressure_p32003` / `p32009` |25/29 |11 |29/33 |about8.72MB,5 parts |
| `reduced_zero_low_p32003` / `p32009` |23/27 |13 |27/31 |about35MB,20 parts |

Each prefix has a `.solver.json` manifest listing exact part order and hashes.
The second form uses `postprocess_extra.py`; all row combinations, nonzero
dropped-row multipliers, and substitutions are checked. Keep both forms:
fewer variables increased polynomial degree and size. Larger intermediate
26-variable inputs are retained for comparison. `runs/artifact_audit.*`
verifies all16 solver streams, source manifests, equation-source hashes,
and a strict2,000,000-byte individual-file bound.

**Restricted computational results, not full exclusions.** Two prescribed
third jets—(a,b)=(0,0) and(42,0), other k3 coordinates zero—give unit ideals
at both32003 and32009 using safe-input msolve. Their stage-ten models have
respectively19 equations/8 effective variables and21/9, degree five.
Singular independently returned a unit ideal at32003. These are exact
finite-field CAS results and only **CLAIM-level evidence for characteristic
zero**, restricted to those slices. Inputs are `cluster/slice0_p*.ms` and
`cluster/sliceL0_p*.ms`; logs/bases have matching prefixes in `runs/`.
Two rational-certificate attempts timed out after120 and90 seconds, so
there is no Q exclusion certificate even for these slices.

**Negative results and why local work stops.** Unrestricted, compact, and
compressed full-generation variants reached the4GB local cap. The final
generic Laurent reduction exported stage9, then exhausted memory forming
stage10 (`runs/reduced_generic_fast_p32003.txt`). No full generic expanded
stage-ten input was produced locally. The full zero-branch inputs did
complete, but30-second unsectioned solves at both primes timed out at degree8,
including an F4 matrix of79164 by359289. A pressure-reduced probe behaved
similarly; the final23-variable probe timed out before reporting F4 progress.
These failures establish no emptiness, nonemptiness, or dimension. Stage9
dimension probes also timed out. Random sections were never promoted to
global dimension bounds.

All effective higher affine coordinates are now eliminated in the proved
cores. The remaining work is deciding substantial nonlinear systems;
repeating the bounded local runs has no identified advantage. This is the
computational impasse, not a claim that the mathematical problem is exhausted.

**Concrete external continuation.** `cluster/README.md` gives the priority
original-chart jobs already submitted by ORCH:

```
python swarm/X33/cluster/generate.py --prime 32003 --off-L
python swarm/X33/cluster/generate.py --prime 32009 --off-L
```

They retain the degree-at-most-seven45/43 lift and add five inverse guards,
giving50 equations in48 variables. The complete stage7 pipeline smoke passed.
The orchestrator's runner assembles hash-checked parts and submits32-core,
256GB solves; generator allocation is48GB. `cluster/README_reduced.md`
documents the24/26 rational alternative and the ready complementary inputs.
ORCH's23:43 bulletin confirms submission; JOBS.md lists the jobs at23:50,
without outcomes at the final local check.

An unsectioned unit ideal for the off-L lifting excludes X24's named chart
in that characteristic. Two primes remain CLAIM-level for Q. A nonunit
ideal needs component and named-minor analysis; it does not automatically
meet X24's particular minor chart. Excluding the full W-guarded fixed-second-
jet slice also requires the L=0 branch. Stage11 and a second generic second
jet were not attempted because stage10 is undecided. The finite c6/c7 gauges
must not be carried into stage11 without restoring the relevant freedoms.
No finite jet here constructs a solution germ or nested toroidal field.
