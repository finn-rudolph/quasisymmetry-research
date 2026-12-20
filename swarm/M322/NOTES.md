STATUS 16:21 | now: kappa_force_jet (A.1–A.2, D(Bκ)=0 on join) | since last: kappa_rotation_jet PROVED; merged origin/swarm; INBOX read (work until ~18:04) | next: A.1 vertical force balance on known side + Cl + L0

# M322 notes

## Plan
* meridian_closure: expose J1's meridian curve (x' = 2q, q' = c'(x), z' = -U, bounded z) as a public
  lemma in `IsodynamicJoinGeometry.lean`; planar_arc + planar_close give an arc t₁ < t₂ from a to b with
  z(t₁) = z(t₂); on the arc θ(t) = arccos((2x - a - b)/(b - a)) has θ' = -|P|√(x - x₀); change of
  variables (`integral_comp_mul_deriv''`) turns ∫ U(x(t)) dt = z(t₁) - z(t₂) = 0 into closureIntegral = 0.
* profile_row_middle: split into the pointwise algebra (B.2, B.3, proved) and the geometric 1-jet facts
  (L0, A) as named lemmas.

## 15:55 Step A split
* `kappa B Z s o e Q y = f/x + Q(s) x/2` (M286 κ, with P(Ψ) = Q(s)).
* OPEN `kappa_normal_const`: ∃ Q, Q t₀ = P ∧ DifferentiableAt Q t₀ ∧ ∃ K₁, on S₀ ⟨∇κ, G⟩ = K₁ |G|² (A.5: Xκ = K₁).
* PROVED `first_integral_jet_of_flat` from it: A.3 (κ = K on S₀ from J1's ⟨G,∇ρ⟩ = ρU), ∇κ = K₁ w ∇s via
  `gradient_eq_smul_of_const`, A.6 by differentiating x κ = f + Q(s) x²/2 near y. K₁ as is, P₁ = Q'(t₀)/w.

## 16:10 A.4–A.5 proved (new module IsodynamicJoinShearKappa)
* `kappa_normal_const_of_jets`: m = ∇s/|∇s|², ψ = Dκ m. Dψ(W) = D(Wκ)(m) + c[Ds(Dm W) − Ds(DW m)] (sym D²κ,
  Dκ = c Ds on S₀ by A.3), Ds(Dm W) = Ds(DW m) (Ds m ≡ 1, Ds W ≡ 0, sym D²s), W = B, Z.
  ξ ⊥ ∇s ⇒ ξ ∈ span(B, Z) (cross identity) ⇒ Dψ = 0 on T S₀ ⇒ ψ const through the chart.
* OPEN `kappa_force_jet` (A.1–A.2): ∃ Q C² at t₀, Q t₀ = P, D(Bκ) = 0 on S₀.
* OPEN `kappa_rotation_jet`: ∀ Q C² at t₀, D(Zκ) = 0 on S₀ (Z = R and s R-invariant on the known side, Cl).
* `kappa_normal_const` (Profile) now proved from these.

## 16:21 kappa_rotation_jet proved
* On U₋ = V ∩ {s < t₀}: Z = R (hknown), Df(Z) = 0 (`fderiv_flux_Z_eq_zero`: G = w(s)∇s ⇒ DG symmetric;
  ⟨G,Z⟩ ≡ 0 differentiated along r⊥, DZ r⊥ = e × r⊥ = R = Z; ⟨Z, e⟩ = 0), Dx(Z) = 2⟨r⊥, R⟩ = 0, Ds(Z) = 0.
  So Zκ = 0 on O ∩ U₋, D(Zκ) = 0 there; D(Zκ) continuous at y; limit along t ↦ X t u, t ↑ t₀.
* Only open lemma now: `kappa_force_jet` (A.1–A.2).
