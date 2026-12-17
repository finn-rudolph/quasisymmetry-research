module

public import QS.Lib.ClockDiskInputSources
public import QS.Lib.PressureFastKey
import QS.Lib.CertSum

/-! The two quintic columns use the same shape. Check its increments
in the order of the recurrence. The Euler residual is u Pu + v Pv,
so degree four of Pu and Pv suffices. In the determinant, Xu and Xv
use degree five of the shape, but Xl only uses degree four.

For a terminal coefficient (i,j) only (i,j+1) of Pu and (i+1,j) of
Pv enter. Use the single-coefficient product rule of PressureFastKey.
The arclength derivative and rotation are kept in the dot products
until those coefficients are selected, with no table of W as input. -/

@[expose] public section

namespace QS.PressurePlace.Quintic

open PressureInput Cert Quartic DiskRows

noncomputable section

/-- Corrections from the quartic pre-solve shape to the quintic pre-solve shape. -/
structure Corrections where
  pivot : OTab
  tangent : OTab
  normal : OTab
  binormal : OTab

namespace Corrections

variable (s : Corrections)

def X : TTab := ⟨F.N, addO F.L s.pivot, F.T⟩
def Y : TTab := ⟨s.X.N, s.X.L, subO s.X.T s.tangent⟩
def Z : TTab := ⟨addO s.Y.N s.normal, s.Y.L, s.Y.T⟩
def shape : TTab := ⟨s.Z.N, subO s.Z.L s.binormal, s.Z.T⟩

def checkPivot : Bool := eqvO solved4.L s.X.L
def checkEuler : Bool :=
  eqvO (mulO B (cstO 5 [(1, 0)]) (hcO 5 (eulerLowO 4 inputs5 s.X))) s.tangent
def checkNormal : Bool :=
  eqvO (mulR B inputs5.k2i (hcO 5 (longO 5 inputs5 s.Y))) s.normal

def low (t : TTab) : TTab := ⟨throughO 4 t.N, throughO 4 t.L, throughO 4 t.T⟩

def jacobian (I : Ins) (t : TTab) : OTab :=
  subO (detO 4 (XuO t) (XvO t) (XlO 4 I (low t))) I.density

def checkBinormal : Bool :=
  eqvO (mulR B inputs5.k (intVO 120 (hcO 4 (jacobian inputs5 s.Z)))) s.binormal

variable {d : PressureData} {J : Set ℝ} {x : ℕ → ℝ → ℝ} {I : Ins}
  {U : Pressure.Triple} {t : TTab}

private theorem rep_low {f : Pressure.Poly} {a : OTab} (h : Rep x J 4 f a) :
    Rep x J 4 f (throughO 4 a) := by
  rcases a with _ | ⟨N, T⟩
  · exact h
  rw [Rep] at h
  change Rep x J 4 f (some (N, thT 4 T))
  rw [Rep]
  intro l hl i j hij
  rw [coeff_tpoly_thT, ite_eq_left hij]
  exact h l hl i j hij

theorem rep_jacobian (hi : InsOk x J d 4 I) (h : RepT x J 5 U t) :
    Rep x J 4 (Pressure.jacResidual d U) (jacobian I t) := by
  have hl : RepT x J 4 U (low t) :=
    ⟨rep_low (h.1.mono (by decide)), rep_low (h.2.1.mono (by decide)),
     rep_low (h.2.2.mono (by decide))⟩
  exact rep_sub (rep_det hi.env.guards (rep_Xu h) (rep_Xv h) (rep_Xl hi hl)) hi.density

