module

public import QS.Proofs.HierarchyCoefficientSymbols

/-! A polynomial in the local symbols for each coefficient of a Bishop equation.
The maximum input degree is inherited from the gradient and Taylor rules. -/

@[expose] public section
namespace QS.Hierarchy.Coefficients

open BishopTube DirectionalJets ProfileJet.Fibre

def coeff : Formula Quantity → ℕ → ℕ → P
  | .atom q,i,j => quantity q i j
  | .add a b,i,j => coeff a i j + coeff b i j
  | .sub a b,i,j => coeff a i j - coeff b i j
  | .mul a b,i,j => sumRange (i+1) (fun u => sumRange (j+1)
      (fun v => coeff a u v * coeff b (i-u) (j-v)))
  | .dx a,i,j => dx (coeff a) i j
  | .dy a,i,j => dy (coeff a) i j
  | .ds (.atom q),i,j => slope q i j
  | .ds _,_,_ => 0

def Supported : Formula Quantity → ℕ → Prop
  | .atom q,n => q = .normalX ∨ q = .normalY → n ≤ 4
  | .sub a b,n | .add a b,n | .mul a b,n => Supported a n ∧ Supported b n
  | .dx a,n | .dy a,n => Supported a (n+1)
  | .ds (.atom q),_ => q = .potential ∨ q = .tangent ∨ q = .F ∨ q = .G
  | .ds _,_ => False

private theorem supported_mono (e : Formula Quantity) {n m : ℕ} (h : Supported e n)
    (hm : m ≤ n) : Supported e m := by
  induction e generalizing n m with
  | atom => exact fun hq => hm.trans (h hq)
  | sub a b ha hb | add a b ha hb | mul a b ha hb => exact ⟨ha h.1 hm,hb h.2 hm⟩
  | dx a ih | dy a ih => exact ih h (by omega)
  | ds a ih => cases a <;> exact h

theorem coeff_value {A : ResidualSeries} {x : AxisLetters} {I : Set ℝ} {n : ℕ}
    (d : A.Satisfies x I n) {s : ℝ} (hs : s ∈ I) (e : Formula Quantity) (i j : ℕ)
    (he : Supported e (i+j)) : (coeff e i j).value (val A x s) = e.coeff A.fields i j s := by
  induction e generalizing i j with
  | atom q => exact quantity_value d hs q i j he
  | sub a b ha hb => exact (JetPoly.value_sub ..).trans (congrArg₂ (· - ·) (ha _ _ he.1) (hb _ _ he.2))
  | add a b ha hb => exact congrArg₂ (· + ·) (ha _ _ he.1) (hb _ _ he.2)
  | mul a b ha hb =>
    simp only [coeff,Formula.coeff,conv,value_sumRange,JetPoly.value_mul,Finset.Nat.antidiagonal_eq_map,Finset.sum_map,Function.Embedding.coeFn_mk]
    apply Finset.sum_congr rfl
    intro u hu
    apply Finset.sum_congr rfl
    intro v hv
    have hu := Finset.mem_range.mp hu
    have hv := Finset.mem_range.mp hv
    exact congrArg₂ (· * ·) (ha _ _ (supported_mono _ he.1 (by omega)))
      (hb _ _ (supported_mono _ he.2 (by omega)))
  | ds a ha =>
    cases a <;> try exact False.elim he
    exact slope_value d hs _ _ _ he
  | dx a ih | dy a ih =>
    have h₁ : Supported a (i+1+j) := by simpa [Supported,Nat.add_right_comm] using he
    have h₂ : Supported a (i+(j+1)) := he
    have imag : (X 0).value (val A x s) = Complex.I := d.normalized.imaginary s hs
    simp [coeff,Formula.coeff,dx,dy,rat,ih _ _ h₁,ih _ _ h₂,imag,JetPoly.value]

def pde (e : Equation) (i j : ℕ) := coeff e.lhs i j - coeff e.rhs i j

def limit : Equation → ℕ
  | .laplace => 3
  | _ => 4

theorem pde_zero {A : ResidualSeries} {x : AxisLetters} {I : Set ℝ} {n : ℕ}
    (d : A.Satisfies x I n) {s : ℝ} (hs : s ∈ I) (e : Equation) (i j : ℕ)
    (h : i+j ≤ limit e) : (pde e i j).value (val A x s) = 0 := by
  have sup : Supported e.lhs (i+j) ∧ Supported e.rhs (i+j) := by
    cases e <;> simp_all [Equation.lhs,Equation.rhs,Equation.transport,Equation.area,Equation.T,
      Equation.A,Equation.X,Equation.Y,Equation.C,Equation.F,Equation.G,Equation.H,Equation.W,HSub.hSub,Sub.sub,Supported,limit] <;> try omega
  have valid : e.lhs.valid (i+j) ∧ e.rhs.valid (i+j) := by
    cases e <;> simp_all [Equation.lhs,Equation.rhs,Equation.transport,Equation.area,Equation.T,
      Equation.A,Equation.X,Equation.Y,Equation.C,Equation.F,Equation.G,Equation.H,Equation.W,HSub.hSub,Sub.sub,Formula.valid,limit] <;> try omega
  rw [pde,JetPoly.value_sub,coeff_value d hs _ _ _ sup.1,coeff_value d hs _ _ _ sup.2]
  exact sub_eq_zero.mpr (d.axis.equation s hs e i j valid.1 valid.2)

end QS.Hierarchy.Coefficients
