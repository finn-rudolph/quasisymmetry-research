module

public import FifthStart
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.Ring

/-! A small compositional verifier for scalar sources through degree five.
Coefficient selection for the angular means is included. Each product
is a finite homogeneous convolution, checked against the next sparse table. -/

@[expose] public section

namespace QS.Fifth.SourceJet

open Polynomial Pressure RankDisk DiskRows Quartic Arithmetic Sparse QS.Fifth.Affine Step

noncomputable section

abbrev Tab := ℕ → List Atom

def Valid {d : PressureData} {S : Set ℝ} {a : ℕ} {A ω : ℝ} {y : ℕ → ℝ}
    (_ctx : Frame d S a A ω y) (t : Tab) (P : Poly) : Prop :=
  ∀ m ≤ 5, Cell d S ω y (t m) m P

def den : ℕ := 2^30 * 3^16 * 5^5

def testEq (t : Tab) (g : ℕ → List Block) : Bool :=
  (List.range 6).all (fun m => zeroHom den (-24) m (⟨-1,[t m]⟩ :: g m))

def plus (s t : Tab) (c : ℤ) (m : ℕ) : List Block := [⟨1,[s m]⟩,⟨c,[t m]⟩]

def times (s t : Tab) (m : ℕ) : List Block :=
  (List.range (m+1)).map fun i => ⟨1,[s i,t (m-i)]⟩

def spin (s t : Tab) : Bool :=
  (List.range 6).all fun m => agrees den (t m) (spinTerms (s m) m 1 .one)

def single (j : ℕ) (xs : List Atom) : Tab := fun m => if j=m then xs else []

def val0 (p : ℤ) (e d : ℕ) (c : ℤ) (i : ℕ) : Tab :=
  single 0 [⟨0,p,e,⟨d,[(c,i)]⟩⟩]

def literal (c : ℤ) (d : ℕ) : Tab := val0 0 0 d c 0
def coord (i : ℕ) : Tab := val0 0 0 1 1 (256^i)
def constOne := single 0 [mon 0 0 0]
def alongU := single 1 [mon 0 0 0]
def alongV := single 1 [mon 1 0 0]
def noTerms : Tab := fun _ => []

def takeCoeff (i : ℕ) (ts : List Atom) : List Atom :=
  (ts.filter fun t => t.i == i).map (fun t => {t with i := 0})

def pick (t : Tab) (i j : ℕ) : Tab := single 0 (takeCoeff j (t (i+j)))
def cut (t : Tab) (r : ℕ) : Tab := fun m => if m ≤ r then t m else []
def onlyDeg (t : Tab) (r : ℕ) : Tab := fun m => if r=m then t m else []

variable {d : PressureData} {S : Set ℝ} {a m : ℕ} {A ω l : ℝ} {y : ℕ → ℝ}
    {ctx : Frame d S a A ω y} {s t o : Tab} {P Q : Poly}

theorem atEq (ctx : Frame d S a A ω y) {g : ℕ → List Block}
    (h : testEq t g = true) (hm : m ≤ 5) (hl : l ∈ S) :
    factor y (d.k l) (-η d ω l) (t m) = hom y (d.k l) (-η d ω l) (g m) := by
  have hn : m ∈ List.range 6 := List.mem_range.mpr (by omega)
  have he := ctx.zero_hom hl (D:=den) (by decide) (List.all_eq_true.mp h m hn)
  simp only [hom, Block.value, List.map_cons, List.map_nil, List.sum_cons, List.prod_cons,
    List.prod_nil, mul_one, Int.cast_neg, Int.cast_one, map_neg, map_one, neg_one_mul] at he ⊢
  symm
  apply sub_eq_zero.mp
  rw [sub_eq_add_neg, add_comm]
  exact he

theorem Valid.add (hs : Valid ctx s P) (ht : Valid ctx t Q)
    (h : testEq o (plus s t 1) = true) : Valid ctx o (P+Q) := by
  intro m hm l hl
  rw [atEq ctx h hm hl, part_add, ← hs m hm l hl, ← ht m hm l hl]
  simp [plus, hom, Block.value]

theorem Valid.sub (hs : Valid ctx s P) (ht : Valid ctx t Q)
    (h : testEq o (plus s t (-1)) = true) : Valid ctx o (P-Q) := by
  intro m hm l hl
  rw [atEq ctx h hm hl, part_sub, ← hs m hm l hl, ← ht m hm l hl]
  simp [plus, hom, Block.value, sub_eq_add_neg]