/-- The three fifth-order increments, with the Jacobian evaluated at order four. -/
theorem rep_increments (hi : InsOk x J d 5 I) (h : RepT x J B U t) {tt a b : OTab}
    (ht : eqvO (mulO B (cstO 5 [(1, 0)]) (hcO 5 (eulerLowO 4 I t))) tt = true)
    (ha : eqvO (mulR B I.k2i (hcO 5 (longO 5 I ⟨t.N, t.L, subO t.T tt⟩))) a = true)
    (hb : eqvO (mulR B I.k (intVO 120 (hcO 4
      (jacobian I ⟨addO t.N a, t.L, subO t.T tt⟩)))) b = true) :
    RepT x J B (Pressure.beforeFree d 5 U) ⟨addO t.N a, subO t.L b, subO t.T tt⟩ := by
  have G := hi.env.guards
  have hi4 := hi.mono (k := 4) (by decide) (by decide)
  have he := rep_eulerLow hi4 (h.mono (by decide))
  let V : Pressure.Triple :=
    ⟨U.N, U.L, U.T - Pressure.scalar (1 / ((5 : ℕ) : ℝ)) * Pressure.degreePart (Pressure.euler d U) 5⟩
  have hV : RepT x J B V ⟨t.N, t.L, subO t.T tt⟩ :=
    ⟨h.1, h.2.1, rep_sub h.2.2 (rep_eqv G (rep_mul (rep_scalar_inv (m := 5) (by decide))
      (rep_hc (n' := B) he le_rfl)) ht)⟩
  let Z' : Pressure.Triple :=
    ⟨V.N + Pressure.axial (fun l => 1 / (2 * d.k l)) *
      Pressure.degreePart (Pressure.longResidual d V) 5, V.L, V.T⟩
  have hZ : RepT x J B Z' ⟨addO t.N a, t.L, subO t.T tt⟩ :=
    ⟨rep_add hV.1 (rep_eqv G (rep_mulR G (hi.k2i B)
      (rep_hc (n' := B) (rep_long hi (hV.mono (by decide))) le_rfl)) ha), hV.2.1, hV.2.2⟩
  have hj := rep_jacobian hi4 (hZ.mono (by decide))
  exact ⟨hZ.1, rep_sub hZ.2.1 (rep_eqv G (rep_mulR G (hi.k B) (rep_intV (n := 63)
    (rep_hc hj le_rfl))) hb), hZ.2.2⟩

/-- The actual shape at the instant before the fifth free solve. -/
theorem rep_shape (hi : InsOk (jets d) J d 5 inputs5)
    (hx : RepT (jets d) J B (Pressure.shape d 4) solved4)
    (hp : s.checkPivot = true) (ht : s.checkEuler = true)
    (ha : s.checkNormal = true) (hb : s.checkBinormal = true) :
    RepT (jets d) J B (pre d 5) s.shape := by
  have hX : RepT (jets d) J B (Pressure.shape d 4) s.X :=
    ⟨hx.1, rep_eqv hi.env.guards hx.2.1 hp, hx.2.2⟩
  unfold checkEuler at ht
  unfold checkNormal Y at ha
  unfold checkBinormal Z Y at hb
  unfold shape Z Y
  dsimp only at hb ⊢
  exact rep_increments hi hX (tt := s.tangent) (a := s.normal) (b := s.binormal) ht ha hb

/-- Use DO and mulO directly in W. Normalize after extracting the
coefficient of each scalar product. -/
def wind (I : Ins) (t : TTab) : TTab :=
  let v := PressureQuartic.XlL 5 I t
  ⟨addO v.N (mulO 5 I.speed (RO t.N)), addO v.L (mulO 5 I.speed (RO t.L)),
   addO v.T (mulO 5 I.speed (RO t.T))⟩

theorem rep_wind (hi : InsOk x J d 5 I) (h : RepT x J 5 U t) :
    RepT x J 5 (Pressure.W d U) (wind I t) :=
  ⟨rep_add (rep_sub (rep_add (rep_D hi.env h.1) (rep_mul (hi.k 5) h.2.2))
      (rep_mul (hi.τ 5) h.2.1)) (rep_mul hi.speed (rep_R h.1)),
   rep_add (rep_add (rep_D hi.env h.2.1) (rep_mul (hi.τ 5) h.1)) (rep_mul hi.speed (rep_R h.2.1)),
   rep_add (rep_sub (rep_add rep_one (rep_D hi.env h.2.2)) (rep_mul (hi.k 5) h.1))
      (rep_mul hi.speed (rep_R h.2.2))⟩

def entry (i j : ℕ) : OTab :=
  termAtO 5 i j (PuAtOf i (j + 1) inputs5 (wind inputs5 s.shape) s.shape)
    (PvAtOf (i + 1) j inputs5 (wind inputs5 s.shape) s.shape)

def checkColumn (j N : ℕ) (p : CPoly) : Bool := eqvO (s.entry (4 - j) j) (cstO N p)

/-- The last pivot changes only columns zero and one. -/
theorem column_of_check (hi : InsOk (jets d) J d 5 inputs5)
    (hf : RepT (jets d) J B (pre d 5) s.shape) {j N : ℕ} {p : CPoly}
    (hj : 2 ≤ j) (hj5 : j < 5) (hc : s.checkColumn j N p = true)
    {l : ℝ} (hl : l ∈ J) : val (jets d) l p = N * Pressure.C d 5 j l := by
  have hw := rep_wind hi (hf.mono (by decide))
  have hu := rep_PuAtOf hi hw (hf.mono (by decide)) (i := 4 - j) (j := j + 1) (by omega) 0
  have hv := rep_PvAtOf hi hw (hf.mono (by decide)) (i := 4 - j + 1) (j := j) (by omega) 0
  have he := rep_termAt (m := 5) (i := 4 - j) (j := j) (by omega) hu hv 0
  have hr := rep_eqv hi.env.guards he (t' := cstO N p) hc
  have hv := Rep.axial_val hr l hl
  rw [show lookT [((0, 0), p)] 0 0 = p by simp [lookT]] at hv
  rw [Pressure.C, shape_eq d (by decide), column_trial d (by decide) _ hj5]
  rw [ite_eq_right (by omega), ite_eq_right (by omega), zero_div, add_zero]
  exact hv.symm

end Corrections

end

end QS.PressurePlace.Quintic
