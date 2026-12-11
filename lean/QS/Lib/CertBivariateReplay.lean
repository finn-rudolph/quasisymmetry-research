module
public import QS.Defs.CertElim
import Mathlib.Tactic.Ring

/-! A two-coordinate resultant grid. At each second coordinate, specialize the
three frozen polynomial tables to univariate polynomials and evaluate them by Horner. -/

@[expose] public section
namespace QS.Cert.BivariateReplay

def horner (x : ℕ) (p : List ℤ) : ℤ := p.foldr (fun a b => a + x*b) 0

def put (v : ℤ) : ℕ → List ℤ → List ℤ
  | 0, [] => [v]
  | 0, a::p => (v+a)::p
  | n+1, [] => 0::put v n []
  | n+1, a::p => a::put v n p

private theorem horner_put (x : ℕ) (v : ℤ) (i : ℕ) (p : List ℤ) :
    horner x (put v i p) = v*(x:ℤ)^i + horner x p := by
  induction i generalizing p with
  | zero => cases p <;> simp [put,horner,add_assoc]
  | succ i ih =>
    cases p <;> simp only [put,horner,List.foldr_cons,List.foldr_nil,pow_succ] at *
    all_goals rw [ih]; try simp only [List.foldr_nil]
    all_goals ring

def push (t : ℤ × ℕ) : CPoly → CPoly
  | [] => [t]
  | s::ts => if t.2 == s.2 then (t.1+s.1,s.2)::ts else t::s::ts

def sparse (x : ℕ) (ts : CPoly) :=
  ts.foldr (fun t a => t.1*(x:ℤ)^t.2+a) 0

private theorem sparse_push (x : ℕ) (t : ℤ × ℕ) (ts : CPoly) :
    sparse x (push t ts) = t.1*(x:ℤ)^t.2 + sparse x ts := by
  cases ts with
  | nil => simp [sparse,push]
  | cons u ts =>
    by_cases h : t.2 = u.2 <;> simp [sparse,push,h]
    ring

def project {α : Type} (term : α → ℤ × ℕ) (ts : List α) : List ℤ :=
  let groups := ts.foldl (fun a t => push (term t) a) []
  groups.foldl (fun a t => put t.1 t.2 a) []

private theorem eval_project {α : Type} (x : ℕ) (term : α → ℤ × ℕ) (ts : List α) :
    horner x (project term ts) = sparse x (ts.map term) := by
  have hd (gs : CPoly) (a : List ℤ) :
      horner x (gs.foldl (fun b t => put t.1 t.2 b) a) = sparse x gs + horner x a := by
    induction gs generalizing a with
    | nil => simp [sparse]
    | cons t gs ih =>
      rw [List.foldl_cons,ih,horner_put]
      simp [sparse]; ring
  have hs (ls : List α) (a : CPoly) :
      sparse x (ls.foldl (fun b t => push (term t) b) a) = sparse x (ls.map term) + sparse x a := by
    induction ls generalizing a with
    | nil => simp [sparse]
    | cons t ls ih =>
      rw [List.foldl_cons,ih,sparse_push]
      simp [sparse]; ring
  unfold project
  rw [hd,hs]
  simp [sparse,horner]

def polyTerm (y : ℕ) (t : ℤ × ℕ) : ℤ × ℕ :=
  (t.1 * (y^(t.2/256%256) : ℕ),t.2%256)

private theorem eval_poly (x y : ℕ) (p : CPoly) :
    evalAt [x,y] p = horner x (project (polyTerm y) p) := by
  rw [eval_project]
  induction p with
  | nil => rfl
  | cons t ts ih =>
    change t.1 * ((x^(t.2%256) * (y^(t.2/256%256) * 1) : ℕ) : ℤ) + evalAt [x,y] ts = _
    rw [ih]
    simp [sparse,polyTerm]
    ring

/-- Zero coordinates after the first two have exactly the frozen monomial semantics. -/
def tailMonomial (y : ℕ) : List ℕ → ℕ
  | [] => 1
  | b::bs => y^b * (if bs.all (· == 0) then 1 else 0)

