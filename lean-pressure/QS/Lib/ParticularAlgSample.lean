module

public import QS.Lib.ParticularAlgAxis
public import QS.Lib.ParticularAlgJoint
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

@[expose] public section

namespace QS.ParticularAlg.Signed

open LaurentSeries

noncomputable section

variable {V : ValuationSubring Germ} {F : Type} [Field F]
  {φ : F →+* IsLocalRing.ResidueField V} {x y : Germ} {a b : F}

/-- We only need a subfield of the residue field to carry the
boundary derivation. -/
def Sample (φ : F →+* IsLocalRing.ResidueField V) (x : Germ) (a : F) :=
  ∃ h : x ∈ V, IsLocalRing.residue V ⟨x,h⟩ = φ a

namespace Sample

theorem bound (h : Sample φ x a) : V.valuation x ≤ 1 :=
  (V.valuation_le_one_iff _).mpr h.choose

theorem same (h : Sample φ x a) (g : Sample φ y b) (e : a = b) :
    Near V.valuation x y := by
  obtain ⟨hx,h⟩ := h
  obtain ⟨hy,g⟩ := g
  refine ⟨V.valuation_le_one ⟨x,hx⟩, ?_⟩
  apply V.mem_nonunits_iff.mp
  apply (V.coe_mem_nonunits_iff (a := (⟨x,hx⟩:V)-⟨y,hy⟩)).mpr
  rw [← IsLocalRing.residue_eq_zero_iff,map_sub,h,g,e,sub_self]

theorem add (h : Sample φ x a) (g : Sample φ y b) : Sample φ (x+y) (a+b) := by
  obtain ⟨hx,h⟩ := h
  obtain ⟨hy,g⟩ := g
  exact ⟨add_mem hx hy, (map_add (IsLocalRing.residue V) ⟨x,hx⟩ ⟨y,hy⟩).trans
    (by rw [h,g,map_add])⟩

theorem sub (h : Sample φ x a) (g : Sample φ y b) : Sample φ (x-y) (a-b) := by
  obtain ⟨hx,h⟩ := h
  obtain ⟨hy,g⟩ := g
  exact ⟨sub_mem hx hy, (map_sub (IsLocalRing.residue V) ⟨x,hx⟩ ⟨y,hy⟩).trans
    (by rw [h,g,map_sub])⟩

theorem two (φ : F →+* IsLocalRing.ResidueField V) : Sample φ 2 2 :=
  ⟨ofNat_mem V 2, (map_ofNat (IsLocalRing.residue V) 2).trans (map_ofNat φ 2).symm⟩

end Sample

open Joint Speed Tilt

variable {k p T j : Germ}

def rotation (p T j : Germ) := -j*(spin p T*p⁻¹)/norm p T

structure Sheet (V : ValuationSubring Germ) (k p T j : Germ) (F : Type)
    [Field F] where
  φ : F →+* IsLocalRing.ResidueField V
  δ : Derivation ℤ F F
  Y : F
  B : F
  S : F
  y : Sample φ (k^2/(4*norm p T)) Y
  b : Sample φ (rotation p T j) B
  equations : Axis δ B S Y

variable [CharZero F]

theorem Sheet.choice (h : Sheet V k p T j F) :
    ∃ e : Germ, Fixed e ∧ e+1/4 ≠ 3 ∧
      Near V.valuation (rotation p T j) (2 + e*k^2/norm p T) := by
  let _ := charZero_of_injective_algebraMap (algebraMap ℂ Germ).injective
  have hf := fixed_div (show Fixed 1 from by simp [Fixed]) (fixed_num 4)
  have h₂ := Sample.two h.φ
  rcases h.equations.slopes with he | he | he
  · exact ⟨0,by simp [Fixed],by norm_num,by simpa using h.b.same h₂ he⟩
  · refine ⟨1/4,hf,by norm_num,?_⟩
    rw [show 2+1/4*k^2/norm p T = 2+k^2/(4*norm p T) by rw [div_mul_eq_div_div]; ring]
    exact h.b.same (h₂.add h.y) he
  · refine ⟨-(1/4),by rw [Fixed,map_neg,show relative 1 (1/4) = 0 from hf, neg_zero],by norm_num,?_⟩
    rw [show 2+ -(1/4)*k^2/norm p T = 2-k^2/(4*norm p T) by
      rw [div_mul_eq_div_div]; ring]
    exact h.b.same (h₂.sub h.y) he

theorem Sheet.contact (h : Sheet V k p T j F) (v : Pole k x V)
    (hs : Sign j) (hp : 1 < V.valuation p)
    (hx : Near V.valuation (x*p⁻¹) 0) (ht : Near V.valuation (T*p⁻¹) (-j))
    (hg : norm p T ∈ alg k) (hn : norm p T ≠ 0) :
    ∃ e, Contact V k x p T j e := by
  let _ := charZero_of_injective_algebraMap (algebraMap ℂ Germ).injective
  obtain ⟨e,he,hd,hr⟩ := h.choice
  refine ⟨e,v,hs,he,hd,hp,hx,ht,?_⟩
  have h' := ((hs.fixed.near v).mul (v.base hg)).mul hr
  have h₁ : j*norm p T*rotation p T j = spin p T*p⁻¹ := by
    unfold rotation
    rw [← mul_div_assoc,div_eq_iff hn]
    linear_combination (-norm p T*(spin p T*p⁻¹))*hs.sq
  rw [h₁,show j*norm p T*(2+e*k^2/norm p T) = j*(2*norm p T+e*k^2) by field_simp] at h'
  exact h'

end

end QS.ParticularAlg.Signed
