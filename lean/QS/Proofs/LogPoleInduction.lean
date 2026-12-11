module

public import QS.Proofs.LogPoleOrder
import Mathlib.Tactic

/-! Integer induction for the root-free weighted blowup. The factor twelve
permits an integer threshold increment for each of the weights 1,2,3. -/

@[expose] public section
namespace QS.TStar.LogPole
variable {F : Type} [Field F]

def twelve : WithTop ℤ →+o WithTop ℤ where
  toFun u := (12:ℕ) • u
  map_zero' := nsmul_zero _
  map_add' _ _ := nsmul_add _ _ _
  monotone' := fun _ _ h => nsmul_le_nsmul_right h _

def rescale (ν : AddValuation F (WithTop ℤ)) := ν.map twelve (by decide)

theorem rescale_coe (ν : AddValuation F (WithTop ℤ)) {u : F} {i : ℤ} (h : ν u = i) :
    rescale ν u = ↑(12*i) := by
  change (12:ℕ) • ν u = _
  rw [h,← WithTop.coe_nsmul,nsmul_eq_mul]; norm_num

theorem integral_rescale (ν : AddValuation F (WithTop ℤ)) {u : F} (h : 0 ≤ ν u) :
    0 ≤ rescale ν u := by
  exact twelve.map_zero ▸ twelve.monotone' h

private theorem advance (ν : AddValuation F (WithTop ℤ)) {u : F} (k n : ℤ)
    (hk : k = 1 ∨ k = 2 ∨ k = 3) (h : Above (rescale ν) (k*n) u) :
    (↑(k*(n+1)) : WithTop ℤ) ≤ rescale ν u := by
  cases hν : ν u using WithTop.recTopCoe with
  | top =>
    have hu : u = 0 := by_contra fun hn => ν.ne_top_iff.mpr hn hν
    simp [hu]
  | coe i =>
    rw [Above,rescale_coe ν hν,WithTop.coe_lt_coe] at h
    rw [rescale_coe ν hν,WithTop.coe_le_coe]
    rcases hk with rfl | rfl | rfl <;> omega

/-- Each successful comparison raises the four jet orders and puts w strictly
above t² at the same weight. A finite value of w precludes indefinite iteration. -/
theorem exclude_of_improvement (ν : AddValuation F (WithTop ℤ)) (q : Coords F)
    (hn : q.w ≠ 0) (htn : q.t ≠ 0) (hw : 0 < ν q.w) (ht : 0 < ν q.t)
    (ha : 0 ≤ ν q.a) (hb : 0 ≤ ν q.b) (hh : 0 ≤ ν q.h) (hz : 0 ≤ ν q.z)
    (step : ∀ T W n : ℤ, 0 ≤ n → 0 < T → rescale ν q.t = T → rescale ν q.w = W →
      4*n < W → (n : WithTop ℤ) ≤ rescale ν q.a → (n : WithTop ℤ) ≤ rescale ν q.b →
      (↑(2*n) : WithTop ℤ) ≤ rescale ν q.h → (↑(3*n) : WithTop ℤ) ≤ rescale ν q.z →
      Above (rescale ν) n q.a ∧ Above (rescale ν) n q.b ∧ Above (rescale ν) (2*n) q.h ∧
      Above (rescale ν) (3*n) q.z ∧ 2*T+4*n < W) : False := by
  obtain ⟨i,hi⟩ := WithTop.ne_top_iff_exists.mp (ν.ne_top_iff.mpr htn)
  obtain ⟨j,hj⟩ := WithTop.ne_top_iff_exists.mp (ν.ne_top_iff.mpr hn)
  rw [← hi,WithTop.coe_pos] at ht
  rw [← hj,WithTop.coe_pos] at hw
  let v := rescale ν
  have allN (m : ℕ) : let n : ℤ := m
      4*n < 12*j ∧ (n : WithTop ℤ) ≤ v q.a ∧ (n : WithTop ℤ) ≤ v q.b ∧
      (↑(2*n) : WithTop ℤ) ≤ v q.h ∧ (↑(3*n) : WithTop ℤ) ≤ v q.z := by
    induction m with
    | zero =>
      simpa using And.intro (by omega : 0 < 12*j) ⟨integral_rescale ν ha,integral_rescale ν hb,
        integral_rescale ν hh,integral_rescale ν hz⟩
    | succ m ih =>
      obtain ⟨w0,a0,b0,h0,z0⟩ := ih
      obtain ⟨a,b,h,z,w⟩ := step (12*i) (12*j) m (by omega) (by omega)
        (rescale_coe ν hi.symm) (rescale_coe ν hj.symm) w0 a0 b0 h0 z0
      refine ⟨by omega,?_,?_,?_,?_⟩
      · simpa using advance ν 1 m (by simp) (by simpa using a)
      · simpa using advance ν 1 m (by simp) (by simpa using b)
      · simpa using advance ν 2 m (by simp) h
      · simpa using advance ν 3 m (by simp) z
  have H := (allN (12*j).toNat).1
  omega

end QS.TStar.LogPole