private theorem emonoAt_nil (bs : List ℕ) : emonoAt [] bs = if bs.all (· == 0) then 1 else 0 := by
  induction bs with
  | nil => rfl
  | cons b bs ih =>
    change 0^b * emonoAt [] bs = _
    rw [ih]
    cases b <;> simp

def elimTerm (y : ℕ) (t : ℤ × List ℕ) : ℤ × ℕ :=
  (t.1 * (tailMonomial y t.2.tail : ℕ),t.2.headD 0)

private theorem emonoAt_pair (x y : ℕ) (es : List ℕ) :
    emonoAt [x,y] es = x^(es.headD 0) * tailMonomial y es.tail := by
  match es with
  | [] => rfl
  | [a] => rfl
  | a::b::ts =>
    change x^a * (y^b * emonoAt [] ts) = _
    rw [emonoAt_nil]; rfl

private theorem eval_elim (x y : ℕ) (e : Elim) :
    elimAt [x,y] e = horner x (project (elimTerm y) e) := by
  rw [eval_project]
  induction e with
  | nil => rfl
  | cons t ts ih =>
    change t.1 * (emonoAt [x,y] t.2 : ℕ) + elimAt [x,y] ts = _
    rw [ih,emonoAt_pair]
    simp [sparse,elimTerm]
    ring

abbrev Column := List (List ℤ) × List (List ℤ) × List ℤ

def column (c : ResCert) (y : ℕ) : Column :=
  (c.f.map (project (polyTerm y)), c.g.map (project (polyTerm y)), project (elimTerm y) c.elim)

private theorem eval_list (x y : ℕ) (ps : List CPoly) :
    evalAllAt [x,y] ps = (ps.map (project (polyTerm y))).map (horner x) := by
  induction ps with
  | nil => rfl
  | cons p ps ih =>
    change evalAt [x,y] p :: evalAllAt [x,y] ps = _ :: _
    rw [eval_poly,ih]

noncomputable def point (c : ResCert) (col : Column) (x : ℕ) :=
  resAtVals (2^c.K - 1) (col.1.map (horner x)) (col.2.1.map (horner x)) (c.content * horner x col.2.2)

theorem point_eq (c : ResCert) (x y : ℕ) (col : Column) (h : column c y = col) :
    resAt c [x,y] = point c col x := by
  subst col
  unfold resAt point column
  rw [eval_list,eval_list,eval_elim]
  rfl


def decodeZ (v : ℕ) : ℤ :=
  let n := v >>> 64
  bif Nat.beq (n &&& 1) 0 then .ofNat (n >>> 1) else .negSucc (n >>> 1)

abbrev PackedColumn := List (List ℕ) × List (List ℕ) × List ℕ

def unpack (p : PackedColumn) : Column :=
  (p.1.map (List.map decodeZ),p.2.1.map (List.map decodeZ),p.2.2.map decodeZ)

def checks (p : ℕ → Bool) (s n : ℕ) := (List.range' s n).all p

theorem join (p : ℕ → Bool) (s n m : ℕ) (ha : checks p s n = true)
    (hb : checks p (s+n) m = true) : checks p s (n+m) = true := by
  unfold checks at *
  rw [← List.range'_append_1,List.all_append,ha,hb]; rfl

noncomputable def goodY (c : ResCert) (a y : ℕ) :=
  checks (fun x => resAt c [x,y]) 1 a

theorem checkedY (c : ResCert) (a y : ℕ) (col : Column) (hv : column c y = col)
    (h : checks (point c col) 1 a = true) : checks (goodY c a) y 1 = true := by
  have eq : (fun x => resAt c [x,y]) = point c col := funext fun x => point_eq c x y col hv
  simp [checks,List.range',goodY,eq] at h ⊢
  exact h

theorem cover (c : ResCert) (a b : ℕ) (hd : resBounds c = [a,b])
    (h : checks (goodY c (a+1)) 1 (b+1) = true) :
    ∀ w ∈ resPoints c, resAt c w = true := by
  intro w hw
  rw [resPoints,hd] at hw
  simp [grid,List.mem_flatMap,List.mem_map] at hw
  simp only [checks,List.all_eq_true,goodY] at h
  obtain ⟨x,hx,y,hy,rfl⟩ := hw
  exact h y (by simpa using hy) x (by simpa using hx)

end QS.Cert.BivariateReplay
