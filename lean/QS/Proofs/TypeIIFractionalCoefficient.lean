module

public import QS.Proofs.TypeIIRamifiedField
public import QS.Lib.PowerSeriesRamification
import Mathlib.Tactic

/-! The coefficient of a normalized row at its first nonintegral exponent
is the differential of its highest-weight face. -/

public section
namespace QS.TStar.TypeIIJets

open PowerSeries ChartWords ChartCalc ChartCalc.QuadraticJet

variable {K : Type*} [Field K] [CharZero K] {n d : ℕ} {x : ℕ → K}

structure FractionalJet (n d : ℕ) (x : ℕ → K) (a : Jet) (P : PowerSeries K) : Prop where
  sparse : SparseBelow n d P
  const_eq : a.c0.value x = coeff 0 P
  coeff_eq : a.c1.value x = coeff d P

private theorem constant_jet (hd : ¬n ∣ d) (x : ℕ → K) (e : Expr) :
    FractionalJet n d x (Jet.constant e) (PowerSeries.C (e.value x)) := by
  have hd0 : d ≠ 0 := fun h => hd (h ▸ dvd_zero n)
  exact ⟨SparseBelow.C _,by simp [Jet.constant,coeff_C],by simp [Jet.constant,Expr.value,coeff_C,hd0]⟩

private theorem mul_jet (hd : ¬n ∣ d) {P Q : PowerSeries K} {a b : Jet}
    (h : FractionalJet n d x a P) (g : FractionalJet n d x b Q) :
    FractionalJet n d x (a.mul b) (P*Q) := by
  refine ⟨h.sparse.mul g.sparse,?_,?_⟩
  · simp [Jet.mul,times_value,h.const_eq,g.const_eq]
  · simp [Jet.mul,plus_value,times_value,h.const_eq,g.const_eq,h.coeff_eq,g.coeff_eq,
      h.sparse.coeff_mul g.sparse hd]

private theorem term_jet (hd : ¬n ∣ d) (P : Fin 24 → PowerSeries K)
    (hz : ∀ i, FractionalJet n d x (alphabet i) (P i)) (a : ℚ) (l : Word) :
    FractionalJet n d x (term alphabet a l) ((l.map P).prod * algebraMap ℚ (PowerSeries K) a) := by
  induction l with
  | nil =>
    simp only [List.map_nil,List.prod_nil,one_mul]
    rw [← RingHom.map_rat_algebraMap (C : K →+* PowerSeries K) a]
    exact constant_jet hd x (.rat a)
  | cons i l ih => simpa [term,mul_assoc] using mul_jet hd (hz i) ih

/-- Directional derivative of the top face from the actual chart words. -/
@[expose] def faceLinear (row : Row) (h : ℤ) : Expr :=
  Expr.sum ((face row weightOf h).map fun u => (term alphabet u.1 u.2).c1)

theorem coeff_scaled_fractional (hn : 0 < n) (hd : ¬n ∣ d) (P : Fin 24 → PowerSeries K)
    (hz : ∀ i, FractionalJet n d x (alphabet i) (P i))
    (row : Row) (h : ℤ) (hb : bounded row weightOf h) :
    coeff d (scaled row weightOf (fun _ => 0) h 0 (X^n) 1 P) = (faceLinear row h).value x := by
  induction row with
  | nil => simp [faceLinear,face,scaled,Expr.sum_value]
  | cons u row ih =>
    obtain ⟨a,l⟩ := u
    simp only [bounded,List.all_cons,Bool.and_eq_true,decide_eq_true_eq] at hb
    have H := ih hb.2
    have termJ := term_jet hd P hz a l
    let v := (h-weight weightOf l).toNat
    let Q := (l.map P).prod * algebraMap ℚ (PowerSeries K) a
    have eq : scaled ((a,l)::row) weightOf (fun _ => 0) h 0 (X^n) 1 P =
        (X^n)^v*Q + scaled row weightOf (fun _ => 0) h 0 (X^n) 1 P := by
      simp [Q,v,scaled]; ring
    rw [eq,map_add,H]
    by_cases he : weight weightOf l = h
    · simpa [v,he,faceLinear,face,Expr.sum_value] using
        congrArg (· + (faceLinear row h).value x) termJ.coeff_eq.symm
    · have hv : v ≠ 0 := by dsimp [v]; omega
      have htt : coeff d ((X^n)^v*Q) = 0 := by
        rw [← pow_mul,coeff_X_pow_mul']
        split_ifs with hnd
        · apply termJ.sparse _ (by have := Nat.mul_pos hn (Nat.pos_of_ne_zero hv); omega)
          intro h
          exact hd (by simpa [Nat.sub_add_cancel hnd] using dvd_add h (dvd_mul_right n v))
        · rfl
      rw [htt,zero_add]
      simp [faceLinear,face,he]

end QS.TStar.TypeIIJets
