module

public import Mathlib.Analysis.Calculus.ContDiff.Comp
public import Mathlib.Analysis.Calculus.FDeriv.Symmetric
import Mathlib.Analysis.Calculus.FDeriv.CompCLM
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Analysis.Calculus.ContDiff.Operations

/-! Fixed-direction derivatives on an open set. Their ordered words give the multilinear
derivatives used in the frozen Taylor coefficients, and commute on smooth functions. -/

@[expose] public section

namespace QS.DirectionalJets

open scoped ContDiff Topology

noncomputable section

variable {E F : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] [NormedAddCommGroup F] [NormedSpace ℝ F]
variable {U : Set E} {x : E} {f g : E → F}

def dir (a : E) (f : E → F) (x : E) : F := fderiv ℝ f x a

def word : List E → (E → F) → E → F
  | [], f => f
  | a :: as,f => dir a (word as f)

theorem smooth_dir (hU : IsOpen U) (hf : ContDiffOn ℝ ∞ f U) (a : E) : ContDiffOn ℝ ∞ (dir a f) U :=
  ((contDiffOn_infty_iff_fderiv_of_isOpen hU).mp hf).2.clm_apply contDiffOn_const

theorem smooth_word (hU : IsOpen U) (hf : ContDiffOn ℝ ∞ f U) (vs : List E) : ContDiffOn ℝ ∞ (word vs f) U := by
  induction vs with
  | nil => exact hf
  | cons a as ih => exact smooth_dir hU ih a

theorem dir_congr (h : f =ᶠ[nhds x] g) (a : E) : dir a f =ᶠ[nhds x] dir a g := by
  filter_upwards [h.eventuallyEq_nhds] with y hy
  exact congrArg (fun L : E →L[ℝ] F => L a) hy.fderiv_eq

theorem word_congr (h : f =ᶠ[nhds x] g) (vs : List E) : word vs f =ᶠ[nhds x] word vs g := by
  induction vs with
  | nil => exact h
  | cons a as ih => exact dir_congr ih a

theorem dir_commute (hU : IsOpen U) (hf : ContDiffOn ℝ ∞ f U) (hx : x ∈ U) (a b : E) :
    dir a (dir b f) x = dir b (dir a f) x := by
  have hdf := ((contDiffOn_infty_iff_fderiv_of_isOpen hU).mp hf).2.contDiffAt (hU.mem_nhds hx)
  have he (v w : E) : dir v (dir w f) x = fderiv ℝ (fderiv ℝ f) x v w := by
    let L : (E →L[ℝ] F) →L[ℝ] F := ContinuousLinearMap.apply ℝ F w
    exact congrArg (fun M : E →L[ℝ] F => M v)
      ((L.hasFDerivAt.comp x (hdf.differentiableAt (by simp)).hasFDerivAt).fderiv)
  rw [he,he]
  exact (hf.contDiffAt (hU.mem_nhds hx)).isSymmSndFDerivAt (by simp) a b

theorem word_perm (hU : IsOpen U) (hf : ContDiffOn ℝ ∞ f U) {u v : List E} (h : u.Perm v) :
    Set.EqOn (word u f) (word v f) U := by
  induction h with
  | nil => exact fun _ _ => rfl
  | cons a h ih =>
    exact fun x hx => (dir_congr (Filter.eventuallyEq_of_mem (hU.mem_nhds hx) ih) a).self_of_nhds
  | swap a b t => exact fun x hx => dir_commute hU (smooth_word hU hf t) hx _ _
  | trans _ _ ih ih' => exact ih.trans ih'

