module

public import QS.Proofs.QuarticRigidityInputs
public import QS.Lib.QuarticRigidityPlain
import Mathlib.Algebra.MvPolynomial.CommRing
import Mathlib.Algebra.MvPolynomial.PDeriv
import Mathlib.RingTheory.MvPolynomial.Homogeneous
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! From two pressure entries at degree m to the terminal column
and to the free displacement. The common factor m+1 stays uncancelled
in the terminal checks. -/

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

variable {x : ℕ → ℝ → ℝ} {d : PressureData} {J : Set ℝ} {m i j a : ℕ}
  {I : Ins} {w t : TTab} {X : Pressure.Triple} {u v r : OTab} {A ω l₀ : ℝ}

theorem rep_num (n : ℕ) : Rep x J B (Pressure.axial fun _ => (n : ℝ)) (cstO 1 [(n, 0)]) :=
  rep_axial fun l hl => by simp [val, mono_zero]

theorem rep_curl (hi : InsOk x J d m I) (hx : RepT x J (m+1) X t)
    (hw : RepT x J m (Pressure.W d X) w)
    (hij : i + j + 1 = m)
    (hu : eqvO (coeffO i (j+1) (puP m I w t)) u = true)
    (hv : eqvO (coeffO (i+1) j (pvP m I w t)) v = true) :
    Rep x J B (Pressure.axial fun l => ((m : ℝ)+1) *
      Pressure.coeff (Pressure.terminal d X m) i j l) (curl i j u v) := by
  have e : (fun l => ((m : ℝ)+1) * Pressure.coeff (Pressure.terminal d X m) i j l) =
      (fun _ => ((i+1 : ℕ) : ℝ)) * Pressure.coeff (Pressure.Pv d X) (i+1) j -
      (fun _ => ((j+1 : ℕ) : ℝ)) * Pressure.coeff (Pressure.Pu d X) i (j+1) := by
    funext l
    simp only [Pi.sub_apply, Pi.mul_apply, Nat.cast_add, Nat.cast_one]
    exact curl_eq _ _ (by omega) l
  rw [e, Pressure.axial, map_sub, map_mul, map_mul]
  exact rep_sub (rep_mul (rep_num _) (rep_eqv hi.env.guards
    (rep_coeff (rep_pvP hi hw hx) (i := i+1) (j := j) (by omega)) hv))
    (rep_mul (rep_num _) (rep_eqv hi.env.guards
    (rep_coeff (rep_puP hi hw hx) (i := i) (j := j+1) (by omega)) hu))

theorem rep_free_column (h : ConicInput d J a A ω l₀)
    (hr : Rep (vars d A ω) J B (Pressure.axial fun l => ((m : ℝ)+1) *
      Pressure.coeff (Pressure.terminal d X m) (m-1-1) 1 l) r) {f : OTab}
    (hf : eqvO (mulO B (cstO (a*m*(m-1)) [(1, 256^1+256^3)]) r) f = true) (hm : 2 ≤ m) :
    Rep (vars d A ω) J B (Pressure.axial (Pressure.free d m X)) f := by
  have e : Pressure.free d m X =
      (fun l => ((m : ℝ) * ((m : ℝ)-1) * d.profiles.n * d.k l)⁻¹) *
      (fun l => ((m : ℝ)+1) * Pressure.coeff (Pressure.terminal d X m) (m-1-1) 1 l) := by
    funext l
    rw [Pi.mul_apply, mul_comm, ← div_eq_mul_inv]
    rfl
  rw [e, Pressure.axial, map_mul]
  refine rep_eqv (env h).guards (rep_mul (rep_axial fun l hl => ?_) hr) hf
  simp only [val, eval_cons, eval_nil, add_zero, mono_add_unit _ (256^1) 3 (by decide),
    mono_unit, Int.cast_one, one_mul]
  have hn := h.conic.2.2.2.1
  have hw := h.conic.2.2.1
  have ha : (a : ℝ) ≠ 0 := left_ne_zero_of_mul (hn ▸ h.regular.transverse)
  have hk := (h.regular.positive l hl).ne'
  have h1 : (m : ℝ) - 1 ≠ 0 := by exact sub_ne_zero.mpr (by exact_mod_cast (show m ≠ 1 by omega))
  have h2 : (m : ℝ) ≠ 0 := by exact_mod_cast (show m ≠ 0 by omega)
  change _ = (d.k l)⁻¹ * ω⁻¹
  rw [hn, Nat.cast_mul, Nat.cast_mul, Nat.cast_sub (by omega), Nat.cast_one]
  field_simp

theorem wt_eq (n m : ℕ) (I : Ins) (t : TTab) (f : OTab) :
    (wP n I (addFree t m f)).T = (wP n I t).T := rfl

theorem axial_val {c : ℤ} {iv : ℕ} {p : CPoly} {F : ℝ → ℝ} {l : ℝ}
    (h : Rep x J B (Pressure.axial F) r)
    (hp : finalCheck 64 64 p c iv 0 0 r = true) (hl : l ∈ J) (hg : Guards x J) :
    val x l p = c * mono (fun i => x i l) iv * F l := by
  have he := finalCheck_sound h hp (by decide) hl (hg l hl).1 (hg l hl).2
  rw [show key 0 0 = 0 by simp [key], Pressure.axial, MvPolynomial.coeff_zero_C] at he
  exact he

end

end QS.Quartic.Ellipse
