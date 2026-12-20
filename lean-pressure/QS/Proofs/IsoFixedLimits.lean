module

public import QS.Proofs.IsoFixedData

/-! Algebra of normalized limits along a moving point in the slab. -/

@[expose] public section

namespace QS.Meridian.IsoFixed.Scale

open Set Filter Topology
open scoped ContDiff

open Fixed (coeff_congr coeff_mul coeff_add coeff_dir coeff_R freq dir)

variable {b : Scale} {g j : E3 → ℝ}

noncomputable def e (b : Scale) := along b.f.P (b.f.d b.v)
noncomputable def pe (b : Scale) := along b.f.P b.e
noncomputable def s (b : Scale) := along b.f.X (b.f.u b.v)

theorem invs (b : Scale) : High.Invariants b.f b.U (High.terms b.f) := High.invariants b.reg

theorem invγ (b : Scale) : High.Inv b.f b.U (High.terms b.f).γ :=
  (b.invs.A.mul b.invs.H).mul b.invs.c

theorem pitch (b : Scale) : High.Inv b.f b.U b.f.pitch :=
  ⟨b.reg.smooth_omega, fun _ hz => b.reg.inv_pitch hz⟩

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

theorem Seen.mul (hg : p.Seen g r) (hj : High.Inv b.f b.U j) :
    p.Seen (fun z => j z * g z) ((j p.point : ℂ) * r) := by
  refine ⟨hj.smooth.mul hg.smooth,
    (((Complex.continuous_ofReal.tendsto _).comp (p.eval hj.smooth.continuousOn)).mul
      hg.lim).congr' ?_⟩
  exact p.loc.mono fun ε hε => (coeff_mul (hj.eq _ hε)).symm

theorem Seen.neg (hg : p.Seen g r) : p.Seen (fun z => -g z) (-r) :=
  (hg.mul (j := fun _ => -1) ⟨contDiffOn_const, fun _ _ _ => rfl⟩).congr (by intros; simp) (by simp)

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

noncomputable def yv := p.val (b.f.y b.v)
noncomputable def dv := p.val (b.f.d b.v)
noncomputable def uv := p.val (b.f.u b.v)
noncomputable def ev := p.val b.e
noncomputable def hv := p.val b.H
noncomputable def pv := p.val b.pe

theorem y : p.Seen (b.f.y b.v) p.yv := p.seen 0
theorem d : p.Seen (b.f.d b.v) p.dv := p.seen 1
theorem u : p.Seen (b.f.u b.v) p.uv := p.seen 2
theorem e : p.Seen b.e p.ev := p.seen 3
theorem h : p.Seen b.H p.hv := p.seen 4
theorem pe : p.Seen b.pe p.pv := p.seen 5

theorem val_eq {a : ℂ} (hg : p.Seen g a) : p.val g = a := hg.lim.limUnder_eq

end Pick
end QS.Meridian.IsoFixed.Scale
