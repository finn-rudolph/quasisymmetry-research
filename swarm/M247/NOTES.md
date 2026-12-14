STATUS 18:10 | now: interface check for 39, then check.sh and result.md | since last: X154 (5), (6), (7) proved (no sorry, standard axioms only); O_j kit in coordinates | next: check.sh, result.md

# M247 notes

Target: the shared variation identities X154/continuation (2)–(7) for a fixed rotation
`R = rotationField o e` (any o, e), in new modules `lean-pressure/QS/Proofs/CoreVariation*.lean`.
Consumers 37, 38, 39 stay unchanged. No INBOX so far.

## Done (all compile, no sorry; axioms propext, Classical.choice, Quot.sound)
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
- `CoreVariationKit.lean`: `pd`, `pds`, `IsLinOrder W j X Y f` (O_j in coordinates), closure.
- `CoreVariationCommute.lean`: `dirB`, `lap`, `strainHess` (S), `strainTrace` (T_Y);
  `[D, ∂ᵢ]`, `[D, Δ]`.
- `CoreVariationRows.lean`: (4) in coordinates `row4`; (5) `row5_eq` (explicit remainder), `row5`.
- `CoreVariationMod.lean`: `IsOrderMod` (O_1 modulo smooth Q : ∇²g); product/commutator rules.
- `CoreVariationSixth.lean`: `dirB_order_mod` (D O_1 ⊆ O_1 mod ∇²u), (3) in coordinates
  `dirB_vard`, (6) `row6`.
- `CoreVariationSeventh.lean`: (7) `row7`: 4 c·∇(S u) ∈ O_2.

## Next
- check.sh (X184 needed LEAN_NUM_THREADS=1, SW_TIMEOUT=3200), result.md.
