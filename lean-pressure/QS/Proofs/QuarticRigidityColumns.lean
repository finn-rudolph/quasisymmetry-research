module

public import QS.Proofs.QuarticRigidityInputs
public import QS.Lib.QuarticRigidityPlain
import Mathlib.Algebra.MvPolynomial.CommRing
import Mathlib.Algebra.MvPolynomial.PDeriv
import Mathlib.RingTheory.MvPolynomial.Homogeneous
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! The half-speed endpoint uses the two pressure entries of the curl
before applying the free displacement. -/

@[expose] public section

namespace QS.Quartic.Ellipse

open QS.Cert PressureInput Tables

noncomputable section

def curl (i j : ℕ) (pu pv : OTab) : OTab :=
  subO (mulO B (cstO 1 [(↑(i+1 : ℕ), 0)]) pv) (mulO B (cstO 1 [(↑(j+1 : ℕ), 0)]) pu)

theorem curl_eq (d : PressureData) (Y : Pressure.Triple) {m i j : ℕ} (hij : i + j = m - 1) (l : ℝ) :
    ((m : ℝ) + 1) * Pressure.coeff (Pressure.terminal d Y m) i j l =
      ((i : ℝ) + 1) * Pressure.coeff (Pressure.Pv d Y) (i+1) j l -
        ((j : ℝ) + 1) * Pressure.coeff (Pressure.Pu d Y) i (j+1) l := by
  have e1 : key i j + Finsupp.single 0 1 = key (i+1) j := by
    ext c; fin_cases c <;> simp [key]
  have e2 : key i j + Finsupp.single 1 1 = key i (j+1) := by
    ext c; fin_cases c <;> simp [key]
  change _ * (Pressure.terminal d Y m).coeff (key i j) l =
    ((i : ℝ) + 1) * (Pressure.Pv d Y).coeff (key (i+1) j) l -
      ((j : ℝ) + 1) * (Pressure.Pu d Y).coeff (key i (j+1)) l
  simp only [Pressure.terminal, Pressure.scalar, Pressure.axial, MvPolynomial.coeff_C_mul,
    Pressure.degreePart, MvPolynomial.coeff_homogeneousComponent, degree_key, hij, ite_true,
    Pressure.du, Pressure.dv, MvPolynomial.coeff_sub, MvPolynomial.coeff_pderiv,
    key_apply0, key_apply1, e1, e2, Pi.mul_apply, Pi.sub_apply, Pi.add_apply,
    Pi.natCast_apply, Pi.one_apply]
  field_simp

variable {x : ℕ → ℝ → ℝ} {J : Set ℝ} {r : OTab}

theorem rep_num (n : ℕ) : Rep x J B (Pressure.axial fun _ => (n : ℝ)) (cstO 1 [(n, 0)]) :=
  rep_axial fun l hl => by simp [val, mono_zero]

theorem axial_val {c : ℤ} {iv : ℕ} {p : CPoly} {F : ℝ → ℝ} {l : ℝ}
    (h : Rep x J B (Pressure.axial F) r)
    (hp : finalCheck 64 64 p c iv 0 0 r = true) (hl : l ∈ J) (hg : Guards x J) :
    val x l p = c * mono (fun i => x i l) iv * F l := by
  have he := finalCheck_sound h hp (by decide) hl (hg l hl).1 (hg l hl).2
  rw [show key 0 0 = 0 by simp [key], Pressure.axial, MvPolynomial.coeff_zero_C] at he
  exact he

end

end QS.Quartic.Ellipse
