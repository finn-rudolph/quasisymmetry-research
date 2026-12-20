STATUS 13:30 | now: reading sources, designing the analytic Cauchy lemma; waiting for M313's interface | since last: start | next: merge M313 interface, write proof.md, Lean skeleton in QS/Lib/
# M312 notes

Lane (i) of the vacuum-collar pair: analytic existence for the vacuum Grad–Shafranov Cauchy problem on an off-axis
circle (ψ = 0, ∂ₙψ = R). Partner M313 (geometry) owns the interface definition.

- Only smoothness is needed downstream (`IsEquilibrium.field_smooth : ContDiffOn ℝ ∞`), so the existence lemma may
  conclude `ContDiffOn ℝ ∞` (analytic is stronger and fine).
