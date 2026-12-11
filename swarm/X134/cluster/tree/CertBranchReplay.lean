module
public import QS.Defs.CertBranch

/-! Certify a stored branch tree one transition at a time, using explicit intermediate states. -/
@[expose] public section
namespace QS.Cert.Branch.Replay

abbrev StateRep := ℕ × List CPoly × List (CPoly × ℕ) × Option CPoly

def view (st : State) : StateRep := ⟨st.arity,st.eqs,st.hyps,st.target⟩

private theorem view_inj {s t : State} : view s = view t → s = t := by
  cases s; cases t; simp [view]

theorem same (o : Option State) (t : State) (h : (o.map view == some (view t)) = true) :
    o = some t := by
  obtain ⟨v,hv,ht⟩ := Option.map_eq_some_iff.mp (beq_iff_eq.mp h)
  exact hv.trans (congrArg some (view_inj ht))

theorem step (s t : State) (op : Step) (child : Tree) (h : applyStep s op = some t)
    (hc : checkTree child t = true) : checkTree (.step op child) s = true := by
  change (applyStep s op).elim false (checkTree child) = true
  rw [h]; exact hc

/-- The output of a successful division has the stored quotient in one slot. -/
theorem divide (s : State) (i m : ℕ) (d : UnitProduct) (q : CPoly)
    (h : (applyStep s (.divide i m d q)).isSome = true) :
    applyStep s (.divide i m d q) = some {s with eqs := s.eqs.set i q} := by
  obtain ⟨v,hv⟩ := Option.isSome_iff_exists.mp h
  have hv' := hv
  simp only [applyStep,bind,Option.bind_eq_some_iff,pure,
    Option.some.injEq] at hv'
  obtain ⟨_,_,_,_,_,_,rfl⟩ := hv'
  exact hv

theorem reduce (s : State) (i j m : ℕ) (q r : CPoly)
    (h : (applyStep s (.reduce i j m q r)).isSome = true) :
    applyStep s (.reduce i j m q r) = some {s with eqs := s.eqs.set i r} := by
  obtain ⟨v,hv⟩ := Option.isSome_iff_exists.mp h
  have hv' := hv
  simp only [applyStep,bind,Option.bind_eq_some_iff,pure,
    Option.some.injEq] at hv'
  obtain ⟨_,_,_,_,_,_,rfl⟩ := hv'
  exact hv

theorem lincomb (s : State) (m : ℕ) (p : CPoly) (ts : List (ℕ × CPoly))
    (h : (applyStep s (.lincomb m p ts)).isSome = true) :
    applyStep s (.lincomb m p ts) = some (s.addEq p) := by
  obtain ⟨v,hv⟩ := Option.isSome_iff_exists.mp h
  have hv' := hv
  simp only [applyStep,bind,Option.bind_eq_some_iff,pure,
    Option.some.injEq] at hv'
  obtain ⟨_,_,rfl⟩ := hv'
  exact hv

theorem collectEq {α β : Type} (f : α → Option β) (xs : List α) (ys : List β)
    (h : List.Forall₂ (fun x y => f x = some y) xs ys) : collect f xs = some ys := by
  induction h with
  | nil => rfl
  | cons h _ ih => simp [collect,h,ih]

theorem unchanged (j : ℕ) (D b f : CPoly) (h : degreeAt j f = 0) : pivotForm j D b f = some f := by
  simp [pivotForm,h]

theorem pivot (st : State) (i j s : ℕ) (d : UnitProduct) (b f D : CPoly)
    (es : List CPoly) (hs : List (CPoly × ℕ)) (n : ℕ)
    (hf : st.eqs[i]? = some f) (hD : st.unitValue d = some D)
    (hg : (admissibleCoord st j && inScope st.arity b && Nat.beq (degreeAt j b) 0 &&
       Nat.beq (degreeAt j D) 0 && checkCombination s f [(D,coord j),([(-1,0)],b)]) = true)
    (he : collect (pivotForm j D b) (st.eqs.eraseIdx i) = some es)
    (hh : pivotHyps j D b st.hyps st.arity = some (hs,n)) (ht : st.target = none) :
    applyStep st (.pivot i j s d b) = some ⟨n,es,hs,none⟩ := by
  simp at hg
  simp [applyStep,applyPivot,hf,hD,hg,requireB,he,hh,ht]

theorem zeroNonzero (s : State) (p : CPoly) (l r : Tree)
    (guard : (inScope s.arity p && !isNil p) = true)
    (hl : checkTree l (s.addEq p) = true) (hr : checkTree r (s.addHyp p) = true) :
    checkTree (.zeroNonzero p l r) s = true := by
  change ((inScope s.arity p && !isNil p) && checkTree l (s.addEq p) && checkTree r (s.addHyp p)) = true
  rw [guard,hl,hr]; rfl

theorem factors (s : State) (i m : ℕ) (c : ℤ) (fs : List (CPoly × ℕ)) (ts : List Tree)
    (guard : checkFactors s i m c fs = true)
    (branches : List.Forall₂ (fun t f => checkTree t (s.addEq f.1) = true) ts fs) :
    checkTree (.factors i m c fs ts) s = true := by
  change (checkFactors s i m c fs && _) = true
  rw [guard,Bool.true_and]
  clear guard
  induction branches with
  | nil => rfl
  | cons h _ ih => change (checkTree _ _ && _) = true; rw [h,ih]; rfl

theorem accept (c : Certificate) (st : State)
    (g : (c.equations.all (inScope c.arity) && c.nonzero.all (fun h => inScope c.arity h && !isNil h) &&
      checkTarget (inScope c.arity) c.target) = true)
    (h : (⟨Nat.add c.arity c.nonzero.length,c.equations,c.nonzero.zipIdx c.arity,c.target⟩ : State) = st)
    (ht : checkTree c.tree st = true) : check c = true := by
  unfold check; rw [g,h,ht]; rfl

end QS.Cert.Branch.Replay