theorem range_sum (f : ℕ → ℝ[X]) (n : ℕ) :
    ((List.range n).map f).sum = ∑ i ∈ Finset.range n, f i := by
  induction n with
  | zero => simp
  | succ n ih => simp [List.range_succ, ih, Finset.sum_range_succ]

theorem Valid.mul (hs : Valid ctx s P) (ht : Valid ctx t Q)
    (h : testEq o (times s t) = true) : Valid ctx o (P*Q) := by
  intro m hm l hl
  rw [atEq ctx h hm hl, part_mul, hom, times, List.map_map, range_sum]
  apply Finset.sum_congr rfl
  intro i hi
  rw [Finset.mem_range] at hi
  simp only [Function.comp_apply, Block.value, List.map_cons, List.map_nil,
    List.prod_cons, List.prod_nil, Int.cast_one, map_one, mul_one, one_mul,
    hs i (by omega) l hl, ht (m-i) (by omega) l hl]

theorem Valid.rot (hs : Valid ctx s P) (h : spin s o = true) : Valid ctx o (R P) := by
  intro m hm l hl
  have hn : m ∈ List.range 6 := List.mem_range.mpr (by omega)
  rw [ctx.same hl (List.all_eq_true.mp h m hn), spin_ok, part_rot, hs m hm l hl]
  simp [Tag.val]

theorem Valid.of_eq (hs : Valid ctx s P) (e : P = Q) : Valid ctx s Q := e ▸ hs

theorem Valid.neg (hs : Valid ctx s P) (h : testEq o (plus noTerms s (-1)) = true) :
    Valid ctx o (-P) := by
  intro m hm l hl
  rw [atEq ctx h hm hl, ← zero_sub, part_sub, ← hs m hm l hl]
  have hz : part l m 0 = 0 := part_vanish _ _ _ (fun i j _ => cf_zero i j)
  simp [plus, hom, Block.value, noTerms, data_zero, hz]

theorem Valid.same (hs : Valid ctx s P)
    (h : testEq o (fun m => [⟨1,[s m]⟩]) = true) : Valid ctx o P := by
  intro m hm l hl
  rw [atEq ctx h hm hl, ← hs m hm l hl]
  simp [hom, Block.value]

theorem Valid.through (hs : Valid ctx s P) (r : ℕ) : Valid ctx (cut s r) (Pressure.through P r) := by
  intro m hm l hl
  ext i
  rw [part_coeff]
  by_cases h : m ≤ r
  · rw [cut, ite_eq_left h, hs m hm l hl, part_coeff]
    by_cases hi : i ≤ m
    · rw [ite_eq_left hi, ite_eq_left hi, cf_through, ite_eq_left (by omega)]
    · rw [ite_eq_right hi, ite_eq_right hi]
  · rw [cut, ite_eq_right h, data_zero, coeff_zero]
    by_cases hi : i ≤ m
    · rw [ite_eq_left hi, cf_through, ite_eq_right (by omega), Pi.zero_apply]
    · rw [ite_eq_right hi]

