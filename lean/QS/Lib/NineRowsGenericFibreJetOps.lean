module

public import QS.Lib.NineRowsGenericFibreCompare
public import QS.Lib.CertBranchRankRows
import QS.Lib.CertChart
import Mathlib.Tactic.Ring

/-! Truncated packed arithmetic for three local coordinates. The remaining
letters can be arbitrary parameters. A cutoff is justified by the nilpotence
of the local variables in the target, including in a nonreduced algebra. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof

open TStar.Grading Cert Cert.Place Cert.BranchRank
noncomputable section

def trimLocal (n : ℕ) (p : Place.Poly) : Place.Poly :=
  {p with num := p.num.filter fun t => localDegree t.2 ≤ n}

def jetOps (n : ℕ) : TableOps (Option Place.Poly) where
  rat := ordinaryOps.rat
  add := ordinaryOps.add
  mul a b := (ordinaryOps.mul a b).map (trimLocal n)

theorem trimLocal_value {A : Type*} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (n : ℕ)
    (hz : ∀ m, n < localDegree m → mono x m = 0) (p : Place.Poly) :
    (trimLocal n p).qeval x = p.qeval x := by
  unfold Place.Poly.qeval trimLocal
  congr 1
  induction p.num with
  | nil => rfl
  | cons t l ih =>
    rw [List.filter_cons]
    split <;> simp_all [eval_cons]

def jetRep {A : Type*} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (n : ℕ)
    (hz : ∀ m, n < localDegree m → mono x m = 0) : (jetOps n).Represents A where
  rel := polyRep x
  rat := (ordinaryRep x).rat
  add := (ordinaryRep x).add
  mul {p q a b} hp hq := by
    intro r hr
    change (ordinaryOps.mul p q).map (trimLocal n) = some r at hr
    obtain ⟨s,hs,rfl⟩ := Option.map_eq_some_iff.mp hr
    obtain ⟨hd,he⟩ := (ordinaryRep x).mul hp hq _ hs
    exact ⟨hd,(trimLocal_value x n hz s).trans he⟩

def packedValue {E : Type*} (o : TableOps E) (v : ℕ → E) (slots : ℕ) (p : CPoly) : E :=
  o.sum (p.map fun t => o.mul (o.rat t.1)
    (o.product ((List.range slots).map fun j => o.product (List.replicate (digit t.2 j) (v j)))))

theorem packedValue_rep {A E : Type*} [CommRing A] [Algebra ℚ A] {o : TableOps E}
    (r : o.Represents A) {v : ℕ → E} {x : ℕ → A} (hx : ∀ j, r.rel (v j) (x j))
    (slots : ℕ) (p : CPoly) (hp : ∀ t ∈ p, t.2 < 256^slots) :
    r.rel (packedValue o v slots p) (Cert.eval x p) := by
  apply r.sum
  intro t ht
  apply r.mul (by simpa only [map_intCast] using r.rat (t.1 : ℚ))
  rw [mono_eq_prod_of_lt x (hp t ht), ← List.toFinset_range, List.prod_toFinset _ List.nodup_range]
  apply r.product
  intro j _
  induction digit t.2 j with
  | zero => simpa only [List.replicate_zero,TableOps.product,List.foldr_nil,pow_zero,map_one] using r.rat 1
  | succ k ih => rw [List.replicate_succ,pow_succ']; exact r.mul (hx _) ih

/-- Nilpotence of the first three letters kills every discarded monomial. -/
theorem localDegree_vanish {A : Type*} [CommRing A] (x : ℕ → A) (I : Ideal A)
    (hx : ∀ j < 3, x j ∈ I) (n : ℕ) (hn : I^(n+1) = ⊥) (m : ℕ) (hm : n < localDegree m) :
    mono x m = 0 := by
  have hp : x 0 ^ digit m 0 * x 1 ^ digit m 1 * x 2 ^ digit m 2 ∈ I^(localDegree m) := by
    rw [localDegree,pow_add,pow_add]
    exact Ideal.mul_mem_mul (Ideal.mul_mem_mul (Ideal.pow_mem_pow (hx 0 (by decide)) _)
      (Ideal.pow_mem_pow (hx 1 (by decide)) _)) (Ideal.pow_mem_pow (hx 2 (by decide)) _)
  have hz := Ideal.pow_le_pow_right hm hp
  rw [hn,Ideal.mem_bot] at hz
  rw [mono_eq_prod x (Nat.le_add_left m 3), Finset.prod_range_add]
  simp only [Finset.prod_range_succ,Finset.prod_range_zero,one_mul] at *
  rw [hz,zero_mul]

def jetX (K : Type) [Field K] (n : ℕ) (j : ℕ) : JetRing K n :=
  Ideal.Quotient.mk _ (localVar K j)

theorem jetX_vanish (K : Type) [Field K] (n : ℕ) (m : ℕ) (hm : n < localDegree m) :
    mono (jetX K n) m = 0 := by
  let M := MvPolynomial.idealOfVars (Fin 3) K
  let π := Ideal.Quotient.mk (M^(n+1))
  apply localDegree_vanish _ (M.map π) _ n _ m hm
  · intro j hj
    exact Ideal.mem_map_of_mem π (by change localVar K j ∈ M
                                     simp only [localVar,hj,dif_pos,M,MvPolynomial.idealOfVars]
                                     exact Ideal.subset_span ⟨_,rfl⟩)
  · rw [← Ideal.map_pow,Ideal.map_quotient_self]

end
end QS.NineRowsGenericFibreProof
