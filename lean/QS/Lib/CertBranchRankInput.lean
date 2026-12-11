module

public import QS.Lib.CertBranchRankRows
public import QS.Lib.CertElimUniversal
import QS.Lib.CertWeightedBand
import QS.Lib.CertTwistedSubstitution

public section
namespace QS.Cert.BranchRank
noncomputable section

structure HeadInfo (c : Certificate) : Prop where
  order_lt : c.order < 256
  valid : ∀ f ∈ c.generators, f.valid c.point.length = true
  rank_len : c.rank = c.pivots.length
  pivot_mem : ∀ k ∈ c.pivots, k ∈ columns c.order
  covered : ∀ j ∈ columns c.order, j ∉ c.pivots → ∃ r ∈ c.relations, r.col = j
  diagonal : ∀ r ∈ c.relations, r.diagonal.isEmpty = false ∧ Branch.inScope c.point.length r.diagonal = true
  weights : ∀ r ∈ c.relations, ∀ t ∈ r.weights, t.1 ∈ c.pivots
  rows_len : c.rows.length = c.rank
  rows_ok : ∀ t ∈ c.rows, t.1 < c.generators.length ∧ t.2 ∈ columns c.order

theorem head_info {c : Certificate} (hh : head c = true) : HeadInfo c := by
  simp only [head, Bool.and_eq_true, decide_eq_true_eq, List.all_eq_true, beq_iff_eq,
    List.contains_iff_mem, Bool.not_eq_true'] at hh
  obtain ⟨⟨⟨⟨⟨⟨⟨⟨he,hf⟩,hr⟩,_⟩,hp⟩,hc⟩,hrel⟩,hlen⟩,hrows⟩ := hh
  refine ⟨he,hf,hr,hp,?_,fun r h => (hrel r h).1.1,?_,hlen,hrows⟩
  · intro j hj hj'
    apply List.mem_map.mp
    rw [hc]
    simp [hj,hj']
  · intro r hr t ht
    exact ((hrel r hr).2 t ht).1

theorem entry_scope (c : Certificate) (hh : HeadInfo c) (i : Row c) (j : Col c.order) :
    Branch.inScope c.point.length (entry c i j) = true := by
  let row := productRow c.order i.2.val c.generators[i.1]
  change Branch.inScope _ ((row.lookup j.val).getD []) = true
  cases h : row.lookup j.val with
  | none => rfl
  | some q =>
    obtain ⟨pre,post,hr,_⟩ := List.lookup_eq_some_iff.mp h
    have hrow : (j.val,q) ∈ row := by simp [hr]
    obtain ⟨t,hterm,hval⟩ := List.mem_filterMap.mp hrow
    obtain ⟨m,p⟩ := t
    change (if localDegree m + localDegree i.2.val ≤ c.order then some (m+i.2.val,p) else none) = some (j.val,q) at hval
    split at hval
    · obtain ⟨_,rfl⟩ := Prod.mk.inj (Option.some.inj hval)
      exact ((valid_terms (hh.valid _ (List.getElem_mem i.1.isLt))).2.2 (m,p) hterm).2
    · contradiction

abbrev Generic (n : ℕ) := FractionRing (MvPolynomial (Fin n) ℚ)
abbrev ParamRing (n : ℕ) := MvPolynomial (Fin n) ℤ

@[expose] def paramEval {K : Type} [CommRing K] (n : ℕ) (x : ℕ → K) : ParamRing n →+* K :=
  MvPolynomial.eval₂Hom (Int.castRingHom K) (fun i => x i)

theorem generic_injective (n : ℕ) : Function.Injective (paramEval n (genericPoint n)) := by
  let Q := MvPolynomial (Fin n) ℚ
  let lift := MvPolynomial.map (σ := Fin n) (Int.castRingHom ℚ)
  have he : paramEval n (genericPoint n) = (algebraMap Q (Generic n)).comp lift := by
    apply MvPolynomial.ringHom_ext
    · intro r
      simp [paramEval,lift,Q]
    · intro i
      simp [paramEval,lift,Q,genericPoint]
  rw [he]
  exact (IsFractionRing.injective Q _).comp (MvPolynomial.map_injective _ (Int.cast_injective (α := ℚ)))

theorem paramEval_poly {K : Type} [CommRing K] {n : ℕ} (x : ℕ → K) {p : CPoly}
    (hs : Branch.inScope n p = true) : paramEval n x (termsPoly n digit p) = Cert.eval x p := by
  rw [paramEval, termsPoly_eval, Cert.eval]
  congr 1
  exact List.map_congr_left (fun t ht => congrArg ((t.1 : K) * ·)
    (mono_fin x (Place.termsFit_spec hs t ht).2.1).symm)

theorem paramEval_point (pt : List ℕ) (p : CPoly) (M : ℕ) :
    paramEval pt.length (fun k => (pt.getD k 0 : ZMod M)) (termsPoly pt.length digit p) =
      (evalAt pt p : ZMod M) := by
  rw [paramEval, termsPoly_eval]
  induction p with
  | nil => simp [evalAt]
  | cons t ts ih =>
    simp only [List.map_cons, List.sum_cons, ih]
    change _ + (evalAt pt ts : ZMod M) = ((t.1 * (monoAt pt t.2 : ℤ) + evalAt pt ts : ℤ) : ZMod M)
    rw [monoAt_fin]
    push_cast
    simp [List.getD]

private theorem map_eval {K L : Type} [CommRing K] [CommRing L] (φ : K →+* L)
    (x : ℕ → K) (p : CPoly) : φ (Cert.eval x p) = Cert.eval (φ ∘ x) p := by
  induction p with
  | nil => simp
  | cons t ts ih => simp [mono, ih,Function.comp_def]

theorem diagonal_ne {n : ℕ} {p : CPoly} (hs : Branch.inScope n p = true) (hn : p.isEmpty = false) :
    Cert.eval (genericPoint n) p ≠ 0 := by
  let Q := MvPolynomial (Fin n) ℚ
  let vars : ℕ → Q := fun j => if h : j < n then MvPolynomial.X ⟨j,h⟩ else 0
  let f : Place.Poly := ⟨p,1⟩
  have hp : f.valid n = true := by simpa [f, Place.Poly.valid] using hs
  have hne := Place.ordinary_ne_zero hp hn
  change MvPolynomial.C (1 / (1:ℚ)) * Cert.eval vars p ≠ 0 at hne
  have hq : Cert.eval vars p ≠ 0 := right_ne_zero_of_mul hne
  have he : algebraMap Q (Generic n) ∘ vars = genericPoint n := by
    funext j; by_cases h : j < n <;> simp [vars,genericPoint,h, Q]
  rw [← he, ← map_eval]
  exact fun hz => hq (IsFractionRing.injective Q _ (hz.trans (map_zero _).symm))

end
end QS.Cert.BranchRank
