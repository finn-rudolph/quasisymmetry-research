module

public import QS.Proofs.ZeroJoinFixedData

/-! Algebra of normalized limits along a moving point in the slab. -/

@[expose] public section

namespace QS.Meridian.Fixed.Scale

open Set Filter Topology
open scoped ContDiff

structure Inv (b : Scale) (g : E3 → ℝ) : Prop where
  smooth : ContDiffOn ℝ ∞ g b.U
  eq : ∀ x ∈ b.U, ∀ φ, g (rotatePoint b.f.o b.f.e φ x) = g x

variable {b : Scale} {g j : E3 → ℝ}

theorem Inv.mul (hg : b.Inv g) (hj : b.Inv j) : b.Inv (fun z => g z * j z) :=
  ⟨hg.smooth.mul hj.smooth, fun z hz φ => congrArg₂ (· * ·) (hg.eq z hz φ) (hj.eq z hz φ)⟩

theorem Inv.neg (hg : b.Inv g) : b.Inv (fun z => -g z) :=
  ⟨hg.smooth.neg, fun z hz φ => congrArg Neg.neg (hg.eq z hz φ)⟩

theorem Inv.add (hg : b.Inv g) (hj : b.Inv j) : b.Inv (fun z => g z + j z) :=
  ⟨hg.smooth.add hj.smooth, fun z hz φ => congrArg₂ (· + ·) (hg.eq z hz φ) (hj.eq z hz φ)⟩

theorem Inv.inv (hg : b.Inv g) (hne : ∀ z ∈ b.U, g z ≠ 0) : b.Inv (fun z => (g z)⁻¹) :=
  ⟨hg.smooth.inv hne, fun z hz φ => congrArg (fun u : ℝ => u⁻¹) (hg.eq z hz φ)⟩

theorem Inv.X (hg : b.Inv g) : b.Inv (along b.f.X g) :=
  ⟨b.reg.smooth_along b.reg.smooth_X hg.smooth, fun _ hz =>
    b.reg.inv_along hg.smooth hg.eq hz (b.reg.equiv_X hz)⟩

variable (b) in
theorem const (a : ℝ) : b.Inv (fun _ => a) := ⟨contDiffOn_const, fun _ _ _ => rfl⟩

section
variable (b)

theorem rho : b.Inv b.f.ρ := ⟨b.reg.smooth_rho, fun z _ => b.reg.inv_rho z⟩
theorem ell : b.Inv b.f.ℓ := ⟨b.reg.smooth_ell, fun _ hz => b.reg.inv_ell hz⟩
theorem speed : b.Inv b.f.b := ⟨b.reg.smooth_b, fun _ hz => b.reg.inv_b hz⟩
theorem pair : b.Inv b.f.A :=
  ⟨b.reg.smooth_A, fun z _ φ => congrArg b.f.pair (b.reg.invariant z φ)⟩
theorem pitch : b.Inv b.f.pitch := ⟨b.reg.smooth_omega, fun _ hz => b.reg.inv_pitch hz⟩
theorem bigL : b.Inv b.f.L := ⟨b.reg.smooth_L, fun _ hz => b.reg.inv_L hz⟩
theorem eta : b.Inv b.f.η := b.bigL.mul b.pitch
theorem Iprime : b.Inv b.f.Iprime := ⟨b.reg.smooth_Iprime, fun _ hz => b.reg.inv_Iprime hz⟩
theorem k : b.Inv b.f.k := ⟨b.reg.smooth_k, fun _ hz => b.reg.inv_k hz⟩
theorem q : b.Inv b.f.q := ⟨b.reg.smooth_q, fun _ hz => b.reg.inv_q hz⟩
theorem t : b.Inv b.f.t := ⟨b.reg.smooth_t, fun _ hz => b.reg.inv_t hz⟩
theorem z : b.Inv b.f.z := ⟨b.reg.smooth_z, fun _ hz => b.reg.inv_z hz⟩

end

namespace Pick

structure Seen (p : b.Pick) (g : E3 → ℝ) (a : ℂ) : Prop where
  smooth : ContDiffOn ℝ ∞ g b.U
  lim : Tendsto (fun ε => b.m g ε (p.x ε)) b.filt (𝓝 a)

