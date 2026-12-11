STATUS 10:55 | now: specialize the formal collision pivot on both lines | since last: rebuilt all resumed proofs and connected ThreefoldDominance to six named geometric lemmas | next: finish both collision statements, then return to the boundary derivation and affine cases

## Item 1 plan

1. Compute the relative transcendence degree and obtain a velocity with a pole. Use the nine-row face equations in `VelocityBoundary.proof` and the induced derivation to identify the two conics and two isolated directions. Prop. 1 uses invariance of the boundary component and the logarithmic differential obstruction to reduce the conics to three points. D1 has no certificate for this geometric argument.
2. For centre (0:1:-1), Prop. 2 uses `M152StaticM148Prop2Weights`, `ReductionAccept` and `Closings` with branch soundness. M160 §3 supplies the nine-row substitution E3. The attachment to the actual row combination, the quadratic normal form and the final tangency contradiction need mathematical proofs.
3. For centres (0:0:1) and (0:1:0), Prop. 3 uses `M152StaticM148Prop3Side{1,2}W{1,2,3}{Weights,ReductionAccept,Closings}`. The charts, valuation alternatives, logarithmic residue argument and C4 irreducibility are outside those acceptance statements. Check C4 and the rational obstructions directly when possible.
4. For the isolated directions, Prop. 4 uses the ideal equality in `VelocityBoundary.proof`, pole removal on the complete fibre, and the position tangent plane to obtain a line over the relative algebraic closure. M148 §§5–6 use the induced field to compare line coefficients, bound growth at time infinity and contradict tangency. No D1 certificate supplies the normal form or the second valuation. M164's specialized eliminants concern another route and are unnecessary for M148's field argument.
5. For the collision statements, specialize X125's checked generic affine evaluation to the two lines. Reuse its formal pivot and finite jet arithmetic for the two factor coefficients, and its full axis evaluation for the identities at g=K=0.

There was no INBOX.md at the opening update.

## Resumption at 10:49

The worktree retained ten Lean modules. The build replayed the checked results and built the two-conic orbit lemma. The previously interrupted restriction of the boundary derivation needs an elaboration fix. No X139 inbox was present in the worktree or in the swarm branch at this check. The extended deadline is 14:16. The valuation ring lives on the algebraic closure of the function field. Both the descent of logarithmic derivatives by minimal-polynomial constant term and the stronger divisibility by the chart parameter in the actual valuation ring are available independently.

The top theorem builds. Its six remaining leaves are conic_chart_has_flow (boundary tangency and residue dimension), antidiagonal_weighted_input, axis_weighted_input, exceptional_axis_excluded, affine_velocities_of_algebraic_sum, and affine_direction_excluded. The conic orbit exclusion and descent to the position field, the field differential contradictions for both axis bands, the row combination at the antidiagonal, algebraicity of the corrected sum, transcendence of the affine parameter, and the two directions of the line are now proved. The full chain was checked by lake build QS.Proofs.ThreefoldDominance. Inbox rechecked at 10:55, still absent.
