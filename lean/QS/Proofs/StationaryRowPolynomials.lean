module

public import QS.Proofs.StationaryHomogeneous
import Mathlib.Algebra.Polynomial.Degree.Lemmas
import Mathlib.Tactic

@[expose] public section
namespace QS.TStar.StationaryRows

open ChartWords Polynomial

variable {S : Type*} [CommRing S] [Algebra ℚ S]

noncomputable def pair (b : Bool) (base : Fin 24 → S) (s r fixed free : S) : S × S :=
  let e := solved b base s r fixed free
  let x := letters b base 1 r fixed free e
  (scaled (speedRow b) w v 3 3 s r x, scaled fourthRow w v 4 4 s r x)

theorem map_pair {T : Type*} [CommRing T] [Algebra ℚ T] (f : S →+* T)
    (b : Bool) (base : Fin 24 → S) (s r fixed free : S) :
    (pair b base s r fixed free).map f f = pair b (f ∘ base) (f s) (f r) (f fixed) (f free) := by
  simp only [pair,Prod.map,map_scaled,map_letters,map_solved,map_one]

theorem degree_first (b : Bool) (base : Fin 24 → S) (s r fixed : S) :
    (pair b (Polynomial.C ∘ base) (C s) (C r) (C fixed) X).1.natDegree ≤ 2 := by
  let g := letters b (C ∘ base) 1 (C r) (C fixed) (X : Polynomial S)
  have deg (e : Polynomial S) (he : e.natDegree ≤ 1) (i : Fin 24) :
      (g e i).natDegree ≤ zdeg b i := by
    cases b <;> fin_cases i <;> simp [g,letters,zdeg,natDegree_X_le,he]
  have ed := scaled_natDegree (etaRow b) w v 2 2 s r (g 0) (zdeg b)
    (deg 0 (by simp)) 1 (eta_bounds b).2.2
  let e := solved b (C ∘ base) (C s) (C r) (C fixed) (X : Polynomial S)
  have hed : e.natDegree ≤ 1 := by cases b <;> simpa [e,solved,signed,g] using ed
  exact scaled_natDegree (speedRow b) w v 3 3 s r (g e) (zdeg b)
    (deg e hed) 2 (speed_bounds b).2.2

theorem scaled_eta_irrel (b : Bool) (base : Fin 24 → S) (s r fixed free e : S) :
    scaled (etaRow b) w v 2 2 s r (letters b base 1 r fixed free 0) =
    scaled (etaRow b) w v 2 2 s r (letters b base 1 r fixed free e) := by
  unfold scaled
  apply congrArg List.sum
  apply List.map_congr_left
  rintro ⟨a,l⟩ hl
  have h6 : (6 : Fin 24) ∉ l := by simpa [etaRow] using (List.mem_filter.mp hl).2
  dsimp only
  apply congrArg (fun y : S => algebraMap ℚ S a * s ^ (2 - weight w l).toNat * r ^ (2 - weight v l).toNat * y)
  apply congrArg List.prod
  apply List.map_congr_left
  intro i hi
  have hn : i ≠ 6 := fun h => h6 (h ▸ hi)
  fin_cases i <;> first | rfl | contradiction

theorem pair_at {F : Type*} [Field F] [CharZero F] (b : Bool) (base x : Fin 24 → F)
    (s r fixed free : F) (hs : s ≠ 0) (hr : r ≠ 0)
    (hx : letters b base 1 r fixed free (s^2*r^2*x 6) = fun i => s^w i * r^v i * x i)
    (h₁ : val x (first b) = 0) (h₂ : val x (speedRow b) = 0) (h₄ : val x fourthRow = 0) :
    pair b base s r fixed free = (0,0) := by
  have he : solved b base s r fixed free = s^2*r^2*x 6 := by
    rw [solved,scaled_eta_irrel _ _ _ _ _ _ (s^2*r^2*x 6),hx,
      scaled_eq _ _ _ _ _ _ _ hs hr _ (eta_bounds b).1 (eta_bounds b).2.1]
    rw [eta_split] at h₁
    cases b <;> norm_num [sign] at h₁ <;> simp only [signed, Bool.false_eq_true, ite_false, ite_true, zpow_ofNat]
    · linear_combination -s^2*r^2*h₁
    · linear_combination s^2*r^2*h₁
  simp only [pair,he,hx,scaled_eq _ _ _ _ _ _ _ hs hr _ (speed_bounds b).1 (speed_bounds b).2.1,
    scaled_eq _ _ _ _ _ _ _ hs hr _ fourth_bounds.1 fourth_bounds.2,h₂,h₄,mul_zero]

end QS.TStar.StationaryRows
