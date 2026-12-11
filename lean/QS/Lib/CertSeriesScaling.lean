module

public import QS.Lib.CertSeriesPolynomialReplay
import QS.Lib.CertSum

/-! Pull the nonzero source coefficient out of a monomial's successive window products.
Both the numerator scale and the frozen denominator are preserved exactly. -/

public section
namespace QS.Cert.Place.SeriesReplay
noncomputable section

@[expose] def scaledNum (c : ℤ) (p : CPoly) : CPoly :=
  p.map fun t => (c * t.1, t.2)

private theorem scaledAux {c : ℤ} (hc : c ≠ 0) (t : ℤ × ℕ) (k f : CPoly → CPoly)
    (hk : ∀ q, scaledNum c (k q) = f (scaledNum c q)) (q : CPoly) :
    scaledNum c (addAux t k q) = addAux (c*t.1,t.2) f (scaledNum c q) := by
  induction q with
  | nil => change (c*t.1,t.2) :: scaledNum c (k []) = _; rw [hk]; rfl
  | cons u q ih =>
    rw [addAux_cons]
    change _ = addAux _ _ ((c*u.1,u.2) :: scaledNum c q)
    rw [addAux_cons]
    cases hb : Nat.blt t.2 u.2 <;> simp only [Bool.cond_false, Bool.cond_true]
    · cases he : Nat.beq t.2 u.2 <;> simp only [Bool.cond_false, Bool.cond_true]
      · change (_,_) :: scaledNum c (addAux t k q) = _; rw [ih]
      · have hz : intIsZero ((c*t.1).add (c*u.1)) = intIsZero (t.1.add u.1) := by
          apply Bool.eq_iff_iff.mpr
          simp only [intIsZero_iff]
          change c*t.1 + c*u.1 = 0 ↔ t.1+u.1 = 0
          rw [← Int.mul_add]; simp [hc]
        rw [hz]
        cases intIsZero (t.1.add u.1) <;> simp only [Bool.cond_false, Bool.cond_true]
        · change (c*(t.1+u.1),_) :: scaledNum c (k q) = _
          rw [Int.mul_add, hk]; rfl
        · exact hk q
    · change (_,_) :: scaledNum c (k (u::q)) = _
      rw [hk]; rfl

private theorem scaled_addP {c : ℤ} (hc : c ≠ 0) (p q : CPoly) :
    scaledNum c (addP p q) = addP (scaledNum c p) (scaledNum c q) := by
  induction p generalizing q with
  | nil => rfl
  | cons t p ih => exact scaledAux hc t (addP p) (addP (scaledNum c p)) ih q

private theorem scaled_shift (c z : ℤ) (m : ℕ) (p : CPoly) :
    scaledNum c (shiftP z m p) = shiftP (c*z) m p := by
  induction p with
  | nil => rfl
  | cons t p ih =>
    change (_,_) :: scaledNum c (shiftP z m p) = (_,_) :: shiftP (c*z) m p
    rw [ih]
    change (c*(z*t.1),_) :: _ = ((c*z)*t.1,_) :: _
    rw [Int.mul_assoc]

private theorem scaled_pairUp {c : ℤ} (hc : c ≠ 0) (ps : List CPoly) :
    (pairUp ps).map (scaledNum c) = pairUp (ps.map (scaledNum c)) := by
  match ps with
  | [] => rfl
  | [_] => rfl
  | p::q::ts =>
    change scaledNum c (addP p q) :: (pairUp ts).map _ = _ :: pairUp (ts.map _)
    rw [scaled_addP hc, scaled_pairUp hc ts]

private theorem scaled_rounds {c : ℤ} (hc : c ≠ 0) (n : ℕ) (ps : List CPoly) :
    scaledNum c (sumRounds n ps) = sumRounds n (ps.map (scaledNum c)) := by
  induction n generalizing ps with
  | zero =>
    induction ps with
    | nil => rfl
    | cons p ps ih =>
      change scaledNum c (addP p (sumRounds 0 ps)) = _
      rw [scaled_addP hc, ih]; rfl
  | succ n ih =>
    match ps with
    | [] => rfl
    | [p] => rfl
    | p::q::ts =>
      change scaledNum c (sumRounds n (pairUp (p::q::ts))) = _
      rw [ih, scaled_pairUp hc]; rfl

