module

public import QS.Defs.CertSeries
public import QS.Lib.CertMonomialReplay

/-! Curve-only specializations of the frozen window operations. Denominators and the
order of insertion are preserved exactly. -/

public section
namespace QS.Cert.Place.SeriesReplay
noncomputable section

@[expose] def scaleNum (s : ℤ) (p : Poly) : CPoly :=
  if s == 0 then [] else shifted s 0 p.num

private theorem scaleNum_eq (s : ℤ) (p : Poly) : scaleNum s p = (p.scale s).num := by
  simp only [scaleNum, Poly.scale]
  split
  · rfl
  · exact shifted_eq _ _ _

@[expose] def polyAdd (p q : Poly) : Poly :=
  if p.num.isEmpty then q else if q.num.isEmpty then p else
    let g := p.den.gcd q.den
    let a := q.den / g
    let b := p.den / g
    ⟨addP (scaleNum a p) (scaleNum b q), p.den * a⟩

private theorem polyAdd_eq : polyAdd = Poly.add := by
  funext p q
  simp only [polyAdd, Poly.add, scaleNum_eq]

@[expose] def polyMul (p q : Poly) : Option Poly :=
  let pass := match q.num with
    | [(_,0)] => true
    | _ => noCarry (orAll p.num) (orAll q.num)
  bif pass then some ⟨product p.num q.num, p.den * q.den⟩ else none

private theorem polyMul_eq : polyMul = Poly.mul [] := by
  funext p q
  unfold polyMul Poly.mul Branch.checkedMul
  have ok (a : ℕ) : noCarry a 0 = true := by
    change (Nat.beq a 0 || true || _) = true
    rw [Bool.or_true, Bool.true_or]
  simp only [product_eq]
  split
  next he =>
    rw [he, show orAll [(_,0)] = 0 from by change (0 ||| 0 : ℕ) = 0; decide +kernel, ok]
    rfl
  next =>
    cases noCarry (orAll p.num) (orAll q.num) <;> rfl

@[expose] def insert (i : ℤ) (p : Poly) (ts : Terms) : Terms :=
  List.rec (motive := fun _ : Terms => Terms)
    (if p.num.isEmpty then [] else [(i,p)])
    (fun t rest r =>
      if p.num.isEmpty then t :: rest else
      if i < t.1 then (i,p) :: t :: rest else
      if i == t.1 then
        let s := polyAdd p t.2
        if s.num.isEmpty then rest else (i,s) :: rest
      else t :: r) ts

private theorem insert_eq : insert = insertTerm := by
  funext i p ts
  induction ts with
  | nil => rfl
  | cons t ts ih =>
    obtain ⟨j,q⟩ := t
    simp only [insert, polyAdd_eq] at ih ⊢
    rw [insertTerm]
    rw [ih]

@[expose] def add (a b : Window) : Window :=
  let cut := a.cut.lower b.cut
  let ts := a.terms.foldr (fun (i,p) acc => insert i p acc) b.terms
  (Window.mk ts cut).truncate cut

theorem add_eq : add = Window.add := by
  funext a b
  simp only [add, insert_eq, Window.add]

@[expose] def mul (a b : Window) : Option Window := do
  let cut := (a.cut.plus b.bound).lower (b.cut.plus a.bound)
  let ts ← a.terms.foldlM (fun acc (i,p) =>
    b.terms.foldlM (fun acc' (j,q) => do
      if !Order.below (i+j) cut then return acc'
      return insert (i+j) (← polyMul p q) acc') acc) []
  return ⟨ts, cut⟩

theorem mul_eq : mul = Window.mul [] := by
  funext a b
  simp only [mul, insert_eq, polyMul_eq, Window.mul]

@[expose] def power (a : Window) (n : ℕ) : Option Window :=
  Nat.rec (some (.single 0 .one)) (fun _ r => r.bind (mul · a)) n

theorem power_eq (a : Window) (n : ℕ) : power a n = a.pow [] n := by
  induction n with
  | zero => rfl
  | succ n ih => change (power a n).bind _ = _; rw [ih, mul_eq]; rfl

end
end QS.Cert.Place.SeriesReplay
