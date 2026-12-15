module

public import QS.Lib.PressureQuarticKeyLemmas
import Mathlib.Algebra.MvPolynomial.CommRing
import Mathlib.RingTheory.MvPolynomial.Homogeneous
import Mathlib.Tactic.IntervalCases
import QS.Lib.PressureFastKey

/-! Form the top homogeneous part from the individual axial coefficients.
This lets the degree-five Euler pivot reuse all six pressure entries
already calculated for the degree-four rows. -/

@[expose] public section

namespace QS.Quartic.Tables

open QS.Cert PressureInput PressureQuartic MvPolynomial

noncomputable section

variable {x : ℕ → ℝ → ℝ} {J : Set ℝ} {n : ℕ} {t : OTab} {f : Pressure.Poly}

theorem grade {m : ℕ}
    (h : ∀ i, i ≤ m → Rep x J B (Pressure.axial (Pressure.coeff f i (m-i))) (coeffO i (m-i) t)) :
    Rep x J n (Pressure.degreePart f m) (hcO m t) := by
  rcases t with _ | ⟨N,T⟩
  · simp [Rep, hcO]
  · change Rep x J n _ (some (N,hcT m T))
    simp only [Rep, TEq]
    intro l hl i j _
    rw [coeff_C_mul, Pressure.degreePart, evl_hc, coeff_hc_key, coeff_tpoly_hcT]
    split_ifs with hij
    · rw [coeff_tpoly, coeff_evl]
      obtain rfl : j = m - i := by omega
      exact val_of_rep_coeffO (h i (by omega)) l hl
    · rw [mul_zero]

def batch (N : ℕ) (a b c d e : Table) : OTab :=
  some (N,[((0,4),lookT a 0 0), ((1,3),lookT b 0 0), ((2,2),lookT c 0 0),
    ((3,1),lookT d 0 0), ((4,0),lookT e 0 0)])

theorem batch_rep {N : ℕ} {a b c d e : Table}
    (ha : Rep x J B (Pressure.axial (Pressure.coeff f 0 4)) (some (N,a)))
    (hb : Rep x J B (Pressure.axial (Pressure.coeff f 1 3)) (some (N,b)))
    (hc : Rep x J B (Pressure.axial (Pressure.coeff f 2 2)) (some (N,c)))
    (hd : Rep x J B (Pressure.axial (Pressure.coeff f 3 1)) (some (N,d)))
    (he : Rep x J B (Pressure.axial (Pressure.coeff f 4 0)) (some (N,e))) :
    Rep x J n (Pressure.degreePart f 4) (hcO 4 (batch N a b c d e)) := by
  apply grade
  intro i hi
  interval_cases i <;>
    simp [coeffO, batch, lookT] <;> apply rep_axial
  · simpa [lookT] using ha.axial_val
  · simpa [lookT] using hb.axial_val
  · simpa [lookT] using hc.axial_val
  · simpa [lookT] using hd.axial_val
  · simpa [lookT] using he.axial_val

theorem degree_shifts (s : Fin 2) (f : Pressure.Poly) (n : ℕ) :
    Pressure.degreePart (X s * f) (n+1) = X s * Pressure.degreePart f n := by
  ext e
  simp only [Pressure.degreePart, coeff_homogeneousComponent, coeff_X_mul']
  by_cases he : s ∈ e.support
  · have hle : Finsupp.single s 1 ≤ e := by
      rw [Finsupp.single_le_iff]
      exact Nat.one_le_iff_ne_zero.mpr (Finsupp.mem_support_iff.mp he)
    have eq : (e - Finsupp.single s 1).degree + 1 = e.degree := by
      conv => rhs; rw [← tsub_add_cancel_of_le hle]
      rw [map_add, Finsupp.degree_single]
    simp only [he, ite_true, show e.degree = n+1 ↔ (e-Finsupp.single s 1).degree = n by omega]
  · simp [he]

theorem grade_euler {m : ℕ} {d : PressureData} {Y : Pressure.Triple} {u v : OTab}
    (hu : Rep x J m (Pressure.degreePart (Pressure.Pu d Y) n) u)
    (hv : Rep x J m (Pressure.degreePart (Pressure.Pv d Y) n) v) :
    Rep x J (m+1) (Pressure.degreePart (Pressure.euler d Y) (n+1))
      (addO (shiftUO u) (shiftVO v)) := by
  have he : Pressure.degreePart (Pressure.euler d Y) (n+1) =
      Pressure.u * Pressure.degreePart (Pressure.Pu d Y) n +
      Pressure.v * Pressure.degreePart (Pressure.Pv d Y) n := by
    unfold Pressure.euler Pressure.u Pressure.v
    rw [← degree_shifts, ← degree_shifts]
    exact map_add _ _ _
  rw [he]
  exact rep_add (rep_shiftU hu) (rep_shiftV hv)

end

end QS.Quartic.Tables
