STATUS 11:45 | now: final read of result.md | since last: proved that the field is identically zero or nowhere zero on each flux surface (QS/Proofs/RigidityZeros.lean); result.md updated | next: final commit and sync

## For a fresh agent

- Source since INBOX 10:58 to 11:08: the paper's Theorem `thm:main` (`swarm/M274/paper_main.tex`), its shape and not
  its wording. Hypothesis: `QS.IsQuasisymmetricFilling U Γ B p s` in `lean-pressure/QS/Defs/QuasisymmetricFilling.lean`
  (solid torus, `IsMagnetohydrostatic` without `B ≠ 0`, frozen `IsMagneticAxis`, `IsFluxLabel` positive and bounded
  with levels shrinking as s → 0, `IsQuasisymmetricOn` on every level: frozen `IsJointChart`, coprime pair, smooth
  periodic profile). No split into constant and nonconstant strength. No interval parameter: the values of the label
  are `s '' (U \ Γ)`.
- Conclusions kept: circle, rotation, inner interval of varying strength, helicity where the strength varies, preferred
  angles where it is constant, force-free multiplier. Conclusions 3 to 6 come from fc0f10e6 and are proved only under
  its stronger hypotheses.
- Not weakened on purpose: the field is not assumed nonzero and the pressure is not assumed constant on the flux
  surfaces. `result.md` lists each difference from fc0f10e6, X186 and 9bf982ee.
- Witness: the resonant field of 41 only. Its strength profile is smooth: `QS.FillingExample.contDiff_resStrength` in
  `QS/Proofs/RigidityScope.lean` (the inverse of the normalized primitive of a smooth weight is smooth).
- `QS/Proofs/RigidityZeros.lean` (proved): on each flux surface of a quasisymmetric filling the field is identically
  zero or nowhere zero. The open case of the missing hypothesis `B ≠ 0` is therefore a whole surface of zeros.
- `QS/Proofs/RigidityCompare.lean` is deleted: the restated theorem does not formally imply frozen 44 (smooth profile,
  normalized label) nor follow from it (zeros of the field, pressure).
- The full `check.sh` cannot run here (50 heavy modules are not compiled in the worktree). `swarm/M274/partial_check.py`
  runs its steps 1 and 2; the new modules are built and audited with `lean-pressure/scratch/M274.lean`.
- `result_1.md` is the report on the earlier reading (strength constant or a primitive representation), superseded.
- `explore/`: `solovev_quadratic.py` and `affine_series2.py` are exact and finished. `bernoulli_numeric.py` was a
  numerical search for a torus of constant strength, stopped on instruction; its output file is marked unfinished.
