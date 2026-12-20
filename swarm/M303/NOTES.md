STATUS 12:27 | now: done, result.md written | since last: B4.1b proved; all four B4.1a-d proved (axioms: propext, choice, Quot.sound), warnings cleaned | next: none

# M303 notes (B4.1a–d)

Plan (decided 11:31):
- `QS/Proofs/FamilyTranslationBasic.lean`: facts about any `IsFamilyTranslation` (chart form of Z,
  profiles A, a, invariance of s and Y = B/F, det DΦ_v = F/F∘Φ_v), copied and adapted from the
  companion-02 files `RegularActionLeaf/Calc` (their `Setting` needs a primitive phase, which B4.1 lacks).
- B4.1a: construction `Φ_v x = X_{s x}(U x + v k)`, `Z = frameField(A(s), a(s))`; smoothness by
  `JointBoozer.contDiffOn_orbit`.
- B4.1c: `PropagateFlow` (`flow_eq_rotatePoint`, `field_rotatePoint` applied to Y) on the restricted action.
- B4.1d: [Z,Y]=0 from `IsFreeCircleAction.hasDerivAt_fderiv_apply`; div Z from the explicit
  frame-field formula (as in 02's `divergence_eq_zero`); λ from Cartan's formula
  `lieMagneticForm_eq_cartan` with p = P∘s, so l = A'(s) + A(s)P'(s)/F + λ_J w(s) explicitly, and
  B l from `IsEquilibrium.fderiv_parallelCurrentCoeff`. No differential forms needed.
- B4.1b: T_v∘X_t is a joint chart of the same leaf with the same rows, so `chart_change` gives
  T_v X_t(u) = X_t(u + d); a local smooth lift near v = 0 gives R(X_t u) = DX_t(u) κ_t; ODE
  uniqueness, integrality, continuity in t. No lifted flow on ℝ² needed (departure from the source).

Done (12:27): all four statements proved at revision 46cee9a, see `result.md`. Files:
`QS/Proofs/{FamilyTranslationBasic,FamilyTranslation,SymmetryOfMatch,TranslationDefectCalc,
TranslationDefect,RotationIsTranslationLeaf,RotationIsTranslation}.lean`. B4.1b went as planned, with
`eq_of_frame` in place of `chart_change` (`rot_chart`) and Cramer's rule on the chart rows for continuity.
