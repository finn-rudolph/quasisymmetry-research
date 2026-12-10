module

public import QS.Lib.CertElimBounds
public import Mathlib.Algebra.MvPolynomial.CommRing
public import Mathlib.Algebra.MvPolynomial.Eval
import QS.Lib.CertSum
import Mathlib.Algebra.BigOperators.Fin

public section
namespace QS.Cert

theorem mono_fin {A : Type*} [CommMonoid A] (x : ℕ → A) {m r : ℕ} (h : m < 256 ^ r) :
    mono x m = ∏ i : Fin r, x i ^ digit m i := by
  rw [Fin.prod_univ_eq_prod_range (fun i => x i ^ digit m i) r, mono_eq_prod x (le_max_left m r)]
  symm
  apply Finset.prod_subset (Finset.range_subset_range.mpr (le_max_right ..))
  intro j _ hj
  have hle : r ≤ j := by simpa using hj
  have hpow : m < 256 ^ j := h.trans_le (Nat.pow_le_pow_right (by decide) hle)
  simp [digit, Nat.div_eq_of_lt hpow]

theorem emono_fin {A : Type*} [CommMonoid A] (x : ℕ → A) (e : List ℕ) {r : ℕ} (h : e.length ≤ r) :
    emono x e = ∏ i : Fin r, x i ^ e.getD i 0 := by
  have he : (e.zipIdx.map (fun t => x t.2 ^ t.1)) = List.ofFn (fun i : Fin e.length => x i ^ e[i]) := by
    apply List.ext_getElem <;> simp [List.getElem_zipIdx]
  unfold emono
  rw [he, Fin.prod_ofFn]
  have he' : (∏ i : Fin e.length, x i ^ e[i]) = ∏ i : Fin e.length, x i ^ e.getD i 0 := by
    apply Finset.prod_congr rfl; intro i _; simp [List.getD, i.isLt]
  rw [he', Fin.prod_univ_eq_prod_range (fun i => x i ^ e.getD i 0) e.length,
    Fin.prod_univ_eq_prod_range (fun i => x i ^ e.getD i 0) r]
  apply Finset.prod_subset (Finset.range_subset_range.mpr h)
  intro i _ hi
  simp [List.getD, List.getElem?_eq_none (by simpa using hi : e.length ≤ i)]

theorem monoAt_fin (w : List ℕ) (m : ℕ) :
    monoAt w m = ∏ i : Fin w.length, w[i] ^ digit m i := by
  induction w generalizing m with
  | nil => simp [monoAt]
  | cons a w ih =>
    change a ^ (m%256) * monoAt w (m/256) = _
    rw [ih]
    conv_rhs => change ∏ i : Fin (w.length+1), (a::w)[i.val] ^ digit m i; rw [Fin.prod_univ_succ]
    simp [digit_zero, digit_succ]

theorem emonoAt_fin (w e : List ℕ) (he : e.length ≤ w.length) :
    emonoAt w e = ∏ i : Fin w.length, w[i] ^ e.getD i 0 := by
  induction w generalizing e with
  | nil => have : e = [] := by simpa using he
           subst e; rfl
  | cons a w ih =>
    cases e with
    | nil => simp [emonoAt, List.getD]
    | cons k e =>
      change a ^ k * emonoAt w e = _
      rw [ih _ (by simpa using he)]
      conv_rhs => change ∏ i : Fin (w.length+1), (a::w)[i.val] ^ (k::e).getD i 0; rw [Fin.prod_univ_succ]
      rfl

/-- The universal integer polynomial with exponents restricted to the given variables. -/
@[expose] noncomputable def termsPoly {T : Type} (r : ℕ) (ex : T → ℕ → ℕ) (ts : List (ℤ × T)) :
    MvPolynomial (Fin r) ℤ :=
  (ts.map fun t => MvPolynomial.monomial (Finsupp.equivFunOnFinite.symm (fun i : Fin r => ex t.2 i)) t.1).sum

theorem termsPoly_eval {T A : Type} [CommRing A] (r : ℕ) (ex : T → ℕ → ℕ) (ts : List (ℤ × T)) (x : Fin r → A) :
    MvPolynomial.eval₂Hom (Int.castRingHom A) x (termsPoly r ex ts) =
    (ts.map fun t => (t.1 : A) * ∏ i : Fin r, x i ^ ex t.2 i).sum := by
  induction ts with
  | nil => simp [termsPoly]
  | cons t ts ih =>
    simp only [termsPoly, List.map_cons, List.sum_cons] at ih ⊢
    rw [map_add, ih, MvPolynomial.eval₂Hom_monomial, Finsupp.prod_fintype _ _ (fun _ => pow_zero _)]
    rfl

theorem termsPoly_degree {T : Type} (r : ℕ) (ex : T → ℕ → ℕ) (ts : List (ℤ × T)) (i : Fin r) (d : ℕ)
    (h : ∀ t ∈ ts, ex t.2 i ≤ d) : (termsPoly r ex ts).degreeOf i ≤ d := by
  induction ts with
  | nil => simp [termsPoly]
  | cons t ts ih =>
    change MvPolynomial.degreeOf i (_ + termsPoly r ex ts) ≤ d
    apply (MvPolynomial.degreeOf_add_le ..).trans (max_le _ _)
    · by_cases hz : t.1 = 0
      · simp [hz]
      · rw [MvPolynomial.degreeOf_monomial_eq _ _ hz]
        exact h _ (by simp)
    · exact ih (fun u hu => h u (by simp [hu]))

@[expose] noncomputable def formalU {A : Type} [CommRing A] (qs : List A) : Polynomial A :=
  qs.foldr (fun a P => Polynomial.C a + Polynomial.X * P) 0

theorem formalU_map {A B : Type} [CommRing A] [CommRing B] (φ : A →+* B) (qs : List A) :
    (formalU qs).map φ = formalU (qs.map φ) := by
  induction qs with
  | nil => simp [formalU]
  | cons a qs ih =>
    change (Polynomial.C a + Polynomial.X * formalU qs).map φ = Polynomial.C (φ a) + Polynomial.X * formalU (qs.map φ)
    simp [ih]

theorem formalU_coeff {A : Type} [CommRing A] (qs : List A) (k : ℕ) :
    (formalU qs).coeff k = qs.getD k 0 := by
  induction qs generalizing k with
  | nil => simp [formalU, List.getD]
  | cons a qs ih =>
    change (Polynomial.C a + Polynomial.X * formalU qs).coeff k = _
    cases k with
    | zero => simp [List.getD]
    | succ k => rw [Polynomial.coeff_add, Polynomial.coeff_C_of_ne_zero (Nat.succ_ne_zero _),
                    Polynomial.coeff_X_mul, zero_add, ih]; rfl

theorem formalU_eval {A : Type} [CommRing A] (x : ℕ → A) (qs : List CPoly) :
    formalU (qs.map (eval x)) = upolyOver x qs := by
  induction qs <;> simp_all [formalU, upolyOver]

end QS.Cert