private theorem scaled_mulP {c : ℤ} (hc : c ≠ 0) (p q : CPoly) :
    scaledNum c (mulP p q) = mulP (scaledNum c p) q := by
  let shifts (r : CPoly) := List.rec (motive := fun _ : CPoly => List CPoly) []
    (fun t _ rest => shiftP t.1 t.2 q :: rest) r
  have hm : (shifts p).map (scaledNum c) = shifts (scaledNum c p) := by
    induction p with
    | nil => rfl
    | cons t p ih =>
      change scaledNum c (shiftP t.1 t.2 q) :: (shifts p).map _ = _
      rw [scaled_shift, ih]; rfl
  have hl := congrArg List.length hm
  simp only [List.length_map] at hl
  change scaledNum c (sumRounds (shifts p).length (shifts p)) = sumRounds _ _
  rw [scaled_rounds hc, hm, hl]

private theorem scaled_orAll (c : ℤ) (p : CPoly) : orAll (scaledNum c p) = orAll p := by
  induction p with
  | nil => rfl
  | cons t p ih => change _ ||| orAll (scaledNum c p) = _ ||| orAll p; rw [ih]

@[expose] def scaledPoly (c : ℤ) (d : ℕ) (p : Poly) : Poly :=
  ⟨scaledNum c p.num,d*p.den⟩

@[expose] def scaledWindow (c : ℤ) (d : ℕ) (w : Window) : Window :=
  ⟨w.terms.map (fun (i,p) => (i,scaledPoly c d p)),w.cut⟩

private theorem scaled_empty (c : ℤ) (d : ℕ) (p : Poly) :
    (scaledPoly c d p).num.isEmpty = p.num.isEmpty := by
  cases p with | mk t n => cases t <;> rfl

private theorem scaled_scale (c s : ℤ) (d : ℕ) (p : Poly) :
    ((scaledPoly c d p).scale s).num = scaledNum c (p.scale s).num := by
  unfold Poly.scale
  split
  · rfl
  · change shiftP s 0 (scaledNum c p.num) = scaledNum c (shiftP s 0 p.num)
    induction p.num with
    | nil => rfl
    | cons t ts ih =>
      change (s * (c*t.1),_) :: shiftP s 0 (scaledNum c ts) =
        (c * (s*t.1),_) :: scaledNum c (shiftP s 0 ts)
      rw [Int.mul_left_comm, ih]

private theorem scaled_poly_add {c : ℤ} {d : ℕ} (hc : c ≠ 0) (hd : 0 < d) (p q : Poly) :
    (scaledPoly c d p).add (scaledPoly c d q) = scaledPoly c d (p.add q) := by
  unfold Poly.add
  simp only [scaled_empty]
  split <;> try rfl
  split <;> try rfl
  simp only [show ∀ a : Poly, (scaledPoly c d a).den = d*a.den from fun _ => rfl,
    Nat.gcd_mul_left, Nat.mul_div_mul_left _ _ hd, scaled_scale]
  unfold scaledPoly
  rw [scaled_addP hc, Nat.mul_assoc]

private theorem scaled_poly_mul {c : ℤ} (hc : c ≠ 0) (d : ℕ) (p q : Poly) :
    (scaledPoly c d p).mul [] q = (p.mul [] q).map (scaledPoly c d) := by
  unfold Poly.mul Branch.checkedMul
  simp only [scaledPoly, scaled_orAll]
  cases noCarry (orAll p.num) (orAll q.num) with
  | false => rfl
  | true =>
    change some (Poly.mk (mulP (scaledNum c p.num) q.num) ((d*p.den)*q.den)) =
      some (Poly.mk (scaledNum c (mulP p.num q.num)) (d*(p.den*q.den)))
    rw [scaled_mulP hc, Nat.mul_assoc]

private def scaledTerms (c : ℤ) (d : ℕ) (ts : Terms) : Terms :=
  ts.map fun (i,p) => (i,scaledPoly c d p)

private theorem scaled_insert {c : ℤ} {d : ℕ} (hc : c ≠ 0) (hd : 0 < d) (i : ℤ) (p : Poly) (ts : Terms) :
    insertTerm i (scaledPoly c d p) (scaledTerms c d ts) = scaledTerms c d (insertTerm i p ts) := by
  induction ts with
  | nil =>
    simp [scaledTerms, insertTerm, scaled_empty]
    split <;> rfl
  | cons t ts ih =>
    obtain ⟨j,q⟩ := t
    change insertTerm _ _ ((j,scaledPoly c d q) :: _) = _
    simp only [insertTerm, scaled_empty, scaled_poly_add hc hd]
    split <;> try rfl
    split <;> try rfl
    split
    · split <;> rfl
    · exact congrArg ((j,scaledPoly c d q)::·) ih

private theorem scaled_bound (c : ℤ) (d : ℕ) (w : Window) :
    (scaledWindow c d w).bound = w.bound := by
  obtain ⟨ts,cut⟩ := w
  cases ts <;> rfl

