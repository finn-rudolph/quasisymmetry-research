module

public import QS.Lib.ThreefoldFibreTiltedEvaluation
public import QS.Lib.ThreefoldFibreQuadratic
import QS.Lib.CertChart
import QS.Proofs.Places
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.LinearCombination

/-! The antidiagonal normal form and the interpretation of the transformed
tables on the actual chart. Unused packed letters may be assigned zero. -/

public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading Cert
noncomputable section
variable {I : Ideal ChartRing} [I.IsPrime]

theorem antidiagonal_normal_form (k : Constants ℂ) (hk : k.dl*k.hF ≠ 0)
    (hs : IsDStable k I) (ht : ¬ ConstMod I (coord .t)) (hb : Algebra.trdeg ℂ (positionField I) = 2)
    (P : InfinityPlace I) (H : ConicCentre P 1 (-1)) :
    let w := planeVelocity I
    Transcendental (positionField I) (w 0) ∧
      ∃ s₁ s₀ m₂ m₁ m₀ : positionField I, m₂ ≠ 0 ∧
        w 1+w 2 = (s₁ : FunctionField I)*w 0+s₀ ∧
        w 1-w 2 = (m₂ : FunctionField I)*(w 0)^2+m₁*w 0+m₀ := by
  let B := positionField I
  let E := FunctionField I
  let w := planeVelocity I
  obtain ⟨⟨s₁,s₀,hsum⟩,m₂,m₁,m₀,hdel⟩ := quadratic_normal_form k (left_ne_zero_of_mul hk)
    hs ht hb (antidiagonal_product_algebraic P H ht hb)
  obtain ⟨h,x,hh,hx,ha,hu,hv⟩ := H.1
  have strip (b₁ b₀ : B) (i j : Fin 3) (sg : ℤ)
      (eq : w i+(sg:E)*w j = (b₁:E)*w 0+b₀) : P.residue (x i)+(sg:_)*P.residue (x j) = 0 := by
    have eq' := congrArg (incl I) eq
    simp only [map_add,map_mul,map_intCast] at eq'
    let f := P.baseMap
    have e : x i+(sg:P.ring)*x j = f b₁*x 0+f b₀*h := by
      apply Subtype.ext
      change (x i : Closure I)+(sg:Closure I)*(x j : Closure I) = incl I (b₁:E)*(x 0 : Closure I)+incl I (b₀:E)*h
      rw [hx,hx,hx]
      change (h : Closure I)*incl I (w i)+(sg:Closure I)*((h:Closure I)*incl I (w j)) =
        incl I (b₁:E)*((h:Closure I)*incl I (w 0))+incl I (b₀:E)*h
      linear_combination (h:Closure I)*eq'
    have er := congrArg P.residue e
    simpa only [map_add,map_mul,map_intCast,ha,hh,mul_zero,zero_add] using er
  letI : CharZero (positionField I) := Algebra.charZero_of_charZero ℂ _
  letI : CharZero (IsLocalRing.ResidueField P.ring) := charZero_of_injective_ringHom P.residueBase.injective
  have hm : m₂ ≠ 0 := by
    intro ez
    rw [ez] at hdel
    have hd : w 1+(-1:ℤ)*w 2 = (m₁:E)*w 0+m₀ := by
      change w 1+((-1:ℤ):E)*w 2 = _
      simpa only [Int.cast_neg,Int.cast_one,neg_one_mul,sub_eq_add_neg,IntermediateField.coe_zero,zero_mul,zero_add] using hdel
    have h' := strip m₁ m₀ 1 2 (-1) hd
    rw [hu,hv] at h'
    norm_num at h'
  refine ⟨?_,s₁,s₀,m₂,m₁,m₀,hm,hsum,hdel⟩
  intro hAlg
  have A := hAlg.isIntegral
  have hreg : velocity I 0 ∈ P.ring := algebraic_mem_valuation P.ring P.base
    ((A.map (IsScalarTower.toAlgHom B E (Closure I))).isAlgebraic)
  have hmem (b : B) : incl I (b : E) ∈ P.ring := P.base b
  have e₁ := congrArg (incl I) hsum
  have e₂ := congrArg (incl I) hdel
  simp only [map_add,map_mul,map_sub,map_pow] at e₁ e₂
  let V := P.ring.toSubring
  have hS : velocity I 1+velocity I 2 ∈ V := e₁.symm ▸ V.add_mem (V.mul_mem (hmem s₁) hreg) (hmem s₀)
  have hM : velocity I 1-velocity I 2 ∈ V := e₂.symm ▸ V.add_mem
    (V.add_mem (V.mul_mem (hmem m₂) (V.pow_mem hreg 2)) (V.mul_mem (hmem m₁) hreg)) (hmem m₀)
  have hhalf : (2:Closure I)⁻¹ ∈ V := by
    have H := hmem ((2:B)⁻¹)
    change (incl I) (((positionField I).val) ((2:B)⁻¹)) ∈ _ at H
    simp only [map_inv₀,map_ofNat] at H
    exact H
  have hU := V.mul_mem hhalf (V.add_mem hS hM)
  have htwo : (2:Closure I) ≠ 0 := by
    letI : CharZero (Closure I) := Algebra.charZero_of_charZero ℂ _
    norm_num
  have U : velocity I 1 ∈ V := by
    convert hU using 1
    field_simp
    ring
  let u : P.ring := ⟨_,U⟩
  have hz : x 1 = h*u := Subtype.ext (hx 1)
  rw [hz,map_mul,hh,zero_mul] at hu
  norm_num at hu

