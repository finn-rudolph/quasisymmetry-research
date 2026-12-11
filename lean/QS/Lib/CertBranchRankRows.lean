module

public import QS.Lib.CertBranchRankCoordinates
import QS.Lib.CertElimUniversal
import QS.Lib.CertMinorSelection

public section
namespace QS.Cert.BranchRank
open MvPolynomial
noncomputable section

abbrev Row (c : Certificate) := Fin c.generators.length × Col c.order

@[expose] def entry (c : Certificate) (i : Row c) (j : Col c.order) : CPoly :=
  ((productRow c.order i.2.val c.generators[i.1]).lookup j.val).getD []

@[expose] def localVar (K : Type) [Field K] (i : ℕ) : MvPolynomial (Fin 3) K :=
  if h : i < 3 then X ⟨i,h⟩ else 0

@[expose] def numerator {K : Type} [Field K] (x : ℕ → K) (ts : List (ℕ × CPoly)) :
    MvPolynomial (Fin 3) K :=
  (ts.map fun t => C (Cert.eval x t.2) * mono (localVar K) t.1).sum

private theorem mono_local (K : Type) [Field K] {m : ℕ} (hm : m < 256^3) :
    mono (localVar K) m = monomial (Place.codeExps 3 m) 1 := by
  rw [mono_fin _ hm, monomial_eq, map_one, one_mul, Finsupp.prod_fintype _ _ (by simp)]
  apply Finset.prod_congr rfl
  intro i _
  simp [localVar, i.isLt, Place.codeExps]

theorem valid_terms {n : ℕ} {f : Jet} (h : f.valid n = true) :
    0 < f.den ∧ (f.terms.map Prod.fst).Nodup ∧
    ∀ t ∈ f.terms, t.1 < 256^3 ∧ Branch.inScope n t.2 = true := by
  simp only [Jet.valid, Bool.and_eq_true, decide_eq_true_eq, List.all_eq_true] at h
  have ha := ascending_spec (256^3) 0 _ h.1.2
  exact ⟨h.1.1,ha.1.imp Nat.ne_of_lt,fun t ht =>
    ⟨(ha.2 t.1 (List.mem_map_of_mem ht)).2,(h.2 t ht).1⟩⟩

private theorem encode_add (a b : Fin 3 →₀ ℕ) : encode (a+b) = encode a + encode b := by
  simp [encode, Nat.mul_add, Nat.add_assoc, Nat.add_left_comm]

private theorem shift_match {e m : ℕ} (he : e < 256) (hm : m < 256^3) (b j : Col e) :
    colExp b + Place.codeExps 3 m = colExp j ↔
      localDegree m + localDegree b.val ≤ e ∧ m+b.val = j.val := by
  have hb := (col_bounds he (List.mem_toFinset.mp b.property)).1
  have hj := (col_bounds he (List.mem_toFinset.mp j.property)).1
  constructor
  · intro h
    have hd := congrArg Finsupp.degree h
    simp only [map_add, colExp, degree_decode] at hd
    have hc := congrArg encode h
    rw [encode_add] at hc
    simp only [colExp,encode_decode hb,encode_decode hj,encode_decode hm] at hc
    have := (col_bounds he (List.mem_toFinset.mp j.property)).2
    omega
  · rintro ⟨hd,hc⟩
    rw [← decode_encode (a := colExp b + Place.codeExps 3 m) (by
      simpa only [map_add,colExp,degree_decode,Nat.add_comm] using hd.trans_lt he)]
    simp [encode_add,colExp,encode_decode hb,encode_decode hm,Nat.add_comm,hc]

private def shift (e b : ℕ) (t : ℕ × CPoly) : Option (ℕ × CPoly) :=
  if localDegree t.1 + localDegree b ≤ e then some (t.1+b,t.2) else none

