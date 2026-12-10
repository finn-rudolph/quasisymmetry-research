module

public import QS.Defs.Places
public import Mathlib.FieldTheory.IntermediateField.Adjoin.Algebra
import Mathlib.Algebra.CharP.Algebra
import QS.Proofs.Places
import QS.Lib.CertChart
import Mathlib.RingTheory.AlgebraicIndependent.TranscendenceBasis

namespace QS.TStar

public theorem toFF_inv_position (I : Ideal ChartRing) [I.IsPrime] (j : Fin 3) :
    toFF I (proj (xi j)) = (toFF I (coord (position j)))⁻¹ := by
  have h := congrArg (toFF I) (Cert.coord_mul_inv j)
  rw [map_mul, map_one] at h
  exact eq_inv_of_mul_eq_one_right h

private theorem fractionField_le {A F : Type*} [CommRing A] [IsDomain A] [Field F]
    [Algebra A F] [IsFractionRing A F] (K : Subfield F) (h : ∀ a : A, algebraMap A F a ∈ K)
    (f : F) : f ∈ K := by
  obtain ⟨a, b, _, rfl⟩ := IsFractionRing.div_surjective A f
  exact K.div_mem (h a) (h b)

set_option backward.isDefEq.respectTransparency false in
public theorem functionField_generated_by_coords (I : Ideal ChartRing) [I.IsPrime]
    (K : IntermediateField ℂ (FunctionField I)) (h : ∀ i, toFF I (coord i) ∈ K) : K = ⊤ := by
  have poly (p : Poly) : toFF I (proj p) ∈ K := by
    induction p using MvPolynomial.induction_on with
    | C c =>
      change toFF I (proj (algebraMap ℂ Poly c)) ∈ K
      rw [AlgHom.commutes]
      exact K.algebraMap_mem c
    | add a b ha hb => simpa using K.add_mem ha hb
    | mul_X a i ha =>
      rw [map_mul, map_mul]
      apply K.mul_mem ha
      cases i with
      | inl j => exact h j
      | inr j => exact toFF_inv_position I j ▸ K.inv_mem (h (position j))
  apply top_unique
  intro y _
  apply fractionField_le (A := ChartRing ⧸ I) K.toSubfield _ y
  intro a
  obtain ⟨b, rfl⟩ := Ideal.Quotient.mk_surjective a
  obtain ⟨p, rfl⟩ := Ideal.Quotient.mkₐ_surjective ℂ relations b
  exact poly p

private theorem sum_mem_after_filter {F α : Type*} [Field F] (K : Subfield F) (w : α → F)
    (isException : α → Bool) (l : List α) (h : ∀ a ∈ l, isException a = false → w a ∈ K) :
    (l.map w).sum - ((l.filter isException).map w).sum ∈ K := by
  induction l with
  | nil => simp
  | cons a l ih =>
    have tailMem := ih (fun b hb => h b (.tail a hb))
    cases he : isException a with
    | true => simpa [he, add_sub_add_left_eq_sub] using tailMem
    | false =>
      simpa [he, add_sub_assoc] using K.add_mem (h a (.head _) he) tailMem

