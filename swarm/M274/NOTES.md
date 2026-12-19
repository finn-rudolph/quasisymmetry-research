STATUS 11:57 | now: done; result.md is final | since last: INBOX 12:00 read; QS.Rigidity now assumes B nowhere zero on U (d7710d9), witness still proved, English text, register rows and result.md updated, builds and axiom check rerun | next: the referee checks the one-line diff (review/blind against review/blind_2)

## For a fresh agent

- Source since INBOX 10:58 to 11:08: the paper's Theorem `thm:main` (`swarm/M274/paper_main.tex`), its shape and not
  its wording. Hypothesis: `QS.IsQuasisymmetricFilling U Γ B p s` in `lean-pressure/QS/Defs/QuasisymmetricFilling.lean`
  (solid torus, `IsMagnetohydrostatic`, the field `nonzero`, frozen `IsMagneticAxis`, `IsFluxLabel` positive and bounded
  with levels shrinking as s → 0, `IsQuasisymmetricOn` on every level: frozen `IsJointChart`, coprime pair, smooth
  periodic profile). No split into constant and nonconstant strength. No interval parameter: the values of the label
  are `s '' (U \ Γ)`.
- Conclusions kept: circle, rotation, inner interval of varying strength, helicity where the strength varies, preferred
  angles where it is constant, force-free multiplier. Conclusions 3 to 6 come from fc0f10e6 and are proved only under
  its stronger hypotheses.
- INBOX 12:00, the user's decision of 19 Dec: the field is nowhere zero on `U` (field `nonzero` of
  `IsQuasisymmetricFilling`; with `IsMagnetohydrostatic` it is the frozen `IsEquilibrium`). Still not assumed: pressure
  constant on the flux surfaces. `result.md` lists each difference from fc0f10e6, X186 and 9bf982ee.
- `result_2.md` is the report before that edit; `result_1.md` the one on the first reading.
- Witness: the resonant field of 41 only. Its strength profile is smooth: `QS.FillingExample.contDiff_resStrength` in
  `QS/Proofs/RigidityScope.lean` (the inverse of the normalized primitive of a smooth weight is smooth).
- `QS/Proofs/RigidityZeros.lean` (proved, no longer used by the statement): on a regular level with Boozer angles the
  field is identically zero or nowhere zero.
- `QS/Proofs/RigidityCompare.lean` is deleted: the restated theorem does not formally imply frozen 44 (smooth profile,
  normalized label) nor follow from it (zeros of the field, pressure).
- The full `check.sh` cannot run here (50 heavy modules are not compiled in the worktree). `swarm/M274/partial_check.py`
  runs its steps 1 and 2; the new modules are built and audited with `lean-pressure/scratch/M274.lean`.
- `explore/`: `solovev_quadratic.py` and `affine_series2.py` are exact and finished. `bernoulli_numeric.py` was a
  numerical search for a torus of constant strength, stopped on instruction; its output file is marked unfinished.