private theorem fold_map_result {α β : Type} (f g : β → α → Option β) (v : β → β)
    (h : ∀ b a, g (v b) a = (f b a).map v) (xs : List α) (init : β) :
    xs.foldlM g (v init) = (xs.foldlM f init).map v := by
  induction xs generalizing init with
  | nil => rfl
  | cons a xs ih => simp only [List.foldlM_cons, h]; cases f init a <;> simp [ih]

private def addTerm (cut : Order) (t u : ℤ × Poly) (acc : Terms) : Option Terms := do
  if !Order.below (t.1+u.1) cut then return acc
  return insertTerm (t.1+u.1) (← t.2.mul [] u.2) acc

private theorem addTerm_scaled {c : ℤ} {d : ℕ} (hc : c ≠ 0) (hd : 0 < d) (cut : Order)
    (t u : ℤ × Poly) (acc : Terms) :
    addTerm cut (t.1,scaledPoly c d t.2) u (scaledTerms c d acc) =
      (addTerm cut t u acc).map (scaledTerms c d) := by
  unfold addTerm
  simp only [scaled_poly_mul hc]
  split <;> try rfl
  cases t.2.mul [] u.2 <;> simp [scaled_insert hc hd]

private def termsProduct (cut : Order) (as bs : Terms) : Option Terms :=
  as.foldlM (fun acc t => bs.foldlM (fun a u => addTerm cut t u a) acc) []

private theorem scaled_terms_mul {c : ℤ} {d : ℕ} (hc : c ≠ 0) (hd : 0 < d)
    (cut : Order) (as bs : Terms) :
    termsProduct cut (scaledTerms c d as) bs = (termsProduct cut as bs).map (scaledTerms c d) := by
  unfold termsProduct scaledTerms
  rw [List.foldlM_map]
  apply fold_map_result _ _ (scaledTerms c d) _ as []
  intro acc t
  apply fold_map_result
  intro s u
  exact addTerm_scaled hc hd cut t u s

private theorem mul_terms (a b : Window) :
    a.mul [] b =
      let cut := (a.cut.plus b.bound).lower (b.cut.plus a.bound)
      (termsProduct cut a.terms b.terms).map (Window.mk · cut) := by
  let cut := (a.cut.plus b.bound).lower (b.cut.plus a.bound)
  change ((termsProduct cut a.terms b.terms).bind (fun ts => some (Window.mk ts cut))) =
    (termsProduct cut a.terms b.terms).map (Window.mk · cut)
  cases termsProduct cut a.terms b.terms <;> rfl

theorem scaled_window_mul {c : ℤ} {d : ℕ} (hc : c ≠ 0) (hd : 0 < d) (a b : Window) :
    (scaledWindow c d a).mul [] b = (a.mul [] b).map (scaledWindow c d) := by
  simp only [mul_terms, scaled_bound]
  let cut := (a.cut.plus b.bound).lower (b.cut.plus a.bound)
  change ((termsProduct cut (scaledTerms c d a.terms) b.terms).map _) = _
  rw [scaled_terms_mul hc hd]
  cases termsProduct cut a.terms b.terms <;> rfl


private theorem mulResult_scaled {c : ℤ} {d : ℕ} (hc : c ≠ 0) (hd : 0 < d) (a b : Option Window) :
    mulResult (a.map (scaledWindow c d)) b = (mulResult a b).map (scaledWindow c d) := by
  cases a <;> cases b <;> simp [mulResult, mul_eq, scaled_window_mul hc hd]

private theorem digits_cons {k : Context} (i : Image k) (xs : List (Image k)) (m : ℕ) (a : Option Window) :
    evalDigits (i::xs) m a =
      evalDigits xs (m / 256) (bif Nat.beq (m % 256) 0 then a else mulResult a (i.apply (m%256))) := by
  cases m with
  | zero => cases xs <;> rfl
  | succ m => rfl

private theorem digits_scaled {k : Context} {c : ℤ} {d : ℕ} (hc : c ≠ 0) (hd : 0 < d)
    (xs : List (Image k)) (m : ℕ) (a : Option Window) :
    evalDigits xs m (a.map (scaledWindow c d)) = (evalDigits xs m a).map (scaledWindow c d) := by
  induction xs generalizing m a with
  | nil => rfl
  | cons i xs ih =>
    rw [digits_cons,digits_cons]
    cases Nat.beq (m%256) 0 <;> simp [ih,mulResult_scaled hc hd]

