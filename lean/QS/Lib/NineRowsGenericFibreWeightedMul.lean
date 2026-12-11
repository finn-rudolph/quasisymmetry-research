module

public import QS.Lib.NineRowsGenericFibreWeighted

/-! Drop terms whose weight is too large even for the lightest term of
the other factor, before running the finite convolution. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert Cert.Place TStar.Grading
noncomputable section

def lowerWeight (d : ℕ → ℕ) (n : ℕ) (l : CPoly) : ℕ :=
  l.foldr (fun t v => min (d t.2) v) (n+1)

theorem lowerWeight_le (d : ℕ → ℕ) (n : ℕ) {l : CPoly} {t : ℤ × ℕ} (ht : t ∈ l) :
    lowerWeight d n l ≤ d t.2 := by
  induction l with
  | nil => contradiction
  | cons a l ih =>
    rcases List.mem_cons.mp ht with rfl|h
    · exact min_le_left _ _
    · exact (min_le_right _ _).trans (ih h)

def pruneWeight (d : ℕ → ℕ) (n v : ℕ) (p : Poly) : Poly :=
  {p with num := p.num.filter fun t => decide (d t.2+v ≤ n)}

private theorem eval_dropped {A : Type} [CommRing A] (x : ℕ → A) (d : ℕ → ℕ) (n : ℕ)
    (hz : ∀ a b, n < d a+d b → mono x a*mono x b=0) (p q : CPoly) (v : ℕ)
    (hle : ∀ t ∈ q, v ≤ d t.2) :
    eval x (p.filter fun t => decide (d t.2+v ≤ n))*eval x q = eval x p*eval x q := by
  have he (m : ℕ) (hm : n < d m+v) : mono x m*eval x q=0 := by
    induction q with
    | nil => simp
    | cons a q ih =>
      rw [eval_cons,mul_add,ih (fun t ht => hle t (.tail a ht)),add_zero,mul_left_comm,
        hz m a.2 (lt_of_lt_of_le hm (Nat.add_le_add_left (hle a List.mem_cons_self) _)),mul_zero]
  induction p with
  | nil => rfl
  | cons a p ih =>
    rw [List.filter_cons]; split
    · rw [eval_cons,eval_cons,add_mul,add_mul,ih]
    next h =>
      rw [eval_cons,add_mul,mul_assoc,he _ (by simpa using h),mul_zero,zero_add,ih]

def lightOps (d : ℕ → ℕ) (n : ℕ) : TableOps (Option Poly) where
  rat := ordinaryOps.rat
  add := ordinaryOps.add
  mul p q := do
    let a ← p
    let b ← q
    (filteredOps d n).mul (some (pruneWeight d n (lowerWeight d n b.num) a))
      (some (pruneWeight d n (lowerWeight d n a.num) b))

def lightRep {A : Type} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (d : ℕ → ℕ) (n : ℕ)
    (hz : ∀ a b, n < d a+d b → mono x a*mono x b=0) : (lightOps d n).Represents A where
  rel := polyRep x
  rat := (ordinaryRep x).rat
  add := (ordinaryRep x).add
  mul {p q a b} hp hq := by
    intro t ht
    cases p with
    | none => contradiction
    | some p =>
      cases q with
      | none => contradiction
      | some q =>
        obtain ⟨hdp,rfl⟩ := hp p rfl
        obtain ⟨hdq,rfl⟩ := hq q rfl
        let P := pruneWeight d n (lowerWeight d n q.num) p
        let Q := pruneWeight d n (lowerWeight d n p.num) q
        have rep (a : Poly) (ha : 0<a.den) : polyRep x (some a) (a.qeval x) := by
          intro s h; cases Option.some.inj h; exact ⟨ha,rfl⟩
        obtain ⟨hd,he⟩ := (filteredRep x d n hz).mul (rep P hdp) (rep Q hdq) t ht
        refine ⟨hd,he.trans ?_⟩
        have h₁ : eval x P.num * eval x Q.num = eval x p.num * eval x Q.num :=
          eval_dropped x d n hz _ _ _ (fun a ha => lowerWeight_le d n (List.mem_filter.mp ha).1)
        have h₂ : eval x Q.num * eval x p.num = eval x q.num * eval x p.num :=
          eval_dropped x d n hz _ _ _ (fun a ha => lowerWeight_le d n ha)
        unfold Poly.qeval
        rw [mul_mul_mul_comm,mul_mul_mul_comm _ (eval x p.num),h₁,mul_comm (eval x p.num),h₂,mul_comm (eval x q.num)]
        rfl

end
end QS.NineRowsGenericFibreProof
