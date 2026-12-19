module
import QS.Lib.ClockProfileApplication
meta import QS.Lib.ClockProfileApplication
open QS.ClockProfile
open QS.ClockCurve.Curve.Mixed QS.RowLift

/- Diagnostic only. Tabulate the requested coefficients in the
   interpreter. Each coefficient of a product at order j uses only
   coefficients through j, and later bumps leave these orders fixed.
   The production proofs still check the original definitions. -/

#eval (Jet.codes 2 jet_Q2_0).length
#eval (Jet.codes 3 jet_C_0).length
#eval (Jet.codes 2 jet_M_0).length

variable {s : Kind}
def tab (m : ℕ) (f : J s) : List (P s) := (List.range (m+1)).map f
def atIdx (v : List (P s)) : J s := fun i => v[i]?.getD []

def readSeries (r : State s) (I : P s) (m : ℕ) (ts : List Jet.Term) : List (P s) :=
  let v : List (List (P s)) := (List.range 43).map (fun i => tab m (r.slot I i))
  let p := fun (l : List ℕ) => l.foldr
    (fun i t => tab m (J.mul (atIdx (v[i]?.getD [])) (atIdx t))) (tab m (J.scalar (P.con 1)))
  ts.foldr (fun t a => tab m (J.add (J.mul (J.scalar (P.num t.1)) (atIdx (p t.2))) (atIdx a))) []

def step (r : State s) (m : ℕ) (I : P s) :=
  let t := (r.tilt m).phase m
  let u := if m = 3 then t.first m I else
    J.mul (J.pow t.U 2) (atIdx (readSeries t I m (Jet.codes 2 jet_Q2_0))) m
  let v := atIdx (readSeries t I m (Jet.codes 3 jet_C_0)) m
  t.complete m ((s.pivot m).dz u v) ((s.pivot m).dy u v)

def data (s : Kind) :=
  let r₂ := step s.initial 2 []
  let I := P.mul (atIdx (readSeries r₂ [] 2 (Jet.codes 2 jet_M_0)) 2) (P.con (⟨1/48,0⟩ : s.K))
  let r := step r₂ 3 I
  let u := atIdx (tab 3 (J.pow r.U 2))
  let q := P.mul (J.mul u (atIdx (readSeries r I 3 (Jet.codes 2 jet_Q2_0))) 3)
    (P.con (⟨1/3,0⟩ : s.K))
  let v := atIdx (readSeries r I 3 (Jet.codes 2 jet_M_0))
  let m := P.mul (J.mul u v 3) (P.con (⟨1/12,0⟩ : s.K))
  (q,m)
open P in
def trial (s : Kind) :=
  let (q,m) := data s
  let a := coeff { R := 1 } q + coeff { E := 1 } q * (⟨1/2,0⟩ : s.K)
  let b := coeff { R := 1, c := 1 } m
  let rest := plug s.E [] q
  let test := decide (sub (plug s.shear s.R q) (add rest (mul (con a) s.R)) = [] ∧
    a * s.recip a = 1 ∧ b * s.recip b = 1 ∧ quot m = con b)
  (test,(a.re,a.im),(b.re,b.im),q.length,m.length)
#eval trial .fast
#eval trial .linear

def nestedRead (n : ℕ) (g : J s) : J s :=
  let v : ℕ → J s := fun i => if i = 1 then g else J.scalar []
  J.read v (List.replicate (n-1) (1,[42]) ++ [(1,[1])])

def fakeQ (s : Kind) :=
  let r := nestedRead 763 (J.scalar s.E)
  let c := nestedRead 241 r
  let d := nestedRead 241 c
  nestedRead 45 d 0

def test (s : Kind) := P.sub (P.plug s.shear s.R (fakeQ s)) s.shear = []
def verify (s : Kind) : Bool := @decide (test s) (by unfold test; infer_instance)

-- In the synthetic test every term but the last is zero. Only the
-- lengths of the nested reads are taken from the decoded inputs.
/-- error: (kernel) deep recursion detected, use `set_option maxRecDepth <num>` to increase the limit -/
#guard_msgs in
-- Nested M,Q,C folds with all but the last term zero.
set_option maxHeartbeats 2000000 in
example : verify .fast = true := by decide +kernel
set_option maxRecDepth 1000000 in
-- Repeat after raising the recursion bound.
set_option maxHeartbeats 2000000 in
example : verify .fast = true := by decide +kernel
