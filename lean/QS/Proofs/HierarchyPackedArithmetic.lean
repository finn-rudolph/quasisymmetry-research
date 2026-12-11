module

public import QS.Proofs.HierarchyCoefficientElimination
public import QS.Lib.CertPlaceArithmetic
import QS.Lib.CertDeriv

/-! Packed evaluation of the local coefficient equations. The existing place
polynomials normalize inverse pairs. Multiplication also uses i² = -1. -/

@[expose] public section
namespace QS.Hierarchy.Packed
open Cert DirectionalJets
noncomputable section

abbrev P := Cert.Place.Poly
def pairs : Place.Pairs := [(1,3),(2,4)]

def splitI : CPoly → CPoly × CPoly
  | [] => ([],[])
  | (c,m) :: ts =>
    let (a,b) := splitI ts
    if m % 256 < 2 then ((c,m)::a,b) else (a,(-c,m-2)::b)

def foldI (p : CPoly) : CPoly :=
  if p.all (fun t => t.2 % 256 < 2) then p else
    let (a,b) := splitI p
    addP a b

private theorem eval_splitI (v : ℕ → ℂ) (hi : v 0 = Complex.I) (p : CPoly) :
    eval v (splitI p).1 + eval v (splitI p).2 = eval v p := by
  induction p with
  | nil => simp [splitI]
  | cons t ts ih =>
    obtain ⟨c,m⟩ := t
    cases e : splitI ts with
    | mk a b =>
      rw [e] at ih
      by_cases hm : m % 256 < 2
      · simp [splitI,e,hm,← ih,add_assoc]
      · have h : 2 ≤ digit m 0 := by simp [digit]; omega
        have mon := Branch.mono_remove v h
        simp [hi,Complex.I_sq] at mon
        simp [splitI,e,hm,← ih,mon]
        ring

theorem eval_foldI (v : ℕ → ℂ) (hi : v 0 = Complex.I) (p : CPoly) :
    eval v (foldI p) = eval v p := by
  unfold foldI
  split
  · rfl
  · exact (eval_addP ..).trans (eval_splitI v hi p)

def constant (q : ℚ) : P := ⟨if q.num == 0 then [] else [(q.num,0)], q.den⟩
def coord (j : ℕ) : P := ⟨Branch.coord j,1⟩

def multiply (p q : P) : Option P := do
  let s ← p.mul pairs q
  return { s with num := foldI s.num }

def Models (v : ℕ → ℂ) (p : P) (z : ℂ) := 0 < p.den ∧ p.qeval v = z

theorem mod_const (v : ℕ → ℂ) (q : ℚ) : Models v (constant q) q := by
  refine ⟨q.den_pos,?_⟩
  change (((1 / (q.den : ℚ) : ℚ) : ℂ)) * eval v (if q.num == 0 then [] else [(q.num,0)]) = q
  push_cast
  rw [Rat.cast_def q]
  split <;> rename_i h
  · simp [beq_iff_eq.mp h]
  · simp [mono_zero,div_eq_inv_mul]

theorem mod_coord (v : ℕ → ℂ) (i : ℕ) : Models v (coord i) (v i) := by
  refine ⟨Nat.zero_lt_one,?_⟩
  simp [Place.Poly.qeval,coord,Branch.eval_coord]

theorem mod_add {v : ℕ → ℂ} {p q : P} {z w : ℂ} (hp : Models v p z) (hq : Models v q w) :
    Models v (p.add q) (z+w) :=
  ⟨Place.add_den hp.1 hq.1,(Place.qeval_add v hp.1 hq.1).trans (congrArg₂ (·+·) hp.2 hq.2)⟩

theorem mod_neg {v : ℕ → ℂ} {p : P} {z : ℂ} (hp : Models v p z) : Models v p.neg (-z) :=
  ⟨hp.1,(Place.qeval_neg ..).trans (congrArg Neg.neg hp.2)⟩

theorem mod_mul {v : ℕ → ℂ} (u : Laurent.AxisUnits v) {p q s : P} {z w : ℂ}
    (hp : Models v p z) (hq : Models v q w) (h : multiply p q = some s) : Models v s (z*w) := by
  obtain ⟨r,hr,e⟩ := Option.bind_eq_some_iff.mp h
  cases Option.some.inj e
  have distinct : ∀ ij ∈ pairs, ij.1 ≠ ij.2 := by simp [pairs]
  have units : ∀ ij ∈ pairs, v ij.1 * v ij.2 = 1 := by
    simp [pairs,u.ki,u.kbi,u.k,u.kb]
  obtain ⟨hd,he⟩ := Place.mul_spec v distinct units hp.1 hq.1 hr
  refine ⟨hd,?_⟩
  change algebraMap ℚ ℂ _ * eval v (foldI r.num) = z*w
  rw [eval_foldI v u.imag]
  exact he.trans (congrArg₂ (·*·) hp.2 hq.2)