/-- The u component is monic linear in η, and all its other terms involve only the other
six coordinates and their position inverses. -/
public theorem eta_mem_of_Du (k : Constants ℂ) (I : Ideal ChartRing) [I.IsPrime]
    (K : IntermediateField ℂ (FunctionField I))
    (hc : ∀ i, i ≠ Coord.eta → toFF I (coord i) ∈ K)
    (hu : toFF I (D k (coord .u)) ∈ K) : toFF I (coord .eta) ∈ K := by
  let : CharZero (FunctionField I) := charZero_of_injective_algebraMap (algebraMap ℂ _).injective
  let π := toFF I
  let z := π ∘ Cert.chartSymbols k
  have rat (q : ℚ) : π (algebraMap ℚ ChartRing q) = algebraMap ℚ (FunctionField I) q := by
    simp [π, toFF]
  have hz (i : Fin 24) (hi : i ≠ 6) : z i ∈ K := by
    have hconst (b : ℂ) : π (algebraMap ℂ ChartRing b) ∈ K := K.algebraMap_mem b
    have hinv (j : Fin 3) : π (proj (xi j)) ∈ K := by
      rw [show π (proj (xi j)) = _ from toFF_inv_position I j]
      apply K.inv_mem
      apply hc
      fin_cases j <;> decide
    fin_cases i
    · exact hc .t (by decide)
    · exact hc .c (by decide)
    · exact hc .d (by decide)
    · exact hc .a (by decide)
    · exact hc .u (by decide)
    · exact hc .v (by decide)
    · exact False.elim (hi rfl)
    · exact hinv 0
    · exact hinv 1
    · exact hinv 2
    · exact hconst k.dl
    · exact hconst k.hF
    · exact hconst k.hFF
    · exact hconst k.hFFF
    · exact hconst k.hFFFF
    · exact hconst k.omF
    · exact hconst k.omG
    · exact hconst k.lFF
    · exact hconst k.lFG
    · exact hconst k.lGG
    · exact hconst k.mFFF
    · exact hconst k.mFFG
    · exact hconst k.mFGG
    · exact hconst k.mGGG
  let w (m : ℤ × ℕ) := (m.1 : FunctionField I) * ((factors m.2).map z).prod
  let exc (m : ℤ × ℕ) := (factors m.2).contains 6
  have hcheck : Data.D_u_terms0.filter exc = [(32,7)] := by decide +kernel
  have hf : factors 7 = [6] := by decide +kernel
  have hrest := sum_mem_after_filter K.toSubfield w exc Data.D_u_terms0 (fun m _ he => by
    apply K.mul_mem (intCast_mem K m.1)
    apply list_prod_mem
    intro v hv
    obtain ⟨j, hj, rfl⟩ := List.mem_map.mp hv
    apply hz
    rintro rfl
    simp [exc, hj] at he)
  rw [hcheck] at hrest
  change (Data.D_u_terms0.map w).sum - ([(32,7)].map w).sum ∈ K at hrest
  have hexc : ([(32,7)].map w).sum = 32 * π (coord .eta) := by
    simp only [List.map_cons, List.map_nil, List.sum_cons, List.sum_nil, add_zero, w, hf,
      List.prod_cons, List.prod_nil, mul_one]
    rfl
  rw [hexc] at hrest
  rw [Cert.D_coord, map_mul, Cert.numerator_map] at hu
  change π (algebraMap ℚ ChartRing (1 / 32)) * ((Data.D_u_terms0.map w).sum + 0) ∈ K at hu
  rw [rat, add_zero] at hu
  have hinv : (32 : FunctionField I) * algebraMap ℚ (FunctionField I) (1 / 32) = 1 := by norm_num
  have hsum := K.mul_mem (show (32 : FunctionField I) ∈ K from natCast_mem K 32) hu
  rw [← mul_assoc, hinv, one_mul] at hsum
  have hη := K.sub_mem hsum hrest
  rw [sub_sub_cancel] at hη
  simpa [mul_div_cancel_left₀, show (32 : FunctionField I) ≠ 0 by norm_num] using K.div_mem hη (show (32 : FunctionField I) ∈ K from natCast_mem K 32)

