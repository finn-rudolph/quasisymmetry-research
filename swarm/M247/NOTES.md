STATUS 18:16 | now: done | since last: check.sh PASS on 36235b3; IsLinOrder.bound (O_j ≤ C·jet on compacts) added; result.md written | next: none (lane complete)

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

- `CoreVariationBound.lean`: `jetNorm`, `IsLinOrder.bound` (|O_j| ≤ C·jetNorm j on compact S ⊆ W).

## Status
- check.sh PASS on 36235b3 (about 3 min when the build is cached). result.md written.
- No GAP. No sorry lemmas.
