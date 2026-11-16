# X32 historical draft — superseded by result.md

This draft is retained as working history. The final status and evidence are in `result.md`.

The nonzero-normalized-strain invariant MHS stage-12 question is not decided.
No nonsymmetric equilibrium, formal germ, or nested-torus example is claimed.
This draft is not the stopping marker; consult NOTES.md for the active run.

## Proved in characteristic zero

1. **Complete zero-strain second-jet continuation (Theorem Z).** Every REAL
   invariant second jet with B0=e_z, dp0=e_x, c=C(0)!=0 and normalized t=0
   has an analytic Euclidean-symmetric MHS continuation. If delta!=0 it can
   be chosen rank-two. Arbitrary low profile data and beta=0 are included.
   This is existence of a continuation, not rigidity from strain vanishing
   at a single point. Proof and independent audit: `zero_strain_theorem.md`,
   `zero_strain_audit.md`; explicit polynomial controls in
   `pressure_foundations.md` and `validate_controls.py`.

2. **Exact pressure-degenerate compatibility and a real boundary exclusion.**
   At (c,alpha,delta,d,c1,r,q)=(1,1/2,-1,0,0,0,0), set
   A=p_xyy(0)/2, K=(B_y)_yy(0)/2 and W=B0.(grad F cross grad G).
   Every invariant stage-five completion obeys
   P=W²-12WA+40WK+64K²-3W+8A-32K+3=0. Independently from M19's original
   equations, Phi_z-Phi_y=P/2 on the complete stage-four family.
   At W=2/3, P=64(K-1/24)²+4/3>0, excluding that REAL boundary.
   No whole-second-jet or complex exclusion follows. Proof/certificate:
   `beta0_sub_boundary.md`, `beta0_sub_certificate.py`,
   `runs/beta0_sub_certificate.txt` (exact PASS, 2.54s).

3. **Exact finite-stage polynomial reduction.** `theorem.md` proves unit
   clearing of F in the original rows, invariant parity restriction, full
   constant-symbol elimination, and preservation of all higher field,
   pressure and profile coefficients. The models use only constant pivots
   or explicitly displayed unit factors. No implicit generic rank minor
   is inverted. Every finite-stage statement concerns jets only.

## Computational models and checks

- `mhs_model.py`, `symbol.py`: raw exact-Q/modular model. The generic fixed
  second jet (1,2,1,1,2,1,3) and beta0 jet (1,0,-1,0,0,0,0) have complete
  exact-Q Z6 charts with 24 free coordinates. Adding six second-jet
  parameters and C0 gives M19's31, so the dimensions agree.
- `runs/low_chart_audit.txt`: every invariant cleared row through Z6
  vanishes identically over Q on both charts and on the generic W chart.
  `runs/pipeline_validate.json`: independent original-M19 checks of all
  rows and symbol columns at stages3/6/12, at32003 and32009, plus six
  Q-chart specializations. `runs/validate_controls.txt`: X27 beta0 Z6 and
  both rank-two t0 polynomial controls pass all original rows exactly;
  each stage12 control checks1794 rows.
- **Complete beta0 stage12 model over F32003:**
  `runs/beta0_complete_p32003_L12.json`, with chunked inputs/low jet data.
  121 equations,50 active variables,1,044,883 terms, maximum degree9.
  The final full symbol is204x165, rank154, kernel11. The entire cokernel
  quantifies all last-level coefficients; none is fixed to zero.
  Rank+strain saturation uses the exact low-jet guard, not an assigned W.
- `solve_export.py`: audited expanded inputs, coefficients reduced modulo
  p BEFORE msolve, source hashes, complete-output checking and chunked
  artifacts below2MB. Q6 positive control correctly returns nonunit.

## Negative and incomplete computations

- beta0 stage12 rank+strain solve at32003 timed out30s under4GB:
  `runs/beta0_L12_solve32003.status.json`. No ideal decision.
- Raw generic reachesL10 locally before its first term cap; a later full
  resume is still active at draft time.
- Early full Groebner reductions (`groebner_model.py`, simple generic
  Z2=(1,0,1,0,0,0,1)): L7 completed and independently checked unchanged;
  L8/L9/L10 each timed out30s. Model retained unchanged after failures.
- Quotient remainders reduce expression sizes modestly but do not decide
  an ideal (`reduced_model.py`). The complete W!=0 chart reaches exact-Q
  L10 on beta0_sub, then its term cap (`rank_model.py`).
- Inverting also W-2/3 is valid for every REAL rank-two completion of
  beta0_sub, by the proved boundary exclusion, but worsens expansion:
  L9 has833,543 equation terms and7,026,593 jet terms, degree34. The
  equation input was completed; full checkpoint serialization exhausted
  memory. `shift_rank_model.py`, `runs/shift_beta0_sub_32003.txt`.
  Its L9 metadata explicitly says the checkpoint is not resumable.
- A first beta0 final-stage attempt exhausted memory in an OPTIONAL dense
  row reducer; a conservative pre-cap resolved it. Large checkpoint JSON
  is now streamed to avoid a second full-string copy.

No two-prime emptiness claim, characteristic-zero whole-second-jet unit
certificate, or general stage12 exclusion was obtained.

## Handoff

`cluster/README.md` and `cluster/generate.py` give standalone clean-checkout
jobs for generic, beta0, the extra beta0_sub stratum, and the r-line
(c,alpha,delta,d,c1,q)=(1,2,1,1,2,3), t=(7-r)/2. The r-line must retain
rank and nonzero-strain guards because r=7 has symmetric germs. The
completed beta0 model can be solved directly without regenerating it.
Requests were posted through swarm/sw; actual launch/results belong in
`swarm/ORCH/cluster/JOBS.md`. Large algebra and a genuine Q certificate
remain the next decision steps.
