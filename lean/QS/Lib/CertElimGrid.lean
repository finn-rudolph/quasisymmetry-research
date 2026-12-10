module

public import QS.Lib.CertElimUniversal
import QS.Lib.CertElimPoint
import Mathlib.Algebra.BigOperators.Fin

public section
namespace QS.Cert

theorem grid_mem_ofFn (ds : List ℕ) {r : ℕ} (hl : ds.length = r) (x : Fin r → ℕ)
    (h : ∀ i, 1 ≤ x i ∧ x i ≤ ds.getD i 0 + 1) : List.ofFn x ∈ grid ds := by
  subst r
  induction ds with
  | nil => simp [grid]
  | cons d ds ih =>
    change List.ofFn (n := ds.length+1) x ∈ (List.range' 1 (d+1)).flatMap (fun i => (grid ds).map (fun t => i :: t))
    rw [List.ofFn_succ]
    refine List.mem_flatMap.mpr ⟨x 0, List.mem_range'_1.mpr ⟨(h 0).1, ?_⟩, List.mem_map.mpr ⟨_, ih _ ?_, rfl⟩⟩
    · have hd : x 0 ≤ d+1 := (h 0).2; omega
    · intro i; exact h i.succ

theorem evalAllAt_map (w : List ℕ) (qs : List CPoly) : evalAllAt w qs = qs.map (evalAt w) := by
  induction qs <;> simp_all [evalAllAt]

private theorem monoAt_ofFn {r : ℕ} (x : Fin r → ℕ) (m : ℕ) :
    monoAt (List.ofFn x) m = ∏ i, x i ^ digit m i := by
  have hh (w : List ℕ) : monoAt w m = ∏ i : Fin w.length, w.getD i 0 ^ digit m i := by
    rw [monoAt_fin]; apply Finset.prod_congr rfl; intro i _; simp [List.getD, i.isLt]
  rw [hh]
  apply Fintype.prod_equiv (finCongr List.length_ofFn) _ _
  intro i
  have hi : i.val < r := by simpa using i.isLt
  simp [List.getD, hi]; rfl

private theorem emonoAt_ofFn {r : ℕ} (x : Fin r → ℕ) (e : List ℕ) (he : e.length ≤ r) :
    emonoAt (List.ofFn x) e = ∏ i, x i ^ e.getD i 0 := by
  have hh (w : List ℕ) (h : e.length ≤ w.length) : emonoAt w e = ∏ i : Fin w.length, w.getD i 0 ^ e.getD i 0 := by
    rw [emonoAt_fin _ _ h]; apply Finset.prod_congr rfl; intro i _; simp [List.getD, i.isLt]
  rw [hh _ (by simpa)]
  apply Fintype.prod_equiv (finCongr List.length_ofFn) _ _
  intro i
  have hi : i.val < r := by simpa using i.isLt
  simp [List.getD, hi]; rfl

private theorem universal_at {r : ℕ} (x : Fin r → ℕ) (q : CPoly) :
    MvPolynomial.eval₂Hom (Int.castRingHom ℤ) (fun i => (x i : ℤ)) (termsPoly r digit q) = evalAt (List.ofFn x) q := by
  rw [termsPoly_eval]
  induction q with
  | nil => rfl
  | cons t q ih =>
    change _ + _ = t.1 * (monoAt (List.ofFn x) t.2 : ℤ) + evalAt _ q
    rw [monoAt_ofFn, ← ih]; push_cast; rfl

theorem universalU_at {r : ℕ} (x : Fin r → ℕ) (qs : List CPoly) :
    (formalU (qs.map (termsPoly r digit))).map
      (MvPolynomial.eval₂Hom (Int.castRingHom ℤ) (fun i => (x i : ℤ))) = upoly (evalAllAt (List.ofFn x) qs) := by
  rw [formalU_map, evalAllAt_map, List.map_map]
  change formalU _ = formalU _
  congr 1
  exact List.map_congr_left fun q _ => universal_at _ _

theorem universalE_at {r : ℕ} (x : Fin r → ℕ) (R : Elim) (h : ∀ t ∈ R, t.2.length ≤ r) :
    MvPolynomial.eval₂Hom (Int.castRingHom ℤ) (fun i => (x i : ℤ))
      (termsPoly r (fun e i => e.getD i 0) R) = elimAt (List.ofFn x) R := by
  rw [termsPoly_eval]
  induction R with
  | nil => rfl
  | cons t R ih =>
    change _ + _ = t.1 * (emonoAt (List.ofFn x) t.2 : ℤ) + elimAt _ R
    rw [emonoAt_ofFn _ _ (h _ (by simp)), ← ih (fun t ht => h t (by simp [ht]))]; push_cast; rfl

theorem universalU_eval {A : Type} [CommRing A] (r : ℕ) (x : ℕ → A) (qs : List CPoly)
    (h : ∀ q ∈ qs, ∀ t ∈ q, t.2 < 256 ^ r) :
    (formalU (qs.map (termsPoly r digit))).map (MvPolynomial.eval₂Hom (Int.castRingHom A) (fun i : Fin r => x i)) =
    upolyOver x qs := by
  rw [formalU_map, ← formalU_eval, List.map_map]
  congr 1
  apply List.map_congr_left
  intro q hq
  rw [Function.comp_apply, termsPoly_eval, eval]
  congr 1
  exact List.map_congr_left fun t ht => congrArg ((t.1 : A) * ·) (mono_fin x (h q hq t ht)).symm

theorem universalE_eval {A : Type} [CommRing A] (r : ℕ) (x : ℕ → A) (R : Elim) (h : ∀ t ∈ R, t.2.length ≤ r) :
    MvPolynomial.eval₂Hom (Int.castRingHom A) (fun i : Fin r => x i) (termsPoly r (fun e i => e.getD i 0) R) =
      elimEval x R := by
  rw [termsPoly_eval, elimEval]
  congr 1
  exact List.map_congr_left fun t ht => congrArg ((t.1 : A) * ·) (emono_fin x _ (h t ht)).symm

end QS.Cert