@[expose] def baseAlphabet (k : Constants ℂ) (I : Ideal ChartRing) [I.IsPrime] (j : ℕ) : positionField I :=
  let p := positionParam I
  if hj : j < 24 then
    symbols (p 0) (p 1) (p 2) 0 0 0 0 (p 0)⁻¹ (p 1)⁻¹ (p 2)⁻¹ (algebraMap ℂ _) k ⟨j,hj⟩
  else 0

@[expose] def tiltedPoint {A : Type*} (b : ℕ → A) (a s m e : A) (j : ℕ) : A :=
  if j=3 then a else if j=4 then s else if j=5 then m else if j=6 then e else b j

theorem map_tiltedPoint {A B : Type*} (f : A → B) (b : ℕ → A) (a s m e : A) (j : ℕ) :
    f (tiltedPoint b a s m e j) = tiltedPoint (f ∘ b) (f a) (f s) (f m) (f e) j := by
  unfold tiltedPoint
  split_ifs <;> rfl

abbrev rawPoint (k : Constants ℂ) (I : Ideal ChartRing) [I.IsPrime] (j : ℕ) : FunctionField I :=
  let w := planeVelocity I
  tiltedPoint ((positionField I).val ∘ baseAlphabet k I) (w 0) (w 1+w 2) (w 1-w 2) (toFF I (coord .eta)) j

-- The equality compares all 24 individual chart letters, including the three inverses.
set_option maxHeartbeats 500000 in
theorem actual_letters (k : Constants ℂ) (j : Fin 24) :
    tiltedLetters (ringOps (FunctionField I)) (rawPoint k I) j = toFF I (Cert.chartSymbols k j) := by
  letI : CharZero (FunctionField I) := Algebra.charZero_of_charZero ℂ _
  fin_cases j
  all_goals
    simp [tiltedLetters,ringOps,rawPoint,tiltedPoint,baseAlphabet,Cert.chartSymbols,symbols,toFF_xi,toFF_complex] <;>
    first | rfl | (simp only [planeVelocity,Matrix.cons_val] <;> ring)

theorem raw_value (k : Constants ℂ) (δ : Derivation ℂ (FunctionField I) (FunctionField I))
    (hδ : ∀ g, δ (toFF I g) = toFF I (D k g)) (i : TiltedRow) :
    i.value (rawPoint k I) = match i with
      | .zeroRow => toFF I (row k 0)
      | .sumField => δ (planeVelocity I 1+planeVelocity I 2)
      | .diffField => δ (planeVelocity I 1-planeVelocity I 2)
      | .etaField => δ (toFF I (coord .eta)) := by
  have HH (T : TermTable) : T.eval (tiltedLetters (ringOps (FunctionField I)) (rawPoint k I)) =
      toFF I (proj (specialize k T)) := by
    rw [funext (actual_letters (I := I) k),Cert.proj_specialize,map_mul,Cert.numerator_map]
    change _ * _ = _ * _
    congr 1
  have H (j : Coord) : (fieldTable j).eval (tiltedLetters (ringOps (FunctionField I)) (rawPoint k I)) =
      δ (toFF I (coord j)) := (HH _).trans (by rw [hδ,D,chartDerivation_coord]; rfl)
  cases i with
  | zeroRow => exact HH _
  | sumField => exact (congrArg₂ (·+·) (H .u) (H .v)).trans (map_add δ _ _).symm
  | diffField => exact (congrArg₂ (·-·) (H .u) (H .v)).trans (map_sub δ _ _).symm
  | etaField => exact H .eta

end
end QS.ThreefoldFibreProof
