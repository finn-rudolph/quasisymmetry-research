module

public import QS.Proofs.HierarchyFibreOperators

/-! A coefficient interpreter for the local field equations. Products use the ordinary
Cauchy convolution, and the three derivative operations keep their Bishop-coordinate
meaning. The bound in the product and transverse rules is the maximum residual degree. -/

@[expose] public section

namespace QS.BishopTube

open DirectionalJets ProfileJet.Fibre
open scoped ContDiff Topology

inductive Formula (A : Type*) where
  | atom (v : A)
  | sub (f g : Formula A)
  | add (f g : Formula A)
  | mul (f g : Formula A)
  | ds (f : Formula A)
  | dx (f : Formula A)
  | dy (f : Formula A)

namespace Formula

variable {A : Type*}

instance : Add (Formula A) := ⟨.add⟩
instance : Sub (Formula A) := ⟨.sub⟩
instance : Mul (Formula A) := ⟨.mul⟩

noncomputable section

def field (f : A → Sheet → ℝ) : Formula A → Sheet → ℝ
  | .atom v => f v
  | .sub u v => fun p => field f u p - field f v p
  | .add u v => fun p => field f u p + field f v p
  | .mul u v => fun p => field f u p * field f v p
  | .ds u => dir es (field f u)
  | .dx u => dir ex (field f u)
  | .dy u => dir ey (field f u)

abbrev Series := ℕ → ℕ → ℝ → ℂ

def coeff (J : A → Series) : Formula A → Series
  | .atom v => J v
  | .sub u v => fun i j s => coeff J u i j s - coeff J v i j s
  | .add u v => fun i j s => coeff J u i j s + coeff J v i j s
  | .mul u v => fun i j s => conv (fun a b => coeff J u a b s) (fun a b => coeff J v a b s) i j
  | .ds u => fun i j s => deriv (coeff J u i j) s
  | .dx u => fun i j s => (i+1 : ℕ) * coeff J u (i+1) j s + (j+1 : ℕ) * coeff J u i (j+1) s
  | .dy u => fun i j s => Complex.I * ((i+1 : ℕ) * coeff J u (i+1) j s - (j+1 : ℕ) * coeff J u i (j+1) s)

def valid : Formula A → ℕ → Prop
  | .atom _,_ => True
  | .sub a b,n | .add a b,n => valid a n ∧ valid b n
  | .mul a b,n => n ≤ 4 ∧ valid a n ∧ valid b n
  | .ds a,n => valid a n
  | .dx a,n | .dy a,n => n ≤ 4 ∧ valid a (n+1)

theorem valid_mono {e : Formula A} {n m : ℕ} (h : valid e n) (hm : m ≤ n) : valid e m := by
  induction e generalizing m n with
  | atom => trivial
  | sub a b ha hb | add a b ha hb => exact ⟨ha h.1 hm,hb h.2 hm⟩
  | mul a b ha hb => exact ⟨hm.trans h.1,ha h.2.1 hm,hb h.2.2 hm⟩
  | ds a ha => exact ha h hm
  | dx a ha | dy a ha => exact ⟨hm.trans h.1,ha h.2 (by omega)⟩

theorem smooth {U : Set Sheet} (hU : IsOpen U) {f : A → Sheet → ℝ} (hf : ∀ v, ContDiffOn ℝ ∞ (f v) U)
    (e : Formula A) : ContDiffOn ℝ ∞ (field f e) U := by
  induction e with
  | atom v => exact hf v
  | sub _ _ ha hb => exact ha.sub hb
  | add _ _ ha hb => exact ha.add hb
  | mul _ _ ha hb => exact ha.mul hb
  | ds _ ha | dx _ ha | dy _ ha => exact smooth_dir hU ha _

def actual (f : A → Sheet → ℝ) (v : A) : Series := fun i j s => cf (f v) s i j

theorem sound {U : Set Sheet} (hU : IsOpen U) {f : A → Sheet → ℝ} (hf : ∀ v, ContDiffOn ℝ ∞ (f v) U)
    (e : Formula A) {i j : ℕ} (he : valid e (i+j)) {s : ℝ} (hp : (s,0) ∈ U) :
    cf (field f e) s i j = coeff (actual f) e i j s := by
  have reg (e : Formula A) {s : ℝ} (h : (s,0) ∈ U) := smooth_fibre_at hU (smooth hU hf e) h
  induction e generalizing s i j with
  | atom v => rfl
  | sub a b ha hb =>
    exact (taylor_sub (reg a hp) (reg b hp) i j).trans (congrArg₂ (· - ·) (ha he.1 hp) (hb he.2 hp))
  | add a b ha hb =>
    have hadd (u v : ProfileJet.Plane → ℝ) (hu : ContDiffAt ℝ ∞ u 0) (hv : ContDiffAt ℝ ∞ v 0) :
        taylorCoeff (fun p => u p + v p) i j = taylorCoeff u i j + taylorCoeff v i j := by
      have h (a b : ℕ) : partialFG (fun p => u p + v p) a b 0 = partialFG u a b 0 + partialFG v a b 0 := by
        unfold partialFG
        rw [fun_iteratedFDeriv_add_apply (hu.of_le (by simp)) (hv.of_le (by simp))]
        rfl
      simp only [taylorCoeff,h,Complex.ofReal_add,mul_add,Finset.sum_add_distrib,add_div]
    exact (hadd _ _ (reg a hp) (reg b hp)).trans (congrArg₂ (· + ·) (ha he.1 hp) (hb he.2 hp))
  | mul a b ha hb =>
    apply (taylor_mul (reg a hp) (reg b hp) he.1).trans
    unfold coeff conv
    apply Finset.sum_congr rfl
    intro u hu
    apply Finset.sum_congr rfl
    intro v hv
    have eu := Finset.mem_antidiagonal.mp hu
    have ev := Finset.mem_antidiagonal.mp hv
    exact congrArg₂ (· * ·) (ha (valid_mono he.2.1 (by omega)) hp) (hb (valid_mono he.2.2 (by omega)) hp)
  | ds a ha =>
    have near : ∀ᶠ t : ℝ in nhds s, (t,(0:ℝ × ℝ)) ∈ U :=
      (continuous_id.prodMk continuous_const).continuousAt (hU.mem_nhds hp)
    have eq : (fun t => cf (field f a) t i j) =ᶠ[nhds s] coeff (actual f) a i j :=
      near.mono (fun t ht => ha he ht)
    exact (hasDerivAt_fibreCoeff hU (smooth hU hf a) hp i j).deriv.symm.trans eq.deriv_eq
  | dx a ha =>
    rw [field,cf_dx hU (smooth hU hf a) hp he.1,coeff]
    rw [ha (show valid a (i+1+j) by simpa [Nat.add_right_comm] using he.2) hp,ha (i := i) (j := j+1) he.2 hp]
  | dy a ha =>
    rw [field,cf_dy hU (smooth hU hf a) hp he.1,coeff]
    rw [ha (show valid a (i+1+j) by simpa [Nat.add_right_comm] using he.2) hp,ha (i := i) (j := j+1) he.2 hp]

end
end Formula
end QS.BishopTube