/-- A differential intermediate field containing the curvature parameter and one slope
contains all seven coordinates of the chart. -/
public theorem differentialField_of_t_a (k : Constants ℂ) (hdl : k.dl ≠ 0)
    (I : Ideal ChartRing) [I.IsPrime] (K : IntermediateField ℂ (FunctionField I))
    (closed : ∀ f, toFF I f ∈ K → toFF I (D k f) ∈ K)
    (ht : toFF I (coord .t) ∈ K) (ha : toFF I (coord .a) ∈ K) : K = ⊤ := by
  let : CharZero (FunctionField I) := charZero_of_injective_algebraMap (algebraMap ℂ _).injective
  let π := toFF I
  change π (coord .t) ∈ K at ht
  change π (coord .a) ∈ K at ha
  have hcst (b : ℂ) : π (algebraMap ℂ ChartRing b) ∈ K := K.algebraMap_mem b
  have hunit (i : Fin 3) : π (coord (position i)) ≠ 0 := by
    have h := congrArg π (Cert.coord_mul_inv i)
    rw [map_mul, map_one] at h
    exact left_ne_zero_of_mul (h ▸ one_ne_zero)
  have tn : π (coord .t) ≠ 0 := hunit 0
  have cn : π (coord .c) ≠ 0 := hunit 1
  have dnonzero : π (coord .d) ≠ 0 := hunit 2
  have dn : π (algebraMap ℂ ChartRing k.dl) ≠ 0 := (map_ne_zero (algebraMap ℂ (FunctionField I))).mpr hdl
  have two : (2 : FunctionField I) ∈ K := natCast_mem K 2
  have hc : π (coord .c) ∈ K := by
    have h := K.sub_mem (K.sub_mem (hcst k.hF) (pow_mem ha 2)) (closed _ ha)
    change _ - π (D k (coord .a)) ∈ K at h
    rw [D_coord_a, map_sub, map_sub, map_pow, sub_sub_cancel, map_mul, map_mul, map_mul,
      map_ofNat] at h
    have hm := K.div_mem h (K.mul_mem (K.mul_mem two (hcst k.dl)) ht)
    rw [mul_div_cancel_left₀ _ (mul_ne_zero (mul_ne_zero (show (2 : FunctionField I) ≠ 0 by norm_num) dn) tn)] at hm
    exact hm
  have hd : π (coord .d) ∈ K := by
    have h := closed _ ht
    change π (D k (coord .t)) ∈ K at h
    rw [D_coord_t, map_mul, map_sub, map_mul, map_ofNat, map_sub, map_add, map_mul] at h
    have hs := K.div_mem h ht
    rw [mul_div_cancel_left₀ _ tn] at hs
    have hp := K.add_mem hs (K.mul_mem (hcst k.dl) ht)
    rw [sub_add_cancel] at hp
    have hh := K.div_mem hp two
    rw [mul_div_cancel_left₀ _ (by norm_num)] at hh
    simpa using K.sub_mem (K.add_mem hh ha) hc
  have hσ : π (sigma k) ∈ K := by
    simpa only [sigma, map_add, map_mul, map_ofNat, map_sub] using
      K.add_mem (K.mul_mem (hcst k.dl) ht) (K.mul_mem two (K.sub_mem hc hd))
  have hu : π (coord .u) ∈ K := by
    have h := K.div_mem (closed _ hc) hc
    change π (D k (coord .c)) / π (coord .c) ∈ K at h
    rw [D_coord_c, map_mul, map_add, mul_div_cancel_left₀ _ cn] at h
    simpa using K.sub_mem h hσ
  have hv : π (coord .v) ∈ K := by
    have h := K.div_mem (closed _ hd) hd
    change π (D k (coord .d)) / π (coord .d) ∈ K at h
    rw [D_coord_d, map_mul, map_sub, mul_div_cancel_left₀ _ dnonzero] at h
    simpa using K.add_mem h hσ
  have hcoords (i : Coord) (hi : i ≠ .eta) : π (coord i) ∈ K := by
    cases i <;> first | exact ht | exact hc | exact hd | exact ha | exact hu | exact hv | contradiction
  apply functionField_generated_by_coords I K
  intro i
  by_cases hi : i = .eta
  · subst i
    exact eta_mem_of_Du k I K hcoords (closed _ hu)
  exact hcoords i hi

end QS.TStar