private theorem digits_append {k : Context} (xs ys : List (Image k)) (m : ℕ) (a : Option Window) :
    evalDigits (xs++ys) m a = evalDigits ys (m / 256^xs.length) (evalDigits xs m a) := by
  induction xs generalizing m a with
  | nil => simp; rfl
  | cons i xs ih =>
    rw [List.cons_append,digits_cons,digits_cons,ih,List.length_cons,pow_succ',Nat.div_div_eq_div_mul]

private theorem digits_mod {k : Context} (xs : List (Image k)) (m : ℕ) (a : Option Window) :
    evalDigits xs (m % 256^xs.length) a = evalDigits xs m a := by
  induction xs generalizing m a with
  | nil => rfl
  | cons i xs ih =>
    rw [digits_cons,digits_cons,List.length_cons,pow_succ',Nat.mod_mul_right_div_self,Nat.mod_mul_right_mod,ih]

private theorem scalar_eq (k : Context) {c : ℤ} {d : ℕ} (hc : c ≠ 0) (hd : 0 < d) :
    k.eval (.coeff ⟨[(c,0)],d⟩) = some (scaledWindow c d (.single 0 .one)) := by
  have hk : intIsZero c = false := Bool.eq_false_iff.mpr fun h => hc ((intIsZero_iff c).mp h)
  have hp : 0 < 256 ^ k.arity := Nat.pow_pos (by decide)
  simp [Context.eval,expand,Poly.valid,Branch.inScope,Branch.termsFit,Branch.requireB,hd,hk,hp,
    Poly.reduce,Mode.pairs,reducePairs,Window.single,Poly.one,Branch.one,scaledWindow,scaledPoly,scaledNum]

/-- One literal window for an initial sequence of image powers with unit coefficient. -/
structure PrefixValue {k : Context} (xs : List (Image k)) where
  code : ℕ
  value : Window
  check : evalDigits xs code (some (.single 0 .one)) = some value

@[expose] def prefixValue {k : Context} (xs : List (Image k)) (cs : List (PrefixValue xs)) (m : ℕ) :
    Option Window :=
  List.rec (evalDigits xs m (some (.single 0 .one)))
    (fun c _ rest => bif Nat.beq m c.code then some c.value else rest) cs

private theorem prefixValue_eq {k : Context} (xs : List (Image k)) (cs : List (PrefixValue xs)) (m : ℕ) :
    prefixValue xs cs m = evalDigits xs m (some (.single 0 .one)) := by
  induction cs with
  | nil => rfl
  | cons c cs ih =>
    change (bif Nat.beq m c.code then some c.value else prefixValue xs cs m) = _
    cases h : Nat.beq m c.code with
    | false => exact ih
    | true => rw [Nat.beq_eq.mp h]; exact c.check.symm


/-- The checked prefix table is shared by every source coefficient and every source row. -/
structure PrefixPlan (k : Context) where
  front : List (Image k)
  back : List (Image k)
  values : List (PrefixValue front)
  modulus : ℕ
  modulus_eq : modulus = 256^front.length

@[expose] def PrefixPlan.term {k : Context} (plan : PrefixPlan k) (d : ℕ) (t : ℤ × ℕ) :
    Option Window :=
  if t.1 ≠ 0 ∧ 0 < d then
    let w := prefixValue plan.front plan.values (t.2 % plan.modulus)
    evalDigits plan.back (t.2 / plan.modulus) (w.map (scaledWindow t.1 d))
  else evalDigits (plan.front ++ plan.back) t.2 (k.eval (.coeff ⟨[(t.1,0)],d⟩))

theorem prefixTerm_eq {k : Context} (plan : PrefixPlan k) (d : ℕ) (t : ℤ × ℕ) :
    plan.term d t = evalDigits (plan.front ++ plan.back) t.2 (k.eval (.coeff ⟨[(t.1,0)],d⟩)) := by
  unfold PrefixPlan.term
  split
  next h =>
    rw [digits_append,scalar_eq k h.1 h.2,plan.modulus_eq,prefixValue_eq,digits_mod]
    exact congrArg (evalDigits plan.back _) (digits_scaled h.1 h.2 _ _ (some (.single 0 .one))).symm
  · rfl

@[expose] def prefixSegment {k : Context} (plan : PrefixPlan k) (p : Poly) (s n : ℕ)
    (acc : Option Window) :=
  ((p.num.drop s).take n).foldl (fun a t => addResult a (plan.term p.den t)) acc

theorem prefixSegment_check {k : Context} (plan : PrefixPlan k) (p : Poly) (s n : ℕ)
    (acc : Option Window) (w : Window)
    (h : ((prefixSegment plan p s n acc).map view == some (view w)) = true) :
    segment k (plan.front ++ plan.back) p s n acc = some w := by
  simpa only [prefixSegment, prefixTerm_eq,segment] using sameWindow _ w h

end
end QS.Cert.Place.SeriesReplay
