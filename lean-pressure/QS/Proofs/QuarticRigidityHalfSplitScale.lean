module

public import QS.Proofs.QuarticRigidityHalfSplitGuards
import QS.Lib.CertSum
import Mathlib.Tactic.Ring
import Mathlib.Data.List.Induction

/-! Movement of a positive common factor through the exact list operations.
The final products can otherwise have every integer a multiple of 2^64.
That makes different arithmetic expressions collide in the kernel cache.
All equalities here are list identities, without conversion to ring values. -/

@[expose] public section

namespace QS.Quartic.Ellipse.Half.Split

open QS.Cert PressureInput

noncomputable section

def times (c : ℤ) (x : ℤ × ℕ) : ℤ × ℕ := (c * x.1, x.2)
def sc (c : ℤ) (p : CPoly) : CPoly := p.map (times c)

theorem sc_cons (c : ℤ) (x : ℤ × ℕ) (p : CPoly) :
    sc c (x :: p) = times c x :: sc c p := rfl

theorem sc_shift (c : ℤ) (p : CPoly) : shiftP c 0 p = sc c p := by
  induction p with
  | nil => rfl
  | cons x xs ih =>
    rw [shiftP_cons, sc_cons, ih]
    change (c * x.1, 0 + x.2) :: _ = _
    rw [zero_add]
    rfl

theorem sc_one (p : CPoly) : sc 1 p = p := by
  simp [sc, show times 1 = id by funext x; simp [times]]

theorem sc_sc (a b : ℤ) (p : CPoly) : sc a (sc b p) = sc (a*b) p := by
  simp [sc, times, Function.comp_def, mul_assoc]

theorem sc_neg (c : ℤ) (p : CPoly) : negP (sc c p) = sc c (negP p) := by
  induction p with
  | nil => rfl
  | cons x xs ih =>
    change (- (c * x.1), x.2) :: negP (sc c xs) = (c * -x.1, x.2) :: sc c (negP xs)
    rw [ih, mul_neg]

