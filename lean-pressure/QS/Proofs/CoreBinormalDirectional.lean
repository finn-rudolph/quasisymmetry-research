module

public import QS.Proofs.CoreBinormalCross
import QS.Proofs.CoreVariationRows
import QS.Lib.Vector3
import QS.Proofs.CoreVariationLaplace
import QS.Proofs.CoreVariationSecond
import Mathlib.Analysis.InnerProductSpace.Calculus

/-! The second uniform estimate of X154 (14), first as a vanishing test. -/

public section
namespace QS.CoreBinormal

open scoped ContDiff Topology
open Filter Set QS.CoreVariation
variable {x o e : E3} {W Γ : Set E3} {X Y B K : E3 → E3} {p Ψ f : E3 → ℝ}
    {m d : ℕ} {P : Scan x} {r c : ℝ}

/-- An order-zero quantity has zero symbol through degree m when the m-jet vanishes. -/
theorem Scan.zero_jet (hx : x ∈ W) (hW : IsOpen W)
    (hX : ContDiffOn ℝ ∞ X W) (hY : ContDiffOn ℝ ∞ Y W) (hf : ContDiffOn ℝ ∞ f W)
    (ho : IsLinOrder W 0 X Y f) (hn : P.Reads (jetNorm m X Y) 0) :
    P.Jet W m f ∧ ∀ l : List E3, l.length = m → P.sym f l = 0 := by
  have hv (l : List E3) (hl : l.length ≤ m) := Scan.order_ds_zero hx hW hX hY ho hn
    (l := l) (by omega)
  exact ⟨⟨hx, hW, hf, fun l hl => hv l hl.le, fun l hl => (hv l hl.le).bd⟩,
    fun l hl => (hv l hl.le).eq⟩

theorem scalar_zero_jet (hS : Setting W B K p) (hΓ : IsAxisCircle Γ o e r)
    (hΓW : Γ ⊆ W) (hc : 0 < c) (fr : ∀ x ∈ Γ, IsKernelFrame B K p Ψ o e r c x)
    (hx : x ∈ Γ) (hn : P.Reads (jetNorm (d+3) (varU B K o e) (varV B o e)) 0) :
    P.Jet W (d+4) (varu B K p o e) ∧
    ∀ l : List E3, l.length = d+4 → P.sym (varu B K p o e) l = 0 := by
  obtain ⟨C, -, hC⟩ := scalar_estimate hS hΓ hΓW hc fr d
  have hb (l : List (Fin 3)) (hl : l.length = d+4) :
      P.Bounded (pds l (varu B K p o e)) := by
    apply Scan.Reads.bd (a := 0)
    refine hn.of_le (C := C) ?_
    filter_upwards [hC.filter_mono (nhds_le_nhdsSet hx)] with y hy
    rw [abs_of_nonneg (jetNorm_nonneg _)]
    exact hy l hl
  have hs := hS.varu_smooth o e
  refine ⟨⟨hΓW hx, hS.isOpen, hs, ?_, ?_⟩, scalar_vanish hS (hΓW hx) hΓ hx (fr x hx) hc hn hb⟩
  · intro l hl
    exact Scan.order_ds_zero (hΓW hx) hS.isOpen (hS.varU_smooth o e)
      (hS.varV_smooth o e) (hS.varu_order o e) hn (by omega)
  · intro l hl
    exact Scan.bounded_ds (hΓW hx) hS.isOpen hs l fun j hj => hb j (hj.trans hl)

/-- No top derivative of the unknown vector fields is estimated by commuting
past a variable coefficient. The commutator itself uses just m derivatives. -/
theorem rawL_vanish (hS : Setting W B K p) (hΓ : IsAxisCircle Γ o e r)
    (hΓW : Γ ⊆ W) (hc : 0 < c) (fr : ∀ x ∈ Γ, IsKernelFrame B K p Ψ o e r c x)
    (hx : x ∈ Γ) (hn : P.Reads (jetNorm (d+3) (varU B K o e) (varV B o e)) 0)
    (k : Fin 3) {l : List E3} (hl : l.length = d+3) :
    P.Reads (dirB (rawL B p) (ds l (comp (varU B K o e) k))) 0 := by
  have hxW := hΓW hx
  have hW := hS.isOpen
  have hX := hS.varU_smooth o e
  have hY := hS.varV_smooth o e
  obtain ⟨hz, hz0⟩ := Scan.zero_jet hxW hW hX hY (contDiffOn_comp hX k) (IsLinOrder.compX k) hn
  apply hz.commute_zero (rawL_smooth hS) hl (fun v _ s hs => hz0 _ hs)
  have hC := Scan.order_ds_zero hxW hW hX hY (cross_order hS o e k) hn
    (l := l) (by omega)
  let A := fun y => cross (unitVec k) (B y)
  have hA : ContDiffOn ℝ ∞ A W := contDiffOn_cross contDiffOn_const hS.field_smooth
  have he := ds_add hW hxW (contDiffOn_dirB hW (rawL_smooth hS) hz.smooth)
    (contDiffOn_dirB hW hA (hS.varu_smooth o e)) l
  obtain ⟨hu, hu0⟩ := scalar_zero_jet hS hΓ hΓW hc fr hx hn
  have hh := hu.dir hA hl
  rw [hu0 _ (by simp [hl])] at hh
  have hres := (hC.congr he).sub hh
  rw [sub_zero] at hres
  exact hres.congr (.of_forall fun y => by ring)

theorem Scan.Reads.abs (h : P.Reads (fun y => |f y|) 1) (h0 : P.Reads f 0) : False :=
  one_ne_zero (h.unique h0.abs_zero)

theorem finite_uniform {ι : Type*} [Fintype ι] (F : ι → E3 → ℝ) (hf : ∀ y, 0 ≤ f y)
    (h : ∀ i, ∃ C : ℝ, 0 < C ∧ ∀ᶠ y in 𝓝ˢ Γ, |F i y| ≤ C * f y) :
    ∃ C : ℝ, 0 < C ∧ ∀ᶠ y in 𝓝ˢ Γ, ∀ i, |F i y| ≤ C * f y := by
  choose C hC hle using h
  have hn (i : ι) (_ : i ∈ Finset.univ) := (hC i).le
  refine ⟨1 + ∑ i, C i, add_pos_of_pos_of_nonneg zero_lt_one (Finset.sum_nonneg hn), ?_⟩
  filter_upwards [eventually_all.mpr hle] with y hy i
  exact (hy i).trans (mul_le_mul_of_nonneg_right
    ((Finset.single_le_sum hn (Finset.mem_univ i)).trans (le_add_of_nonneg_left zero_le_one))
    (hf _))

end QS.CoreBinormal
