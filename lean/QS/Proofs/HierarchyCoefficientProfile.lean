module

public import QS.Proofs.HierarchyCoefficientSymbols

/-! Profile composition in the same complex coefficient variables as the
field equations. Successive transverse derivatives invert the moment transform
at the origin. Thus every Cartesian derivative in the chain rule is fixed by
the complex moments of just its own homogeneous degree. -/

@[expose] public section
namespace QS.Hierarchy.Coefficients

open DirectionalJets ProfileJet ProfileJet.Fibre

def repeatedly {α : Type} (f : α → α) : ℕ → α → α
  | 0,a => a
  | n+1,a => f (repeatedly f n a)

def cartesian (g : Bool) (a b : ℕ) : P :=
  if a+b ≤ 4 then repeatedly dx a (repeatedly dy b (field (if g then .G else .F))) 0 0
  else .atom (.cart g a b)

theorem cartesian_value {A : ResidualSeries} {x : AxisLetters} {I : Set ℝ} {n : ℕ}
    (d : A.Satisfies x I n) {s : ℝ} (hs : s ∈ I) (g : Bool) (a b : ℕ) :
    (cartesian g a b).value (val A x s) = val A x s (.cart g a b) := by
  let z := fun i j => val A x s (.cart g i j)
  let u := field (if g then .G else .F)
  have base (i j : ℕ) : (u i j).value (val A x s) = moment z i j := by
    cases g <;> rw [show u i j = field _ i j from rfl,field_value d hs]
    · exact (d.fields_F s hs i j).symm
    · exact (d.fields_G s hs i j).symm
  have imag : (X 0).value (val A x s) = Complex.I := d.normalized.imaginary s hs
  have yp (b i j : ℕ) (h : i+j+b ≤ 4) :
      (repeatedly dy b u i j).value (val A x s) = moment (fun k l => z k (l+b)) i j := by
    induction b generalizing i j with
    | zero => simpa [repeatedly] using base i j
    | succ b ih =>
      rw [show (fun k l => z k (l+(b+1))) = (fun k l => z k ((l+1)+b)) by simp [Nat.add_assoc,Nat.add_comm,Nat.add_left_comm]]
      rw [moment_dy (fun k l => z k (l+b)) (by omega : i+j ≤ 4)]
      simp [repeatedly,dy,rat,ih _ _ (by omega : i+1+j+b ≤ 4),ih _ _ (by omega : i+(j+1)+b ≤ 4),
        imag,JetPoly.value]
  have xp (a i j : ℕ) (h : i+j+a+b ≤ 4) :
      (repeatedly dx a (repeatedly dy b u) i j).value (val A x s) =
        moment (fun k l => z (k+a) (l+b)) i j := by
    induction a generalizing i j with
    | zero => simpa [repeatedly] using yp b i j (by omega)
    | succ a ih =>
      rw [show (fun k l => z (k+(a+1)) (l+b)) = (fun k l => z ((k+1)+a) (l+b)) by simp [Nat.add_assoc,Nat.add_comm,Nat.add_left_comm]]
      rw [moment_dx (fun k l => z (k+a) (l+b)) (by omega : i+j ≤ 4)]
      simp [repeatedly,dx,rat,ih _ _ (by omega : i+1+j+a+b ≤ 4),ih _ _ (by omega : i+(j+1)+a+b ≤ 4),
        JetPoly.value]
  unfold cartesian
  split
  · rename_i h
    simpa [u,moment,z] using xp a 0 0 (by omega)
  · rfl

def hJet (i j : ℕ) : P :=
  if i=0 ∧ j=0 then 0 else
    if j=0 ∧ 1 ≤ i ∧ i ≤ 4 then X (7+(i-1)) else .atom (.h i j)

def logJet (i j : ℕ) : P :=
  if 1 ≤ i+j ∧ i+j ≤ 3 then X (10+(i+j)*(i+j+1)/2+j) else .atom (.logJet i j)

def weight0 : P := 2 * X 0 * (X 1 * X 6 - X 2 * X 5)

theorem hJet_value {A : ResidualSeries} {x : AxisLetters} {I : Set ℝ} {n : ℕ}
    (d : A.Satisfies x I n) {s : ℝ} (hs : s ∈ I) (i j : ℕ) :
    (hJet i j).value (val A x s) = (A.profile.h i j : ℂ) := by
  unfold hJet
  split
  · obtain ⟨rfl,rfl⟩ := ‹_ ∧ _›; simp [JetPoly.value,d.normalized.zero]
  · split
    · obtain ⟨rfl,hi,hu⟩ := ‹_ ∧ _ ∧ _›
      simpa [Nat.sub_add_cancel hi,X,JetPoly.value,val] using d.normalized.pure_h s hs (i-1) (by omega)
    · rfl

theorem logJet_value {A : ResidualSeries} {x : AxisLetters} {I : Set ℝ} {n : ℕ}
    (d : A.Satisfies x I n) {s : ℝ} (hs : s ∈ I) (i j : ℕ) :
    (logJet i j).value (val A x s) = (A.profile.L i j : ℂ) := by
  unfold logJet
  split
  · exact d.normalized.logs s hs i j ‹_ ∧ _›.1 ‹_ ∧ _›.2
  · rfl

