module

public import QS.Statements.RankOneDisk
import QS.Lib.RankDiskFrameLinear
import QS.Lib.RankDiskFrameAxis
import QS.Lib.RankDiskTilt
import QS.Lib.RankDiskChange
import QS.Lib.RankDiskJet
import QS.Lib.RankDiskOrder

/-! M244. The entries of total degree ≤ 1 of `RankOne.Disk.Reconstructed` on every strength disk:
the recurrence starts with `q₀ = 1`, `Λ₀ = I` and the linear shape `(u, v, 0)`, and later degrees do
not change these coefficients (`shaped_shape`, `cfg_q_*`, `cfg_lambda_00`); the actual jets are those of
`RankDiskFrameLinear`. This is the base of the induction on the degree that `reconstructed` needs. -/

@[expose] public section

namespace QS.RankDisk

open QS.Pressure QS.RankOne MvPolynomial

variable {V : Set E3} {B : E3 → E3} {p : E3 → ℝ} {d : RankOne.Disk}

/-- Through degree one the cumulative shape is `(u, v, 0)`. -/
theorem coeff_shape_four_low (D : Data) {i j : ℕ} (hij : i + j ≤ 1) :
    coeff (D.shape 4).N i j = coeff u i j ∧ coeff (D.shape 4).L i j = coeff v i j ∧
      coeff (D.shape 4).T i j = 0 := by
  have h := shaped_shape D 3
  have he : (Finsupp.single (0 : Fin 2) i + Finsupp.single 1 j).degree < 2 := by
    rw [degree_single_add_single]
    omega
  exact ⟨coeff_eq_of_highOrder_sub h.N he, coeff_eq_of_highOrder_sub h.L he, h.T _ he⟩

private theorem low_cases {i j : ℕ} (hij : i + j ≤ 1) :
    (i = 0 ∧ j = 0) ∨ (i = 1 ∧ j = 0) ∨ (i = 0 ∧ j = 1) := by
  omega

/-- The degree-≤1 entries of `Reconstructed` hold on every strength disk. -/
theorem matches_linear (hd : IsStrengthDisk V B p d) :
    BoozerDisk.Matches d.data.longitudinal (d.q ∘ d.unshear) 1 ∧
    BoozerDisk.Matches d.data.lambda (d.Λ ∘ d.unshear) 0 ∧
    BoozerDisk.Matches (d.data.shape 4).N d.normal 1 ∧
    BoozerDisk.Matches (d.data.shape 4).L d.binormal 1 ∧
    BoozerDisk.Matches (d.data.shape 4).T d.tangent 1 := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · intro i j hij l
    rcases low_cases hij with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
    · rw [cfg_q_00, jet_speed_zero_zero hd l]
      rfl
    · rw [cfg_q_10, jet_speed_one_zero hd l]
      rfl
    · rw [cfg_q_01, jet_speed_zero_one hd l]
      rfl
  · intro i j hij l
    obtain ⟨rfl, rfl⟩ : i = 0 ∧ j = 0 := by omega
    rw [cfg_lambda_00, jet_lambda_zero_zero l]
    rfl
  · intro i j hij l
    rw [(coeff_shape_four_low d.data hij).1, cf_u]
    rcases low_cases hij with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
    · rw [jet_normal_zero_zero l]
      simp
    · rw [jet_normal_one_zero hd l]
      simp
    · rw [jet_normal_zero_one hd l]
      simp
  · intro i j hij l
    rw [(coeff_shape_four_low d.data hij).2.1, cf_v]
    rcases low_cases hij with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
    · rw [jet_binormal_zero_zero l]
      simp
    · rw [jet_binormal_one_zero hd l]
      simp
    · rw [jet_binormal_zero_one hd l]
      simp
  · intro i j hij l
    rw [(coeff_shape_four_low d.data hij).2.2]
    rcases low_cases hij with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
    · rw [jet_tangent_zero_zero l]
      rfl
    · rw [jet_tangent_one_zero hd l]
      rfl
    · rw [jet_tangent_zero_one hd l]
      rfl

end QS.RankDisk
