module

public import QS.Defs.Pairs
import QS.Proofs.N_witness_lemmas
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring

/-! Lemmas on the definitions of (N) in `QS/Defs/`. No statement uses them: each one records a property that
`lean/statements/N.md` or `swarm/M168/result.md` claims of a definition, or checks the definitions against
each other. -/

public section

namespace QS

open NWitness

open scoped ContDiff

/-- The tangent line at `γ t` consists of the multiples of `γ'(t)`. -/
theorem mem_tangentLine_iff (γ : ℝ → E3) (t : ℝ) (v : E3) :
    v ∈ tangentLine γ t ↔ ∃ c : ℝ, c • deriv γ t = v :=
  Submodule.mem_span_singleton

/-- The normal plane at `γ t` consists of the vectors orthogonal to `γ'(t)`. -/
theorem mem_normalPlane_iff (γ : ℝ → E3) (t : ℝ) (v : E3) :
    v ∈ normalPlane γ t ↔ inner ℝ v (deriv γ t) = 0 :=
  Submodule.mem_orthogonal_singleton_iff_inner_left

/-- The regularity index of a pair can be lowered: a C^k pair is a C^k' pair for `1 ≤ k' ≤ k`. -/
theorem IsPair.mono {k k' : WithTop ℕ∞} {γ : ℝ → E3} {N : Set E3} {B u : E3 → E3}
    (h : IsPair k γ N B u) (h1 : 1 ≤ k') (hk : k' ≤ k) : IsPair k' γ N B u :=
  { h with one_le := h1, contDiffOn_B := h.contDiffOn_B.of_le hk }

/-- Exchanging `B × u` for `u × B` changes the sign of `β`. -/
theorem beta_swap (B u : E3 → E3) (p v w : E3) : beta u B p v w = -beta B u p v w := by
  have e : (fun x => cross (u x) (B x)) = fun x => -cross (B x) (u x) := by
    funext x
    rw [cross_eq, cross_eq]
    ext i
    fin_cases i <;> simp <;> ring
  rw [beta, beta, e, fderiv_fun_neg]
  simp

/-- Ellipticity does not depend on the order of the factors in `B × u`. -/
theorem isEllipticAt_swap (γ : ℝ → E3) (B u : E3 → E3) (t : ℝ) :
    IsEllipticAt γ u B t ↔ IsEllipticAt γ B u t := by
  unfold IsEllipticAt
  simp only [beta_swap B u, neg_pos, neg_lt_zero]
  exact or_comm

/-- A linear map on `E3` in the standard basis. -/
theorem clm_apply_eq (A : E3 →L[ℝ] E3) (w : E3) :
    A w = w 0 • A (EuclideanSpace.single 0 1) + w 1 • A (EuclideanSpace.single 1 1) +
      w 2 • A (EuclideanSpace.single 2 1) := by
  have hw : w = w 0 • EuclideanSpace.single 0 (1 : ℝ) + w 1 • EuclideanSpace.single 1 (1 : ℝ) +
      w 2 • EuclideanSpace.single 2 (1 : ℝ) := by
    ext i
    fin_cases i <;> simp
  conv_lhs => rw [hw]
  simp only [map_add, map_smul]

/-- `curl (B × u) = [u, B] + (div u) B - (div B) u`: the definitions of `cross`, `curl`, `divergence` and
Mathlib's Lie bracket fit together, with their signs. -/
theorem curl_cross {B u : E3 → E3} {x : E3} (hB : DifferentiableAt ℝ B x)
    (hu : DifferentiableAt ℝ u x) :
    curl (fun y => cross (B y) (u y)) x =
      VectorField.lieBracket ℝ u B x + divergence u x • B x - divergence B x • u x := by
  rw [VectorField.lieBracket, clm_apply_eq (fderiv ℝ B x) (u x), clm_apply_eq (fderiv ℝ u x) (B x)]
  ext i
  fin_cases i <;> simp only [curl, partialDeriv, fderiv_cross hB hu] <;>
    simp [divergence, partialDeriv, cross_eq, Fin.sum_univ_three] <;> ring

/-- For a pair, `B × u` is curl-free on the neighbourhood: the one-form `(B × u) · dx` is closed. -/
theorem IsPair.curl_cross_eq_zero {k : WithTop ℕ∞} {γ : ℝ → E3} {N : Set E3} {B u : E3 → E3}
    (h : IsPair k γ N B u) {x : E3} (hx : x ∈ N) : curl (fun y => cross (B y) (u y)) x = 0 := by
  have hB : DifferentiableAt ℝ B x :=
    (h.contDiffOn_B.contDiffAt (h.isOpen.mem_nhds hx)).differentiableAt (zero_lt_one.trans_le h.one_le).ne'
  have hu : DifferentiableAt ℝ u x :=
    (h.contDiffOn_u.contDiffAt (h.isOpen.mem_nhds hx)).differentiableAt one_ne_zero
  rw [curl_cross hB hu, h.bracket x hx, h.div_u x hx, h.div_B x hx]
  simp

/-- The antisymmetric part of `β` is the curl of `B × u`. -/
theorem beta_sub_beta_flip (B u : E3 → E3) (p v w : E3) :
    beta B u p v w - beta B u p w v = inner ℝ (curl (fun y => cross (B y) (u y)) p) (cross v w) := by
  rw [beta, beta, clm_apply_eq (fderiv ℝ _ p) v, clm_apply_eq (fderiv ℝ _ p) w, inner_eq, inner_eq, inner_eq,
    cross_eq v w]
  simp [curl, partialDeriv]
  ring

/-- For a pair, `β` is symmetric at every point of the neighbourhood. -/
theorem IsPair.beta_symm {k : WithTop ℕ∞} {γ : ℝ → E3} {N : Set E3} {B u : E3 → E3}
    (h : IsPair k γ N B u) {x : E3} (hx : x ∈ N) (v w : E3) : beta B u x v w = beta B u x w v := by
  have := beta_sub_beta_flip B u x v w
  rw [h.curl_cross_eq_zero hx] at this
  simpa [sub_eq_zero] using this

end QS
