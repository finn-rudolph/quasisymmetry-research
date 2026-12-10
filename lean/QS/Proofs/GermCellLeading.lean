module

public import QS.Proofs.GermCellFaces
public import QS.Proofs.GermCellState
public import Mathlib.FieldTheory.IsAlgClosed.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith

/-! Normalize the leading coefficient of t and attach a face system to the
Euler jets of any solution expressed in Laurent series. -/

@[expose] public section
namespace QS.GermCell
open ChartCalc LaurentBoundary HahnSeries
noncomputable section

variable {K : Type*} [Field K] [CharZero K] [CharZero (LaurentSeries K)]

theorem exists_scale [IsAlgClosed K] {t : LaurentSeries K} {n : ℤ}
    (he : t.orderTop = n) (hn : 0 < n) : ∃ κ : K, κ ≠ 0 ∧ At κ t n 1 := by
  have hc := coeff_orderTop_ne he
  have hnat : 0 < n.toNat := by omega
  obtain ⟨κ,hκ⟩ := IsAlgClosed.exists_pow_nat_eq (t.coeff n) hnat
  refine ⟨κ, ?_, he.ge, ?_⟩
  · rintro rfl
    rw [zero_pow hnat.ne'] at hκ
    exact hc hκ.symm
  · rw [mul_one, ← hκ, ← zpow_natCast, Int.toNat_of_nonneg hn.le]

theorem bounded_primary_index (z : LaurentSeries K) : ∃ j : ℤ, j ≤ 0 ∧
    (j : WithTop ℤ) ≤ z.orderTop ∧ (j < 0 → z.orderTop = j) := by
  by_cases h : 0 ≤ z.orderTop
  · exact ⟨0, le_rfl, h, fun hj => (lt_irrefl _ hj).elim⟩
  · have hz : z ≠ 0 := by intro he; simp [he] at h
    have he := order_eq_orderTop_of_ne_zero hz
    refine ⟨z.order, ?_, he.le, fun _ => he.symm⟩
    exact (WithTop.coe_lt_coe.mp (he.trans_lt (lt_of_not_ge h))).le

def scaled (κ : K) (f : LaurentSeries K) (i : ℤ) : K := f.coeff i / κ^i

def boundaryPoint (s : State (LaurentSeries K)) (ch : Chart) (params : ℕ → K) (κ : K)
    (n e j : ℤ) : Point K where
  b := exponent n e
  q := exponent n j
  X := scaled κ s.x 0
  L := scaled κ s.l e
  P := scaled κ (s.primary ch) j
  param := params

theorem scaled_ne {κ : K} (hκ : κ ≠ 0) {f : LaurentSeries K} {j : ℤ} (hf : f.orderTop = j) :
    scaled κ f j ≠ 0 := div_ne_zero (coeff_orderTop_ne hf) (zpow_ne_zero _ hκ)

theorem boundary_faces (s : State (LaurentSeries K)) (hs : s.Solves) (ch : Chart)
    (params : ℕ → K) (hpar : ∀ i, s.param i = C (params i)) (hθ : s.theta = euler s.t)
    {κ : K} (hκ : κ ≠ 0) {n e j : ℤ} (hn : 0 < n) (ht : At κ s.t n 1)
    (hx : 0 ≤ s.x.orderTop) (hl : (e : WithTop ℤ) ≤ s.l.orderTop)
    (hp : (j : WithTop ℤ) ≤ (s.primary ch).orderTop) :
    FaceSystem ch (boundaryPoint s ch params κ n e j) := by
  let m := boundaryPoint s ch params κ n e j
  have hc (a : ℤ) : -((exponent n a : ℚ) : K) = 2*(a : K)/n := by
    unfold exponent; push_cast; ring
  have jets (i : ℕ) : At κ (s.jets ch i) ((letterKey i).index n e j) (m.lead i) := by
    by_cases hi : i = 0
    · subst i
      simpa [State.jets, letterKey, Key.index, Point.lead, leadLetter, Expr.value] using ht
    rcases (show i%4 = 0 ∨ i%4 = 1 ∨ i%4 = 2 ∨ i%4 = 3 by omega) with hm | hm | hm | hm
    · simpa [State.jets, hi, hm, letterKey, Key.index, Key.zero, hpar, Point.lead,
        leadLetter, Expr.value, Point.env, m, boundaryPoint, Nat.add_comm 5] using
        At.constant κ (params (i/4-1))
    · have h := At.euler_iterate ht hn.ne' hκ (At.of_bound hκ (i := 0) hx) (i/4)
      by_cases hz : i/4 = 0 <;>
        simpa [State.jets, hi, hm, letterKey, Key.index, Key.zero, Point.lead, leadLetter, Expr.value,
          Point.env, m, boundaryPoint, scaled, hθ, hz, zero_pow] using h
    · simpa [State.jets, hi, hm, letterKey, Key.index, Point.lead, leadLetter, Expr.value,
        Point.env, m, boundaryPoint, scaled, hθ, hc] using
        At.euler_iterate ht hn.ne' hκ (At.of_bound hκ hl) (i/4)
    · simpa [State.jets, hi, hm, letterKey, Key.index, Point.lead, leadLetter, Expr.value,
        Point.env, m, boundaryPoint, scaled, hθ, hc] using
        At.euler_iterate ht hn.ne' hκ (At.of_bound hκ hp) (i/4)
  intro eq used f hd
  exact face_of_row hκ hn jets _ f (rows_fit ch eq) hd (s.row_zero hs ch eq used)

end
end QS.GermCell
