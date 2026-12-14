STATUS 17:40 | now: O_j framework and rows (5)–(7) | since last: X154 (2), (3), (4) proved for any fixed rotation; Setting from 05's data proved | next: coordinate calculus kit, (5) proof, (6)–(7) as named lemmas, check.sh

# M247 notes

Target: the shared variation identities X154/continuation (2)–(7) for a fixed rotation
`R = rotationField o e` (any o, e), in new modules `lean-pressure/QS/Proofs/CoreVariation*.lean`.
Consumers 37, 38, 39 stay unchanged.

## Done (all compile, no sorry)
- `CoreVariation.lean`: definitions `totalPressure` (H), `coeff` (a), `varU` (U), `varV` (V),
  `varu` (u), `vard` (d), `driftH` (DH); structure `Setting W B K p` (local hypotheses on open W);
  (2) rows `fderiv_varU_field`, `inner_field_varU`, `inner_field_varV`,
  `pairing_mul_divergence_varU`; `fderiv_coeff_field` (Da = -u/A), `field_accel` (DB B = ∇H),
  `varu_eq` (u = -RH).
- `CoreVariationSecond.lean`: (2) `fderiv_varV_field` (DV = -MV - ∇u), `divergence_varV`;
  `driftH_killed` (K(DH) = 0); `gradient_varu`; (3) `vard_eq`, `fderiv_vard_field`.
- `CoreVariationLaplace.lean`: (4) `laplacian_varu`: div ∇u + 2 tr(M ∇V) = 0.
- `CoreVariationCore.lean`: `setting_of_coreData`: IsAngularFilling + HasCoreData ⇒
  Setting on U ∩ {B·K > 0} ⊇ Γ (`core_subset_positive`, `exists_setting_near_core`).

## Next
- O_j predicate in coordinates (`pd`, `pds`, `IsLinOrder`), closure lemmas, (5)–(7).
- check.sh at the end (X184 needed LEAN_NUM_THREADS=1, SW_TIMEOUT=3200).