variable {p : b.Pick} {r c : ℂ}

theorem Seen.congr (hg : p.Seen g r) (he : ∀ z ∈ b.U, g z = j z) (ha : r = c) :
    p.Seen j c := by
  subst c
  refine ⟨hg.smooth.congr (fun z hz => (he z hz).symm), hg.lim.congr' ?_⟩
  exact p.loc.mono fun ε hε => coeff_congr b.reg hε (fun {z} hz => he z hz)

theorem Seen.add (hg : p.Seen g r) (hj : p.Seen j c) :
    p.Seen (fun z => g z + j z) (r+c) := by
  refine ⟨hg.smooth.add hj.smooth, (hg.lim.add hj.lim).congr' ?_⟩
  exact p.loc.mono fun ε hε => (coeff_add b.reg hε hg.smooth hj.smooth).symm

theorem Seen.mul (hg : p.Seen g r) (hj : b.Inv j) :
    p.Seen (fun z => j z * g z) ((j p.point : ℂ) * r) := by
  refine ⟨hj.smooth.mul hg.smooth,
    (((Complex.continuous_ofReal.tendsto _).comp (p.eval hj.smooth.continuousOn)).mul
      hg.lim).congr' ?_⟩
  exact p.loc.mono fun ε hε => (coeff_mul (hj.eq _ hε)).symm

theorem Seen.neg (hg : p.Seen g r) : p.Seen (fun z => -g z) (-r) :=
  (hg.mul (b.const (-1))).congr (by intros; simp) (by simp)

theorem Seen.sub (hg : p.Seen g r) (hj : p.Seen j c) : p.Seen (fun z => g z - j z) (r-c) :=
  (hg.add hj.neg).congr (by intros; simp [sub_eq_add_neg]) (by simp [sub_eq_add_neg])

theorem Seen.R (hg : p.Seen g r) : p.Seen (along b.f.R g) (freq b.n * r) := by
  refine ⟨b.reg.smooth_along b.f.smooth_R.contDiffOn hg.smooth,
    (tendsto_const_nhds.mul hg.lim).congr' ?_⟩
  exact p.loc.mono fun ε hε => (coeff_R b.reg hg.smooth hε b.hn).symm

theorem Seen.Tdir (hg : p.Seen (along b.f.T g) r) (hs : ContDiffOn ℝ ∞ g b.U) :
    Tendsto (fun ε => dir b.f.T (b.m g ε) (p.x ε)) b.filt (𝓝 r) :=
  hg.lim.congr' <| p.loc.mono fun _ hε => (coeff_dir b.reg hs hε (b.reg.equiv_T hε)).symm

theorem Seen.Xdir (hg : p.Seen (along b.f.X g) r) (hs : ContDiffOn ℝ ∞ g b.U) :
    Tendsto (fun ε => dir b.f.X (b.m g ε) (p.x ε)) b.filt (𝓝 r) :=
  hg.lim.congr' <| p.loc.mono fun _ hε => (coeff_dir b.reg hs hε (b.reg.equiv_X hε)).symm

variable (p)

theorem seen (i : Fin 6) : p.Seen (b.y i) (p.val (b.y i)) :=
  ⟨b.smooth i, p.lim_field i⟩

theorem a : p.Seen (b.f.a b.v) (p.val (b.f.a b.v)) := p.seen 0
theorem d : p.Seen (b.f.d b.v) (p.val (b.f.d b.v)) := p.seen 1
theorem u : p.Seen (b.f.u b.v) (p.val (b.f.u b.v)) := p.seen 2
theorem w : p.Seen (along b.f.X (b.f.a b.v)) (p.val (along b.f.X (b.f.a b.v))) := p.seen 3
theorem h : p.Seen b.H (p.val b.H) := p.seen 4
theorem weighted : p.Seen (fun z => b.f.A z * along b.f.X (b.f.u b.v) z)
    (p.val (fun z => b.f.A z * along b.f.X (b.f.u b.v) z)) := p.seen 5

end Pick
end QS.Meridian.Fixed.Scale