def compile {α : Type} (f : α → Option P) : JetPoly α → Option P
  | .atom i => f i
  | .coeff c => some (constant c)
  | .add a b => do return (← compile f a).add (← compile f b)
  | .mul a b => do multiply (← compile f a) (← compile f b)
  | .neg a => do return (← compile f a).neg

theorem mod_compile {α : Type} {v : ℕ → ℂ} (u : Laurent.AxisUnits v) {f : α → Option P}
    {g : α → ℂ} (ok : ∀ i a, f i = some a → Models v a (g i)) (e : JetPoly α) {p : P}
    (h : compile f e = some p) : Models v p (e.value g) := by
  induction e generalizing p with
  | atom => exact ok _ _ h
  | coeff => cases Option.some.inj h; exact mod_const ..
  | add a b ha hb =>
    obtain ⟨l,hl,h⟩ := Option.bind_eq_some_iff.mp h
    obtain ⟨r,hr,h⟩ := Option.bind_eq_some_iff.mp h
    cases Option.some.inj h
    exact mod_add (ha hl) (hb hr)
  | mul a b ha hb =>
    obtain ⟨l,hl,h⟩ := Option.bind_eq_some_iff.mp h
    obtain ⟨r,hr,h⟩ := Option.bind_eq_some_iff.mp h
    exact mod_mul u (ha hl) (hb hr) h
  | neg a ha =>
    obtain ⟨l,hl,h⟩ := Option.bind_eq_some_iff.mp h
    cases Option.some.inj h
    exact mod_neg (ha hl)

def axis (e : Quadratic.P) := compile (fun i => some (coord i)) e

theorem mod_axis {v : ℕ → ℂ} (u : Laurent.AxisUnits v) (e : Quadratic.P) {p : P}
    (h : axis e = some p) : Models v p (e.value v) :=
  mod_compile u (fun i _ eq => (Option.some.inj eq) ▸ mod_coord v i) e h

def product {α : Type} (f : α → Option P) : List α → Option P
  | [] => some (constant 1)
  | i :: is => do multiply (← f i) (← product f is)

theorem mod_product {α : Type} {v : ℕ → ℂ} (u : Laurent.AxisUnits v) {f : α → Option P}
    {g : α → ℂ} (ok : ∀ i p, f i = some p → Models v p (g i)) (l : List α) {p : P}
    (h : product f l = some p) : Models v p (l.map g).prod := by
  induction l generalizing p with
  | nil => cases Option.some.inj h; simpa using mod_const v 1
  | cons i is ih =>
    obtain ⟨a,ha,h⟩ := Option.bind_eq_some_iff.mp h
    obtain ⟨b,hb,h⟩ := Option.bind_eq_some_iff.mp h
    exact mod_mul u (ok i a ha) (ih hb) h

def term {α : Type} (f : α → Option P) (t : Laurent.Term α) : Option P := do
  let c ← axis (Laurent.termJet (⟨t.1.k,t.1.kb,t.1.im,[]⟩,t.2))
  multiply c (← product f t.1.factors)

theorem mod_term {α : Type} {v : ℕ → ℂ} (u : Laurent.AxisUnits v) {f : α → Option P}
    {g : α → ℂ} (ok : ∀ i p, f i = some p → Models v p (g i)) (t : Laurent.Term α) {p : P}
    (h : term f t = some p) : Models v p (Laurent.tval (v 1) (v 2) g t) := by
  obtain ⟨a,ha,h⟩ := Option.bind_eq_some_iff.mp h
  obtain ⟨b,hb,h⟩ := Option.bind_eq_some_iff.mp h
  have hm := mod_mul u (mod_axis u _ ha) (mod_product u ok _ hb) h
  simpa [Laurent.value_termJet u,Laurent.tval,Laurent.mval,mul_assoc] using hm

def sum {α : Type} (f : α → Option P) : List α → Option P
  | [] => some .zero
  | i :: is => do return (← f i).add (← sum f is)

theorem mod_sum {α : Type} {v : ℕ → ℂ} {f : α → Option P} {g : α → ℂ}
    (ok : ∀ i p, f i = some p → Models v p (g i)) (l : List α) {p : P}
    (h : sum f l = some p) : Models v p (l.map g).sum := by
  induction l generalizing p with
  | nil => cases Option.some.inj h; exact ⟨by decide,Place.qeval_zero _⟩
  | cons i is ih =>
    obtain ⟨a,ha,h⟩ := Option.bind_eq_some_iff.mp h
    obtain ⟨b,hb,h⟩ := Option.bind_eq_some_iff.mp h
    cases Option.some.inj h
    exact mod_add (ok i _ ha) (ih hb)

end
end QS.Hierarchy.Packed