private theorem sc_aux {c : ℤ} (hc : c ≠ 0) (x : ℤ × ℕ) (k f : CPoly → CPoly)
    (hk : ∀ ys, f (sc c ys) = sc c (k ys)) (p : CPoly) :
    addAux (times c x) f (sc c p) = sc c (addAux x k p) := by
  induction p with
  | nil =>
    change times c x :: f (sc c []) = times c x :: sc c (k [])
    rw [hk]
  | cons y ys ih =>
    rw [sc_cons, addAux_cons, addAux_cons]
    cases h : Nat.blt x.2 y.2
    · cases g : Nat.beq x.2 y.2
      · simp only [times, h, g, Bool.cond_false, sc_cons] at ih ⊢
        rw [ih]
      · have hz : intIsZero (Int.add (times c x).1 (times c y).1) =
            intIsZero (Int.add x.1 y.1) := by
          apply Bool.eq_iff_iff.mpr
          rw [intIsZero_iff, intIsZero_iff]
          change (c*x.1 + c*y.1 = 0) ↔ (x.1+y.1 = 0)
          rw [← mul_add, mul_eq_zero, or_iff_right hc]
        simp only [show (times c x).2 = x.2 from rfl, show (times c y).2 = y.2 from rfl,
          h, g, Bool.cond_false, Bool.cond_true, hz, hk]
        cases intIsZero (Int.add x.1 y.1)
        · change (c*x.1+c*y.1, x.2) :: sc c (k ys) = (c*(x.1+y.1), x.2) :: sc c (k ys)
          rw [mul_add]
        · rfl
    · have hk' := hk (y :: ys)
      rw [sc_cons] at hk'
      simp only [show (times c x).2 = x.2 from rfl, show (times c y).2 = y.2 from rfl,
        h, Bool.cond_true, hk', sc_cons]

theorem sc_add {c : ℤ} (hc : c ≠ 0) (p q : CPoly) :
    addP (sc c p) (sc c q) = sc c (addP p q) := by
  induction p generalizing q with
  | nil => rfl
  | cons x xs ih =>
    rw [sc_cons, addP_cons, addP_cons]
    exact sc_aux hc x _ _ ih q

theorem sc_red {c : ℤ} (hc : c ≠ 0) (p : CPoly) : redP (sc c p) = sc c (redP p) := by
  induction p with
  | nil => rfl
  | cons x xs ih =>
    change addAux (times c (x.1,redCode x.2)) id (redP (sc c xs)) =
      sc c (addAux (x.1,redCode x.2) id (redP xs))
    rw [ih]
    exact sc_aux hc _ id id (fun _ => rfl) _

private theorem pairs_sc {c : ℤ} (hc : c ≠ 0) (ps : List CPoly) :
    pairUp (ps.map (sc c)) = (pairUp ps).map (sc c) := by
  induction ps using List.twoStepInduction with
  | nil => rfl
  | singleton => rfl
  | cons_cons p q ps ih _ =>
    change addP (sc c p) (sc c q) :: pairUp (ps.map (sc c)) =
      sc c (addP p q) :: (pairUp ps).map (sc c)
    rw [sc_add hc, ih]

private theorem rounds_sc {c : ℤ} (hc : c ≠ 0) (n : ℕ) (ps : List CPoly) :
    sumRounds n (ps.map (sc c)) = sc c (sumRounds n ps) := by
  induction n generalizing ps with
  | zero =>
    induction ps with
    | nil => rfl
    | cons p ps ih =>
      change addP (sc c p) (sumRounds 0 (ps.map (sc c))) = sc c (addP p (sumRounds 0 ps))
      rw [ih, sc_add hc]
  | succ n ih =>
    match ps with
    | [] => rfl
    | [_] => rfl
    | p :: q :: qs =>
      change sumRounds n (pairUp ((p :: q :: qs).map (sc c))) =
        sc c (sumRounds n (pairUp (p :: q :: qs)))
      rw [pairs_sc hc, ih]

private theorem shift_sc (a b : ℤ) (x : ℤ × ℕ) (p : CPoly) :
    shiftP (times a x).1 x.2 (sc b p) = sc (a*b) (shiftP x.1 x.2 p) := by
  induction p with
  | nil => rfl
  | cons y ys ih =>
    rw [sc_cons, shiftP_cons, shiftP_cons, sc_cons, ih]
    change ((a*x.1)*(b*y.1), x.2 + y.2) :: _ = ((a*b)*(x.1*y.1), x.2 + y.2) :: _
    rw [mul_mul_mul_comm a]

private def shifts (q p : CPoly) : List CPoly :=
  List.rec (motive := fun _ => List CPoly) [] (fun t _ r => shiftP t.1 t.2 p :: r) q

private theorem shifts_sc (a b : ℤ) (p q : CPoly) :
    shifts (sc a p) (sc b q) = (shifts p q).map (sc (a*b)) := by
  induction p with
  | nil => rfl
  | cons x xs ih =>
    change shiftP (times a x).1 x.2 (sc b q) :: shifts (sc a xs) (sc b q) =
      sc (a*b) (shiftP x.1 x.2 q) :: (shifts xs q).map (sc (a*b))
    rw [ih, shift_sc]

theorem mul_sc {a b : ℤ} (ha : a ≠ 0) (hb : b ≠ 0) (p q : CPoly) :
    mulP (sc a p) (sc b q) = sc (a*b) (mulP p q) := by
  change sumAll (shifts (sc a p) (sc b q)) = sc (a*b) (sumAll (shifts p q))
  rw [shifts_sc, sumAll, List.length_map, rounds_sc (mul_ne_zero ha hb)]
  rfl

theorem pair_sc {a b : ℤ} (ha : a ≠ 0) (hb : b ≠ 0) (p q : CPoly) :
    mulPair (sc a p) (sc b q) = sc (a*b) (mulPair p q) := by
  have len (x : ℤ) (v : CPoly) : (sc x v).length = v.length := List.length_map _
  unfold mulPair
  rw [len, len]
  cases Nat.ble p.length q.length
  · exact (mul_sc hb ha q p).trans (by rw [mul_comm, Bool.cond_false])
  · exact mul_sc ha hb p q

def mult (c : ℤ) (e : (ℕ × ℕ) × CPoly) := (e.1,sc c e.2)
def st (c : ℤ) (T : Table) := T.map (mult c)

private theorem ins_sc {c : ℤ} (hc : c ≠ 0) (e : (ℕ × ℕ) × CPoly) (T : Table) :
    insT (mult c e) (st c T) = st c (insT e T) := by
  induction T with
  | nil => rfl
  | cons f T ih =>
    change insT (mult c e) (mult c f :: st c T) = _
    rw [insT, insT]
    cases h : Nat.beq e.1.1 f.1.1 && Nat.beq e.1.2 f.1.2
    · simp only [mult, h, Bool.cond_false, st, List.map_cons] at ih ⊢
      rw [ih]
    · simp only [mult, h, Bool.cond_true, st, List.map_cons, sc_add hc]

theorem norm_sc {c : ℤ} (hc : c ≠ 0) (T : Table) :
    normT (st c T) = st c (normT T) := by
  induction T with
  | nil => rfl
  | cons e T ih =>
    change insT (mult c e) (normT (st c T)) = st c (insT e (normT T))
    rw [ih, ins_sc hc]

private theorem th_sc (n : ℕ) (c : ℤ) (T : Table) :
    thT n (st c T) = st c (thT n T) := by
  simp [thT, st, List.filter_map, Function.comp_def, mult]

theorem mulAll_sc {a b : ℤ} (ha : a ≠ 0) (hb : b ≠ 0) (T U : Table) :
    mulAll (st a T) (st b U) = st (a*b) (mulAll T U) := by
  simp [mulAll, st, mult, Function.comp_def, List.map_flatMap, List.flatMap_map, pair_sc ha hb]

def lift (a : ℕ) (x : OTab) : OTab := x.map fun t => (a*t.1, st a t.2)

theorem product_lift {a b : ℕ} (ha : a ≠ 0) (hb : b ≠ 0) (n : ℕ) (x y : OTab) :
    product n (lift a x) (lift b y) = lift (a*b) (product n x y) := by
  rcases x with _ | ⟨N,T⟩ <;> rcases y with _ | ⟨M,U⟩ <;> try rfl
  have ha' : (a : ℤ) ≠ 0 := by exact_mod_cast ha
  have hb' : (b : ℤ) ≠ 0 := by exact_mod_cast hb
  simp only [lift, Option.map_some, product, mulAll_sc ha' hb', th_sc,
    norm_sc (mul_ne_zero ha' hb'), Nat.cast_mul, mul_mul_mul_comm a N b M]

private theorem st_st (a b : ℤ) (T : Table) : st a (st b T) = st (a*b) T := by
  simp [st, mult, Function.comp_def, sc_sc]

private theorem st_one (T : Table) : st 1 T = T := by
  simp [st, show mult 1 = id by funext x; simp [mult, sc_one]]

theorem lift_one (t : OTab) : lift 1 t = t := by
  rcases t with _ | ⟨N,T⟩
  · rfl
  simp [lift, st_one]

private theorem neg_sc (a : ℤ) (T : Table) : negT (st a T) = st a (negT T) := by
  simp [st, mult, negT, Function.comp_def, sc_neg]

theorem neg_lift (a : ℕ) (t : OTab) : negO (lift a t) = lift a (negO t) := by
  rcases t with _ | ⟨N,T⟩
  · rfl
  simp only [negO, lift, Option.map_some, neg_sc]

def ratio (x y : ℕ) := bif Nat.beq x y then 1 else Nat.lcm x y / x

private theorem add_form (x y : ℕ) (T U : Table) :
    addO (some (x,T)) (some (y,U)) = some (Nat.lcm x y,
      normT (st (ratio x y) T ++ st (ratio y x) U)) := by
  by_cases h : x = y
  · subst y
    simp [addO, ratio, st_one]
  · have ne : Nat.beq x y = false :=
      Bool.eq_false_iff.mpr fun e => h (Nat.eq_of_beq_eq_true e)
    have ne' : Nat.beq y x = false :=
      Bool.eq_false_iff.mpr fun e => h (Nat.eq_of_beq_eq_true e).symm
    simp only [addO, ratio, ne, ne', Bool.cond_false, smulT, st,
      sc_shift, Nat.lcm_comm y x]
    rfl

def agree (a b c x y : ℕ) : Bool :=
  Nat.beq (Nat.lcm (a*x) (b*y)) (c * Nat.lcm x y) &&
  Nat.beq (ratio (a*x) (b*y) * a) (c * ratio x y) &&
  Nat.beq (ratio (b*y) (a*x) * b) (c * ratio y x)

def scaleOk (a b c : ℕ) : OTab → OTab → Bool
  | some (x,_), some (y,_) => agree a b c x y
  | _, _ => false

private theorem st_append (a : ℤ) (T U : Table) :
    st a (T ++ U) = st a T ++ st a U := List.map_append

theorem add_lift {a b c : ℕ} {t u T U : OTab} (hc : c ≠ 0)
    (ht : T = lift a t) (hu : U = lift b u) (hg : scaleOk a b c t u = true) :
    addO T U = lift c (addO t u) := by
  subst T U
  rcases t with _ | ⟨x,X⟩ <;> rcases u with _ | ⟨y,Y⟩ <;> try contradiction
  simp only [scaleOk, agree, Bool.and_eq_true, Nat.beq_eq] at hg
  have hc' : (c : ℤ) ≠ 0 := by exact_mod_cast hc
  simp only [lift, Option.map_some, add_form, hg.1.1]
  rw [← norm_sc hc', st_append, st_st, st_st, st_st, st_st,
      ← Nat.cast_mul, ← Nat.cast_mul, ← Nat.cast_mul, ← Nat.cast_mul, hg.1.2, hg.2]

theorem sub_lift {a b c : ℕ} {t u T U : OTab} (hc : c ≠ 0)
    (ht : T = lift a t) (hu : U = lift b u) (hg : scaleOk a b c t u = true) :
    subO T U = lift c (subO t u) := by
  apply add_lift hc ht ((congrArg negO hu).trans (neg_lift b u))
  rcases u with _ | ⟨N,L⟩ <;> rcases t with _ | ⟨M,K⟩ <;> exact hg

theorem look_sc (a : ℤ) (T : Table) (i j : ℕ) :
    lookT (st a T) i j = sc a (lookT T i j) := by
  simp [lookT, st, mult, sc, List.filter_map, List.flatMap_map, List.map_flatMap,
    Function.comp_def]

theorem coeff_lift (i j : ℕ) {a : ℕ} {t T : OTab} (ht : T = lift a t) :
    coeffO i j T = lift a (coeffO i j t) := by
  subst T
  rcases t with _ | ⟨N,L⟩
  · rfl
  simp only [lift, coeffO, Option.map_some, look_sc]
  rfl

theorem eqvKey_lift {a : ℕ} (ha : a ≠ 0) (N M : ℕ) (T U : Table) (k : ℕ × ℕ) :
    eqvKey (a*N) M (st a T) U k = eqvKey N M T U k := by
  have ha' : (a : ℤ) ≠ 0 := by exact_mod_cast ha
  unfold eqvKey
  simp only [look_sc, sc_shift, Nat.cast_mul]
  rw [sc_sc, mul_comm (M : ℤ), ← sc_sc, ← sc_sc, sc_neg, sc_add ha', sc_red ha']
  cases redP _ <;> rfl

theorem eqv_lift {a : ℕ} (ha : a ≠ 0) (t u : OTab) :
    eqvO (lift a t) u = eqvO t u := by
  rcases t with _ | ⟨N,T⟩ <;> rcases u with _ | ⟨M,U⟩ <;> try rfl
  have e : Nat.beq (a*N) 0 = Nat.beq N 0 := by
    apply Bool.eq_iff_iff.mpr
    simp only [Nat.beq_eq, mul_eq_zero, or_iff_right ha]
  simp only [lift, Option.map_some, eqvO, e, eqvKey_lift ha, List.all_append]
  simp only [st, List.all_map, Function.comp_def, mult]


def shrink (c : ℕ) (t : OTab) : OTab :=
  t.map fun a => (a.1/c, divT c a.2)

def flag (c : ℕ) (p : CPoly) : ℤ :=
  bif p.all (fun t => intIsZero (t.1 % (c : ℤ))) then 1 else 0

def summary (c : ℕ) (t : OTab) : OTab :=
  t.map fun a => (a.1, a.2.map fun e => (e.1, [(flag c e.2,orAll e.2)]))

def summaryOk (c : ℕ) : OTab → Bool
  | some (N,T) => Nat.beq (N % c) 0 && T.all fun e => e.2.all fun z => !intIsZero z.1
  | none => false

private theorem tag_spec (c : ℕ) (N : ℕ) (T : Table)
    (h : summaryOk c (summary c (some (N,T))) = true) :
    c ∣ N ∧ ∀ e ∈ T, flag c e.2 = 1 ∧ (∀ t ∈ e.2, (c : ℤ) ∣ t.1) := by
  simp only [summaryOk, summary, Option.map_some, Bool.and_eq_true, Nat.beq_eq, List.all_map,
    List.all_eq_true, Function.comp_def] at h
  refine ⟨Nat.dvd_of_mod_eq_zero h.1, fun e he => ?_⟩
  have hf : flag c e.2 ≠ 0 := by
    have := h.2 e he (flag c e.2,orAll e.2) List.mem_cons_self
    intro h0
    rw [show (flag c e.2,orAll e.2).1 = 0 from h0] at this
    contradiction
  unfold flag at hf ⊢
  cases hc : e.2.all (fun t => intIsZero (t.1 % (c : ℤ))) with
  | false => rw [hc] at hf; exact absurd rfl hf
  | true =>
    simp only [List.all_eq_true, intIsZero_iff] at hc
    exact ⟨rfl, fun t ht => Int.dvd_of_emod_eq_zero (hc t ht)⟩

theorem mark_of_summary {c : ℕ} {t r : OTab} (h : summary c t = r)
    (hg : summaryOk c r = true) : mark t = r := by
  subst r
  rcases t with _ | ⟨N,T⟩
  · contradiction
  have h := tag_spec c N T hg
  simp only [summary, mark, Option.map_some, Option.some.injEq, Prod.mk.injEq, true_and]
  apply List.map_congr_left
  intro e he
  rw [(h.2 e he).1]

theorem lift_of_summary {c : ℕ} {t r : OTab} (h : summary c t = r)
    (hg : summaryOk c r = true) : t = lift c (shrink c t) := by
  subst r
  rcases t with _ | ⟨N,T⟩
  · contradiction
  have h := tag_spec c N T hg
  simp only [lift, shrink, Option.map_some, Nat.mul_div_cancel' h.1, Option.some.injEq,
    Prod.mk.injEq, true_and, st, divT, List.map_map]
  symm
  refine Eq.trans (List.map_congr_left (g := id) ?_) (List.map_id _)
  intro e he
  simp only [Function.comp_def, mult, sc, List.map_map]
  change (e.1, _) = (e.1,e.2)
  congr 1
  refine Eq.trans (List.map_congr_left (g := id) ?_) (List.map_id _)
  intro z hz
  simp only [times, Int.mul_ediv_cancel' ((h.2 e he).2 z hz)]
  rfl

private theorem shift_const (c : ℤ) (d : ℕ) (p : CPoly) :
    shiftP d 0 (sc c p) = sc c (shiftP d 0 p) := by
  rw [sc_shift, sc_shift, sc_sc, sc_sc, mul_comm]

theorem du_lift {c : ℕ} {t s : OTab} (h : t = lift c s) : duO t = lift c (duO s) := by
  subst t
  rcases s with _ | ⟨N,T⟩
  · rfl
  simp only [duO, lift, Option.map_some, Option.some.injEq, Prod.mk.injEq, true_and]
  induction T with
  | nil => rfl
  | cons e T ih =>
    cases h : Nat.beq e.1.1 0 <;>
      simp only [duT, st, List.map_cons, List.filterMap_cons, mult, h, Bool.cond_false,
        Bool.cond_true, shift_const] at ih ⊢ <;> rw [ih]

theorem dv_lift {c : ℕ} {t s : OTab} (h : t = lift c s) : dvO t = lift c (dvO s) := by
  subst t
  rcases s with _ | ⟨N,T⟩
  · rfl
  simp only [dvO, lift, Option.map_some, Option.some.injEq, Prod.mk.injEq, true_and]
  induction T with
  | nil => rfl
  | cons e T ih =>
    cases h : Nat.beq e.1.2 0 <;>
      simp only [dvT, st, List.map_cons, List.filterMap_cons, mult, h, Bool.cond_false,
        Bool.cond_true, shift_const] at ih ⊢ <;> rw [ih]

theorem product_lower {a b : ℕ} (ha : a ≠ 0) (hb : b ≠ 0) {n : ℕ}
    {A B t u t' u' v : OTab} (ht : A = t) (hu : B = u) (hg : carry t u = true)
    (h : t = lift a t') (k : u = lift b u') (hp : product n t' u' = v) :
    mulO n A B = lift (a*b) v := by
  rw [product_eq ht hu hg, h, k, product_lift ha hb, hp]

end

end QS.Quartic.Ellipse.Half.Split
