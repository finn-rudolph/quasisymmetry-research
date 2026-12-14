STATUS 03:40 | now: witness QS.ClosedFrenetCircle_witness | since last: QS.ClosedFrenetCircle.proof complete, axioms propext/choice/Quot.sound only | next: witness, then check.sh
# M195 notes

Plan (shorter route than the source, same mathematics):
- Frame identities on E3 in coordinates: cross_cross, |T×N|², orthonormal decomposition v = <v,T>T + <v,N>N + <v,L>L.
- Frenet: T' = κN, N' = -κT + τL (decomposition), L' = -τN (derivative of cross via a bilinear CLM).
- (τT+κL)' = 0, so <c, γ(s)> = <c, γ(0)> + τ s; periodicity gives τ = 0.
- Then L ≡ e, γ + N/κ ≡ o, y = γ - o satisfies y' = κ e × y. Shared rotation-ODE lemma: y(s) = cos(ωs) y0 + sin(ωs) e×y0
  (energy argument |y - z|² constant).
- Corollary: y = η - o, y' = σ e×y with |σ| = c/r, σ continuous so constant (IVT), rotation ODE, periodicity gives
  ω ∈ ℤ, injectivity gives |ω| = 1.
