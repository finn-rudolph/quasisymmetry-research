module

public import QS.Proofs.HierarchyLaurentJets
import Mathlib.Order.Interval.Finset.Nat

/-! The symbols in one coefficient equation. Axis values and affine scale are
inserted at once, and the transverse gradient components are read from the
potential. Unsolved field coefficients and their arclength derivatives remain
distinct indeterminates during elimination. -/

@[expose] public section

namespace QS.Hierarchy.Coefficients
open BishopTube DirectionalJets

inductive Field | potential | tangent | F | G | H | W
  deriving DecidableEq, Ord, Repr, Inhabited

def Field.quantity : Field → Quantity
  | .potential => .potential
  | .tangent => .tangent
  | .F => .F
  | .G => .G
  | .H => .H
  | .W => .W

inductive Sym
  | axis (j : ℕ)
  | field (q : Field) (i j : ℕ)
  | slope (q : Field) (i j : ℕ)
  | cart (g : Bool) (i j : ℕ)
  | h (i j : ℕ)
  | logJet (i j : ℕ)
  | residual (weight : Bool) (i j : ℕ)
  deriving DecidableEq, Ord, Repr, Inhabited

abbrev P := JetPoly Sym

noncomputable def val (A : ResidualSeries) (x : AxisLetters) (s : ℝ) : Sym → ℂ
  | .axis j => x s j
  | .field q i j => A.fields q.quantity i j s
  | .slope q i j => deriv (A.fields q.quantity i j) s
  | .cart g i j => if g then A.G s i j else A.F s i j
  | .h i j => A.profile.h i j
  | .logJet i j => A.profile.L i j
  | .residual true i j => A.W i j s
  | .residual false i j => A.H i j s

def X (j : ℕ) : P := .atom (.axis j)
def C (q : Field) (i j : ℕ) : P := .atom (.field q i j)
def rat (r : ℚ) : P := .coeff r

def field : Field → ℕ → ℕ → P
  | .potential,0,1 | .potential,1,0 | .potential,1,1 => 0
  | .potential,0,2 => rat (1/2) * X 20
  | .potential,2,0 => rat (1/2) * X 21
  | .tangent,0,0 | .F,0,0 => 1
  | .G,0,0 => 0
  | .F,0,1 => X 1
  | .F,1,0 => X 2
  | .G,0,1 => X 5
  | .G,1,0 => X 6
  | q,i,j => C q i j

theorem field_value {A : ResidualSeries} {x : AxisLetters} {I : Set ℝ} {n : ℕ}
    (d : A.Satisfies x I n) {s : ℝ} (hs : s ∈ I) (q : Field) (i j : ℕ) :
    (field q i j).value (val A x s) = A.fields q.quantity i j s := by
  obtain ⟨c01,c10,c11,c02,c20⟩ := d.axis.potential s hs
  obtain ⟨f00,g00,f01,f10,g01,g10⟩ := d.axis.onAxis s hs
  unfold field
  split <;> first | rfl | (simp [C,X,rat,val,Field.quantity,c01,c10,c11,c02,c20,f00,g00,
    f01,f10,g01,g10,d.axis.tangent s hs,JetPoly.value] <;> ring)

def dx (F : ℕ → ℕ → P) (i j : ℕ) : P :=
  rat (i+1) * F (i+1) j + rat (j+1) * F i (j+1)

def dy (F : ℕ → ℕ → P) (i j : ℕ) : P :=
  X 0 * (rat (i+1) * F (i+1) j - rat (j+1) * F i (j+1))

def quantity : Quantity → ℕ → ℕ → P
  | .scale,i,j =>
    if i+j=0 then 1 else if i=0 ∧ j=1 then rat (-1/2) * X 1 else
      if i=1 ∧ j=0 then rat (-1/2) * X 2 else 0
  | .kx,i,j => if i+j=0 then rat (1/2) * (X 1 + X 2) else 0
  | .ky,i,j => if i+j=0 then rat (-1/2) * X 0 * (X 1 - X 2) else 0
  | .normalX,i,j => dx (field .potential) i j
  | .normalY,i,j => dy (field .potential) i j
  | .potential,i,j => field .potential i j
  | .tangent,i,j => field .tangent i j
  | .F,i,j => field .F i j
  | .G,i,j => field .G i j
  | .H,i,j => field .H i j
  | .W,i,j => field .W i j