theorem word_ofFn (hU : IsOpen U) (hf : ContDiffOn ℝ ∞ f U) (hx : x ∈ U) {n : ℕ} (v : Fin n → E) :
    word (List.ofFn v) f x = iteratedFDeriv ℝ n f x v := by
  induction n generalizing x with
  | zero => simp [word,iteratedFDeriv_zero_apply]
  | succ n ih =>
    rw [List.ofFn_succ,word]
    have hnear : word (List.ofFn (Fin.tail v)) f =ᶠ[nhds x] fun y => iteratedFDeriv ℝ n f y (Fin.tail v) :=
      Filter.eventuallyEq_of_mem (hU.mem_nhds hx) fun y hy => ih hy _
    have hd := (hf.contDiffAt (hU.mem_nhds hx)).differentiableAt_iteratedFDeriv (m := n) (WithTop.coe_lt_coe.mpr (ENat.natCast_lt_top n))
    rw [hd.iteratedFDeriv_succ_apply_left']
    exact congrArg (fun M : E →L[ℝ] F => M (v 0)) hnear.fderiv_eq

/-- The pointwise form needs only as many derivatives as occur in the word. -/
theorem word_ofFn_at {n : ℕ} (hf : ContDiffAt ℝ n f x) (v : Fin n → E) :
    word (List.ofFn v) f x = iteratedFDeriv ℝ n f x v := by
  induction n generalizing x with
  | zero => simp [word,iteratedFDeriv_zero_apply]
  | succ n ih =>
    rw [List.ofFn_succ,word]
    have hf' : ContDiffAt ℝ n f x := hf.of_le (by exact_mod_cast Nat.le_succ n)
    have he : word (List.ofFn (Fin.tail v)) f =ᶠ[nhds x] fun y => iteratedFDeriv ℝ n f y (Fin.tail v) :=
      (hf'.eventually (by simp)).mono fun _ hy => ih hy _
    have hd := hf.differentiableAt_iteratedFDeriv (m := n) (by exact_mod_cast Nat.lt_succ_self n)
    rw [hd.iteratedFDeriv_succ_apply_left']
    exact congrArg (fun M : E →L[ℝ] F => M (v 0)) he.fderiv_eq

theorem smooth_word_at (vs : List E) (n : ℕ) (hf : ContDiffAt ℝ (n + vs.length : ℕ) f x) :
    ContDiffAt ℝ n (word vs f) x := by
  induction vs generalizing n with
  | nil => simpa [word] using hf
  | cons a vs ih =>
    have h : ContDiffAt ℝ ((n+1 : ℕ) + vs.length : ℕ) f x := by
      simpa only [List.length_cons,Nat.add_right_comm,add_assoc,Nat.add_comm 1] using hf
    exact ((ih (n+1) h).fderiv_right (by simp)).clm_apply contDiffAt_const

private theorem dir_commute_at (hf : ContDiffAt ℝ 2 f x) (a b : E) :
    dir a (dir b f) x = dir b (dir a f) x := by
  have hd := (hf.fderiv_right (m := 1) (by norm_num)).differentiableAt (by norm_num)
  have he (v w : E) : dir v (dir w f) x = fderiv ℝ (fderiv ℝ f) x v w :=
    congrArg (fun M : E →L[ℝ] F => M v)
      (((ContinuousLinearMap.apply ℝ F w).hasFDerivAt.comp x hd.hasFDerivAt).fderiv)
  rw [he,he]
  exact hf.isSymmSndFDerivAt (by norm_num) a b

theorem word_perm_at {u v : List E} (h : u.Perm v) (hf : ContDiffAt ℝ u.length f x) :
    word u f x = word v f x := by
  induction h generalizing x with
  | nil => rfl
  | cons a h ih =>
    have hl := h.length_eq
    have hd := hf.of_le (m := (List.length _ : ℕ)) (by
      exact_mod_cast Nat.le_succ _)
    exact (dir_congr ((hd.eventually (by simp)).mono fun _ hy => ih hy) a).self_of_nhds
  | swap a b t =>
    apply dir_commute_at
    apply smooth_word_at t 2
    simpa only [List.length_cons,Nat.add_comm 2] using hf
  | trans h h' ih ih' => exact (ih hf).trans (ih' (h.length_eq ▸ hf))

variable {D : Type*} [NormedAddCommGroup D] [NormedSpace ℝ D]

/-- Restricting a mixed derivative to an affine slice sends every direction through the
linear part of the slice, including repeated or zero directions. -/
theorem word_affine (hU : IsOpen U) (hf : ContDiffOn ℝ ∞ f U) (L : D →L[ℝ] E) (t : E)
    (vs : List D) {y : D} (hy : t + L y ∈ U) :
    word vs (fun z => f (t + L z)) y = word (vs.map L) f (t + L y) := by
  let A := fun z : D => t + L z
  have hA (z : D) : HasFDerivAt A L z := L.hasFDerivAt.const_add t
  have hopen : IsOpen (A ⁻¹' U) := hU.preimage (continuous_const.add L.continuous)
  induction vs generalizing y with
  | nil => rfl
  | cons v vs ih =>
    have he : word vs (fun z => f (t + L z)) =ᶠ[nhds y] (word (vs.map L) f) ∘ A :=
      Filter.eventuallyEq_of_mem (hopen.mem_nhds hy) (fun _ hz => ih hz)
    have hd := ((smooth_word hU hf (vs.map L)).contDiffAt (hU.mem_nhds hy)).differentiableAt (by simp)
    exact ((dir_congr he v).self_of_nhds).trans
      (congrArg (fun M : D →L[ℝ] F => M v) ((hd.hasFDerivAt.comp y (hA y)).fderiv))

end
end QS.DirectionalJets