def profileLetter : Letter → P
  | .h i j => hJet i j
  | .L i j => logJet i j
  | .G => 0

def profileEq (i j : ℕ) : P := bind profileLetter (profileDerivative i j)

theorem profileEq_zero {A : ResidualSeries} {x : AxisLetters} {I : Set ℝ} {n : ℕ}
    (d : A.Satisfies x I n) {s : ℝ} (hs : s ∈ I) (i j : ℕ) :
    (profileEq i j).value (val A x s) = 0 := by
  have h (k : Letter) : (profileLetter k).value (val A x s) = (A.profile.hLetter k : ℂ) := by
    cases k <;> first | exact hJet_value d hs .. | exact logJet_value d hs .. | simp [profileLetter,ProfileSeries.hLetter,JetPoly.value]
  rw [profileEq,value_bind,funext h,complex_value,d.normalized.relation,Complex.ofReal_zero]

def wLetter : Weight.Sym → P
  | .weight => weight0
  | .logJet i j => logJet i j

def prof (w : Bool) (i j : ℕ) : P := if w then bind wLetter (Weight.jets i j) else hJet i j

theorem prof_value {A : ResidualSeries} {x : AxisLetters} {I : Set ℝ} {n : ℕ}
    (d : A.Satisfies x I n) {s : ℝ} (hs : s ∈ I) (w : Bool) (i j : ℕ) :
    (prof w i j).value (val A x s) = ((if w then A.profile.weight i j else A.profile.h i j : ℝ) : ℂ) := by
  have h (k : Weight.Sym) : (wLetter k).value (val A x s) = (A.profile.wLetter k : ℂ) := by
    cases k with
    | logJet i j => exact logJet_value d hs i j
    | weight =>
      rw [wLetter,weight0,JetPoly.value_mul,JetPoly.value_mul,JetPoly.value_sub,JetPoly.value_mul,JetPoly.value_mul]
      simpa [X,val,JetPoly.value,ProfileSeries.wLetter,d.normalized.imaginary s hs] using (d.normalized.weight_value s hs).symm
  cases w
  · exact hJet_value d hs i j
  · exact (value_bind ..).trans (by rw [funext h,complex_value]; rfl)

def power (p : P) : ℕ → P
  | 0 => 1
  | n+1 => p * power p n

theorem power_value (v : Sym → ℂ) (p : P) (n : ℕ) : (power p n).value v = p.value v ^ n := by
  induction n <;> simp [power, *, pow_succ',JetPoly.value]

def momentP (z : ℕ → ℕ → P) (a b : ℕ) : P :=
  rat (1/(2^(a+b) * a.factorial * b.factorial)) *
    sumRange (a+1) (fun u => sumRange (b+1) (fun v =>
      rat (a.choose (a-u)) * rat (b.choose (b-v)) * power (-(X 0)) (a-u) * power (X 0) (b-v) *
        z (u+v) (a-u+(b-v))))

theorem momentP_value {v : Sym → ℂ} (h : v (.axis 0) = Complex.I) (z : ℕ → ℕ → P) (a b : ℕ) :
    (momentP z a b).value v = moment (fun i j => (z i j).value v) a b := by
  simp [momentP,moment,Finset.Nat.antidiagonal_eq_map,Finset.sum_map,Function.Embedding.coeFn_mk,value_sumRange,power_value,rat,
    X,JetPoly.value,h,div_eq_inv_mul]
  exact Or.inl rfl

def compLetter (w : Bool) : Composition.Sym → P
  | .u i j => cartesian false i j
  | .v i j => cartesian true i j
  | .profile i j => prof w i j

def composition (w : Bool) (i j : ℕ) : P :=
  momentP (fun a b => bind (compLetter w) (Composition.coefficient a b)) i j

theorem composition_value {A : ResidualSeries} {x : AxisLetters} {I : Set ℝ} {n : ℕ}
    (d : A.Satisfies x I n) {s : ℝ} (hs : s ∈ I) (w : Bool) (i j : ℕ) :
    (composition w i j).value (val A x s) =
      ProfileSeries.composed (if w then A.profile.weight else A.profile.h) (A.F s) (A.G s) i j := by
  let v : Composition.Sym → ℝ
    | .u a b => A.F s a b | .v a b => A.G s a b
    | .profile a b => (if w then A.profile.weight else A.profile.h) a b
  have h (k) : (compLetter w k).value (val A x s) = (v k : ℂ) := by
    cases k with
    | u a b => exact cartesian_value d hs false a b
    | v a b => exact cartesian_value d hs true a b
    | profile a b => cases w <;> exact prof_value d hs _ a b
  rw [composition,momentP_value (d.normalized.imaginary s hs),ProfileSeries.composed]
  congr 1
  funext a b
  rw [value_bind,funext h,complex_value]
  rfl

end QS.Hierarchy.Coefficients