theorem Valid.degree (hs : Valid ctx s P) (r : ℕ) : Valid ctx (onlyDeg s r) (degreePart P r) := by
  intro m hm l hl
  by_cases h : r = m
  · subst r
    rw [onlyDeg, ite_eq_left rfl, hs m hm l hl, part_deg]
  · rw [onlyDeg, ite_eq_right h, data_zero]
    exact (part_vanish _ _ _ (fun i j h' => by rw [cf_degreePart, ite_eq_right (by omega)])).symm

theorem Valid.tail (hs : Valid ctx s P) (Q : Poly) :
    Valid ctx s (P + Q * Pressure.q^3) := by
  intro m hm
  apply stay (hs m hm) (m:=6) (by omega)
  rw [add_sub_cancel_left]
  exact (q_order.pow 3).mul_left Q

theorem Valid.ax {ts : List Atom} {f : ℝ → ℝ}
    (h : ∀ l ∈ S, factor y (d.k l) (-η d ω l) ts = Polynomial.C (f l)) :
    Valid ctx (single 0 ts) (axial f) := by
  intro m hm l hl
  by_cases h0 : 0 = m
  · subst m
    rw [single, ite_eq_left rfl, h l hl, part_zero, cf_axial, ite_eq_left ⟨rfl,rfl⟩]
  · rw [single, ite_eq_right h0, data_zero]
    exact (part_vanish _ _ _ (fun i j h' => by rw [cf_axial, ite_eq_right (by omega)])).symm

theorem Valid.ax_eq {ts : List Atom} {f g : ℝ → ℝ}
    (hs : Valid ctx (single 0 ts) (axial f)) (h : ∀ l ∈ S, f l = g l) :
    Valid ctx (single 0 ts) (axial g) := by
  apply Valid.ax
  intro l hl
  have v := hs 0 (by decide) l hl
  simp only [single, ↓reduceIte, part_zero, cf_axial] at v
  rw [← h l hl]
  simpa using v

theorem take_ok (y : ℕ → ℝ) (k b : ℝ) (ts : List Atom) (i : ℕ) :
    factor y k b (takeCoeff i ts) = Polynomial.C ((factor y k b ts).coeff i) := by
  unfold takeCoeff factor
  induction ts with
  | nil => simp
  | cons t ts ih =>
    by_cases h : t.i = i <;>
      simp only [List.filter_cons, beq_iff_eq, h, ↓reduceIte, List.map_cons, List.sum_cons,
        coeff_add, map_add, ih, Atom.value, monomial_zero_left, coeff_monomial,
        Finsupp.single_apply] <;> simp [h, Ne.symm]

theorem Valid.pick (hs : Valid ctx s P) (i j : ℕ) (h : i+j ≤ 5) :
    Valid ctx (SourceJet.pick s i j) (axial (Pressure.coeff P i j)) := by
  apply Valid.ax
  intro l hl
  rw [take_ok, hs _ h l hl, part_at _ _ _ (by omega), Nat.add_sub_cancel]

theorem zero (ctx : Frame d S a A ω y) : Valid ctx noTerms 0 := by
  intro m hm l hl
  rw [noTerms, data_zero]
  exact (part_vanish _ _ _ (fun i j _ => cf_zero i j)).symm

theorem one (ctx : Frame d S a A ω y) : Valid ctx constOne 1 := by
  intro m hm l hl
  by_cases h : 0=m
  · subst m
    simp [constOne, single, factor, mon_ok, monomial_zero_left, part_zero, cf_one]
  · rw [constOne, single, ite_eq_right h, data_zero]
    exact (part_vanish _ _ _ (fun i j h' => by rw [cf_one, ite_eq_right (by omega)])).symm

theorem disk_u (ctx : Frame d S a A ω y) : Valid ctx alongU u := by
  intro m hm l hl
  by_cases h : 1=m
  · subst m
    simp [alongU, single, factor, mon_ok, monomial_zero_left, part, Finset.sum_range_succ, cf_u]
  · rw [alongU, single, ite_eq_right h, data_zero]
    exact (part_vanish _ _ _ (fun i j h' => by rw [cf_u, ite_eq_right (by omega)])).symm

theorem disk_v (ctx : Frame d S a A ω y) : Valid ctx alongV v := by
  intro m hm l hl
  by_cases h : 1=m
  · subst m
    simp [alongV, single, factor, mon_ok, part, Finset.sum_range_succ, cf_v]
  · rw [alongV, single, ite_eq_right h, data_zero]
    exact (part_vanish _ _ _ (fun i j h' => by rw [cf_v, ite_eq_right (by omega)])).symm

theorem eval_val0 (p : ℤ) (e D : ℕ) (c : ℤ) (i : ℕ) (k b : ℝ) (y : ℕ → ℝ) :
    factor y k b (val0 p e D c i 0) =
      Polynomial.C (((c:ℝ) * Cert.mono y i / D) * k^p * b^e) := by
  simp [val0, single, factor, Atom.value, Factor.atPoint, Cert.eval_cons, Cert.eval_nil,
    monomial_zero_left]

theorem number (ctx : Frame d S a A ω y) (c : ℤ) (D : ℕ) :
    Valid ctx (literal c D) (scalar ((c:ℝ)/D)) := by
  apply Valid.ax
  intro l hl
  simpa [val0, single, Cert.mono_zero] using eval_val0 0 0 D c 0 (d.k l) (-η d ω l) y

theorem variable_ok (ctx : Frame d S a A ω y) (i : ℕ) :
    Valid ctx (coord i) (scalar (y i)) := by
  apply Valid.ax
  intro l hl
  simpa [val0, single, Cert.mono_unit] using eval_val0 0 0 1 1 (256^i) (d.k l) (-η d ω l) y

theorem integer (ctx : Frame d S a A ω y) (n : ℕ) :
    Valid ctx (literal n 1) (n : Poly) := by
  apply (number ctx n 1).of_eq
  simp [scalar, axial]

end

end QS.Fifth.SourceJet

#print axioms QS.Fifth.SourceJet.Valid.mul
#print axioms QS.Fifth.SourceJet.Valid.pick
#print axioms QS.Fifth.SourceJet.Valid.rot