private theorem shift_nodup {ts : List (ℕ × CPoly)} (hn : (ts.map Prod.fst).Nodup) (e b : ℕ) :
    ((ts.filterMap (shift e b)).map Prod.fst).Nodup := by
  induction ts with
  | nil => simp
  | cons t ts ih =>
    rw [List.map_cons, List.nodup_cons] at hn
    rw [List.filterMap_cons]
    by_cases h : localDegree t.1 + localDegree b ≤ e
    · simp only [shift,h,ite_true, List.map_cons, List.nodup_cons]
      refine ⟨?_, ih hn.2⟩
      intro hm
      obtain ⟨u,hu,hu'⟩ := List.mem_map.mp hm
      obtain ⟨v,hv,hv'⟩ := List.mem_filterMap.mp hu
      unfold shift at hv'
      split at hv'
      · cases Option.some.inj hv'
        exact hn.1 (List.mem_map.mpr ⟨v,hv,Nat.add_right_cancel hu'⟩)
      · contradiction
    · simpa only [shift,h,ite_false] using ih hn.2

private theorem sum_lookup {K : Type} [Field K] (x : ℕ → K) (ts : List (ℕ × CPoly))
    (hn : (ts.map Prod.fst).Nodup) (j : ℕ) :
    (ts.map fun t => if t.1 = j then Cert.eval x t.2 else 0).sum =
      Cert.eval x ((ts.lookup j).getD []) := by
  induction ts with
  | nil => simp
  | cons t ts ih =>
    rw [List.map_cons, List.nodup_cons] at hn
    obtain ⟨k,p⟩ := t
    by_cases h : k = j
    · subst j
      have hn' : ts.lookup k = none := (List.lookup_eq_none_iff).mpr (by
        intro u hu
        exact bne_iff_ne.mpr fun he => hn.1 (List.mem_map.mpr ⟨u,hu,he.symm⟩))
      simp [ih hn.2, hn']
    · simp [h,beq_eq_false_iff_ne.mpr (Ne.symm h),List.lookup_cons,ih hn.2]

private theorem coeff_shift {K : Type} [Field K] (x : ℕ → K) {e : ℕ} (he : e < 256)
    (b j : Col e) (ts : List (ℕ × CPoly)) (hb : ∀ t ∈ ts, t.1 < 256^3) :
    (monomial (colExp b) 1 * numerator x ts).coeff (colExp j) =
      ((ts.filterMap (shift e b)).map fun t => if t.1 = j.val then Cert.eval x t.2 else 0).sum := by
  classical
  induction ts with
  | nil => simp [numerator]
  | cons t ts ih =>
    obtain ⟨m,p⟩ := t
    have hm := hb (m,p) List.mem_cons_self
    change (monomial _ 1 * (C _ * mono _ m + numerator x ts)).coeff _ = _
    rw [mul_add, AddMonoidAlgebra.coeff_add, Finsupp.add_apply, ih (fun u hu => hb u (.tail _ hu)), mono_local _ hm, C_mul_monomial,
      monomial_mul_monomial, mul_one, one_mul, coeff_monomial, List.filterMap_cons]
    by_cases hd : localDegree m + localDegree b.val ≤ e
    · by_cases hc : m+b.val = j.val
      · simp [shift, hd, hc, (shift_match he hm b j).mpr ⟨hd,hc⟩]
      · simp [shift, hd, hc, shift_match he hm b j]
    · simp [shift, hd, shift_match he hm b j]

theorem product_coordinate {K : Type} [Field K] (x : ℕ → K) {n e : ℕ} (he : e < 256)
    {f : Jet} (hf : f.valid n = true) (b j : Col e) :
    coordEquiv K he (jetMono K b * Ideal.Quotient.mk _ (numerator x f.terms)) j =
      Cert.eval x (((productRow e b.val f).lookup j.val).getD []) := by
  have hx := valid_terms hf
  unfold jetMono
  rw [← map_mul, coordEquiv_mk, coeff_shift x he b j _ (fun t ht => (hx.2.2 t ht).1),
    sum_lookup x _ (shift_nodup hx.2.1 e b.val)]
  rfl

end
end QS.Cert.BranchRank
