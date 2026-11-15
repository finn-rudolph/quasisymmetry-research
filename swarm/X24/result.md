# X24 final result

Status: **finished with proved structural reductions and explicit algebraic
handoff; the far-from-symmetry MHS existence question is not decided.**
No solution field, formal nonsymmetric solution, or toroidal example is claimed.

## Established

1. **LEMMA, proof and universal exact symbolic identities.** Independently
   verified M21's vacuum strain identity. For MHS, set a'/a=(C'-D)/C,
   T=sym grad(u/a), A=DB and P=p+|B|^2/2. On Z_(L-1), C0!=0,

       [Phi]_(L-4)=2[a(2 grad P.div T+2 B.grad(T:sym A)+2T:AA^T)]_(L-4).

   This is the requested first-order homogeneous linear strain operator,
   with pressure and profile corrections. A separate fully off-shell
   formula covers the raw witness without C0!=0.

2. **LEMMA, all-level written proof.** The full first MHS transfer has rank
   L-1 and seven-dimensional junk for nonzero normalized strain H on the
   regular real C0 G0!=0 patch. Its exact first degeneracy factor is
   `(1+2c^2)^2 H11^2+4c^2(1+c^2)H12^2` in the stated normal form. At H=0
   the rank is L-3. Raw S_u is not the correct non-symmetry guard.

3. **LEMMA, all-level symbolic-n proof.** The pressure direction
   `delta p_n=x^n, delta c_(n-1)=n C0, delta B=delta d=0` survives three
   generations for every n>=5. Hence literal two-generation finite type,
   as in the proposed vacuum analogy, is false for the full MHS profiles.
   An explicit response and stream cancellation prove this, rather than
   merely suggest it from rank samples. It yields a universal26-dimensional
   stage10 tail kernel.

4. **LEMMA, exact characteristic-zero finite-type theorem on an explicit
   nonempty open patch of Z5.** A rational Z5 point has G0=2,W0=-808/9,
   H=[[4,-1,0],[-1,-4,0],[0,0,0]]. A769-minor of its stage10 high block is
   nonzero modulo32003 and32009 (det28933 and29634). Combined with the
   proved tail upper-rank bound, these are exact-Q rank certificates:
   full rank769, tail rank676, and level6 determined rationally by level5.
   Recentring closes a rational first-order system on169 fifth-jet state
   coordinates. Every smooth/formal solution germ in this minor patch is
   uniquely determined by its fifth jet; such smooth/formal germs are
   analytic. This does **not** assert that any actual solution enters the
   patch, and does **not** cover all U.

5. **LEMMA, all-order reduction, not a computed decision.** Closing the
   low equations, Schur conditions and507 commutator components under the
   three rational total derivatives gives a Noetherian stable ideal in169
   state variables with guards inverted. Its guarded real zeros are
   exactly the initial fifth jets of formal/analytic local solutions.
   The stable ideal, stabilization order and its real zero set are unknown.

6. **Exact-Q finite equations and chart, with separate implementation checks.**
   At the generic rational second jet, Z5 has a polynomial29-parameter chart
   of degree<=2; all stage1--5 residuals vanish identically over Q. The
   complete stage10 system reduces on a retained-minor chart to31 rational
   consistency conditions in those29 parameters. Stage11 then adds36
   equations affine in26 tail variables. Keeping that affine system avoids
   assuming a universal rank17. Complete polynomial circuits for stage10,
   stage11 and the variable-base recurrence are saved; their evaluations
   agree with the independent M19 implementation at both32003 and32009.
   No Groebner/unit-ideal or real-root decision was performed.

## Files

- `theorem.md`: consolidated statements, hypotheses, finite-type proof and limits.
- `strain_derivation.md`, `transfer_derivation.md`, `all_order_core.md`:
  complete derivations and all-order algebraic reduction.
- `audit.md`, `relabel_audit.md`, `finite_type_audit.md`: independent internal audits.
- `strain_check.py`, `transfer_symbolic.py`, `relabel_symbolic.py`:
  exhaustive symbolic checks. Logs in `runs/`.
- `rational_lowjet.py`, `finite_type_certificate.py`, `audit_finite.py`:
  rational low jet, indexed nonzero minors, and independent795-column audit.
  Certificates: `runs/rational_generic_Z5.json`, `finite_type_certificates.json`,
  `finite_type_audit.json`, `core_retained_minor.json`.
- `core_design.md`, `core_export.py`, `chart29_export.py`:
  exact finite-stage handoff. Saved data: `runs/chart29_generic.json`,
  `core_stage10_generic.json`, `core_stage11_generic.json`,
  `core_stage10_unfixed.json`, and their named compressed node chunks;
  `core_recurrence_recipe.json` specifies the Schur/recurrence circuit.
- `transfer_experiment.py` and its logs: exact modular generation counts,
  explicitly not universal statements by themselves.

## Open and negative outcomes

- Full second-/fourth-generation transfer factorizations are not obtained.
  H(dp,dp) is a candidate extra second-generation factor, not a theorem.
  A second rational second-jet slice with H11=0 has sampled counts
  7->2->1->0 instead of7->1->1->0; its separate full stage11 model is
  `runs/core_stage11.json`. Degenerate patches must not be discarded.
- Nothing excludes solutions on the determinant-zero complement of the
  certified patch, or decides the29-parameter real algebraic core on it.
- The stable differential ideal has not been computed. A finite truncation
  before verified stabilization supplies necessary conditions only.
- No global compact-torus or axis analysis was attempted in this local lane.
- Large exact elimination was not run: the29-parameter rational core remains
  materially larger than K1's14-variable vacuum problem that already exceeded
  the workstation memory cap. The saved equations, guards and minors are the
  concrete next input for a larger-memory algebra run. This is a handoff,
  not a claim that elimination is impossible under4GB.

All X24 computations have ended. Every artifact is below2MB individually.
Only X24 files were authored; synchronization used `swarm/sw` exclusively.