theorem quantity_value {A : ResidualSeries} {x : AxisLetters} {I : Set ℝ} {n : ℕ}
    (d : A.Satisfies x I n) {s : ℝ} (hs : s ∈ I) (q : Quantity) (i j : ℕ)
    (bound : q = .normalX ∨ q = .normalY → i+j ≤ 4) :
    (quantity q i j).value (val A x s) = A.fields q i j s := by
  have imag : (X 0).value (val A x s) = Complex.I := d.normalized.imaginary s hs
  cases q <;> first | rfl | exact field_value d hs _ i j | skip
  case scale =>
    rw [d.axis.scale s hs,quantity]
    split <;> simp_all [X,rat,val,JetPoly.value] <;> split_ifs <;> simp [X,rat,val,JetPoly.value] <;> ring
  case kx =>
    rw [d.axis.kx s hs,quantity]; split <;> simp [X,rat,val,JetPoly.value] <;> ring
  case ky =>
    rw [d.axis.ky s hs,quantity]
    split
    · apply (eq_div_iff (mul_ne_zero (by norm_num) Complex.I_ne_zero)).mpr
      simp [rat,JetPoly.value_mul,imag,X,JetPoly.value,val,d.normalized.imaginary s hs]
      ring_nf
      norm_num [Complex.I_sq] <;> ring
    · simp [JetPoly.value]
  case normalX =>
    rw [d.axis.normal_x hs (bound (Or.inl rfl))]
    simp [quantity,dx,field_value d hs,rat,JetPoly.value_mul,JetPoly.value_add,Field.quantity]
    simp [JetPoly.value]
  case normalY =>
    rw [d.axis.normal_y hs (bound (Or.inr rfl))]
    simp [quantity,dy,field_value d hs,rat,imag,Field.quantity]
    simp [JetPoly.value]

def slope : Quantity → ℕ → ℕ → P
  | .potential,0,0 => 1
  | .potential,i,j => .atom (.slope .potential i j)
  | .tangent,i,j => .atom (.slope .tangent i j)
  | .F,i,j => .atom (.slope .F i j)
  | .G,i,j => .atom (.slope .G i j)
  | _,_,_ => 0

theorem slope_value {A : ResidualSeries} {x : AxisLetters} {I : Set ℝ} {n : ℕ}
    (d : A.Satisfies x I n) {s : ℝ} (hs : s ∈ I) (q : Quantity) (i j : ℕ)
    (hq : q = .potential ∨ q = .tangent ∨ q = .F ∨ q = .G) :
    (slope q i j).value (val A x s) = deriv (A.fields q i j) s := by
  rcases hq with rfl | rfl | rfl | rfl <;> try rfl
  cases i <;> cases j <;> try rfl
  have e := d.axis.tangent_eq hs (i := 0) (j := 0) (by decide)
  simpa [slope,JetPoly.value,ProfileJet.Fibre.conv,d.axis.scale s hs,d.axis.tangent s hs] using e.symm

/-- Substitute expressions for letters, still retaining their factored form. -/
def bind {α β : Type} (f : α → JetPoly β) : JetPoly α → JetPoly β
  | .atom a => f a
  | .coeff c => .coeff c
  | .add a b => bind f a + bind f b
  | .mul a b => bind f a * bind f b
  | .neg a => -bind f a

theorem value_bind {α β : Type} (x : β → ℂ) (f : α → JetPoly β) (p : JetPoly α) :
    (bind f p).value x = p.value (fun a => (f a).value x) := by
  induction p <;> simp_all [bind,JetPoly.value]

theorem complex_value {α : Type} (f : α → ℝ) (p : JetPoly α) :
    p.value (fun a => (f a : ℂ)) = ((p.value f : ℝ) : ℂ) := by
  induction p <;> simp_all [JetPoly.value]

def sumRange (n : ℕ) (f : ℕ → P) : P :=
  ((List.range n).map f).foldr (· + ·) 0

theorem value_sumRange (x : Sym → ℂ) (n : ℕ) (f : ℕ → P) :
    (sumRange n f).value x = ∑ i ∈ Finset.range n, (f i).value x := by
  have aux (l : List P) : (l.foldr (· + ·) 0).value x = (l.map (JetPoly.value x)).sum := by
    induction l <;> simp_all [JetPoly.value]
  simp only [sumRange,aux,List.map_map]
  simpa [List.toFinset_range,Function.comp_def] using (List.sum_toFinset (fun i => (f i).value x) (List.nodup_range (n := n))).symm

end QS.Hierarchy.Coefficients
