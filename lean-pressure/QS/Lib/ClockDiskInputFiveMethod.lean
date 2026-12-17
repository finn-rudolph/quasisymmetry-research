module

public import QS.Lib.ClockDiskInputSources
public import QS.Lib.PressureFastKey
import QS.Lib.CertSum

/-! The two quintic columns use the same shape. Check its increments
in the order of the recurrence. The Euler residual is u Pu + v Pv,
so degree four of Pu and Pv suffices. In the determinant, Xu and Xv
use degree five of the shape, but Xl only uses degree four.

Check each of the six coefficients of a homogeneous quintic independently.
The dot products in the longitudinal and determinant equations use only
the pairs of entries contributing to the selected coefficient.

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

open PressureQuartic MvPolynomial

variable {d : PressureData} {J : Set ℝ} {x : ℕ → ℝ → ℝ} {I : Ins}
  {U : Pressure.Triple} {t : TTab} {n i j : ℕ}

/-- A degree-five correction is determined by its six coefficients.
The support check also excludes extra entries at any other degree. -/
def supported : OTab → Bool
  | none => false
  | some (_, T) => T.all fun e => Nat.beq (e.1.1 + e.1.2) 5

def test (e : ℕ → ℕ → OTab) (r : OTab) (i : ℕ) : Bool :=
  eqvO (e i (5 - i)) (coeffO i (5 - i) r)

def check (e : ℕ → ℕ → OTab) (r : OTab) : Bool :=
  supported r && (List.range 6).all (test e r)

theorem rep_five {f : Pressure.Poly} {e : ℕ → ℕ → OTab} {r : OTab} (G : Guards x J)
    (hz : ∀ i j, i + j ≠ 5 → f.coeff (key i j) = 0)
    (he : ∀ i j, i + j = 5 → Rep x J 0 (Pressure.axial (Pressure.coeff f i j)) (e i j))
    (hc : check e r = true) : Rep x J B f r := by
  rcases r with _ | ⟨N, T⟩
  · rw [Rep]; trivial
  simp only [check, supported, Bool.and_eq_true, List.all_eq_true, List.mem_range] at hc
  rw [Rep]
  intro l hl i j _
  rw [coeff_C_mul, coeff_evl, coeff_tpoly]
  by_cases h : i + j = 5
  · have hj : j = 5 - i := by omega
    subst j
    exact val_of_rep_coeffO (rep_eqv G (he i _ h) (hc.2 i (by omega))) l hl
  · have hn : ∀ a ∈ T, a.1 ≠ (i, j) := by
      intro a ha heq
      have hh := Nat.beq_eq.mp (hc.1 a ha)
      rw [heq] at hh
      exact h hh
    rw [hz i j h, lookT_eq_nil T i j hn, val_nil, Pi.zero_apply, mul_zero]

/-- Apply the axial scale after taking the desired coefficient. -/
def scaled (a : OTab) (e : ℕ → ℕ → OTab) (i j : ℕ) := mulO 0 a (e i j)

private theorem coeff_key (f : Pressure.Poly) (i j : ℕ) :
    Pressure.coeff f i j = f.coeff (key i j) := rfl

theorem rep_scaled {f : Pressure.Poly} {e : ℕ → ℕ → OTab} {r a : OTab} {c : ℝ → ℝ}
    (G : Guards x J) (ha : Rep x J 0 (Pressure.axial c) a)
    (he : ∀ i j, i + j = 5 → Rep x J 0 (Pressure.axial (Pressure.coeff f i j)) (e i j))
    (hc : check (scaled a e) r = true) :
    Rep x J B (Pressure.axial c * Pressure.degreePart f 5) r := by
  refine rep_five G ?_ ?_ hc
  · intro i j h
    rw [Pressure.axial, coeff_C_mul, Pressure.degreePart, coeff_homogeneousComponent,
      degree_key, ite_eq_right h, mul_zero]
  · intro i j h
    rw [coeff_key, Pressure.axial, Pressure.axial, coeff_C_mul, Pressure.degreePart,
      coeff_homogeneousComponent, degree_key, ite_eq_left h, C_mul]
    exact rep_mul ha (he i j h)

/-- The coefficient of a dot product, without intermediate guard reductions. -/
def dotAt (p q : TTab) (i j : ℕ) :=
  addO (addO (mulAtO i j p.N q.N) (mulAtO i j p.L q.L)) (mulAtO i j p.T q.T)

theorem rep_dotAt {V : Pressure.Triple} {v : TTab}
    (h : RepT x J n U t) (h' : RepT x J n V v) (hij : i + j ≤ n) :
    Rep x J 0 (Pressure.axial (Pressure.coeff (Pressure.dot U V) i j)) (dotAt t v i j) := by
  rw [Pressure.dot, axial_coeff_add, axial_coeff_add]
  exact rep_add (rep_add (rep_mulAt h.1 h'.1 hij 0) (rep_mulAt h.2.1 h'.2.1 hij 0))
    (rep_mulAt h.2.2 h'.2.2 hij 0)

/-- Use DO and mulO directly in W. Extract only the required
coefficients of each scalar product. -/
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

def low (t : TTab) : TTab := ⟨throughO 4 t.N, throughO 4 t.L, throughO 4 t.T⟩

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

def minors (a b : TTab) : TTab :=
  ⟨subO (mulO 4 a.L b.T) (mulO 4 a.T b.L), subO (mulO 4 a.T b.N) (mulO 4 a.N b.T),
   subO (mulO 4 a.N b.L) (mulO 4 a.L b.N)⟩

def jacobian (I : Ins) (t : TTab) (i j : ℕ) :=
  subO (dotAt (minors (XuO t) (XvO t)) (PressureQuartic.XlL 4 I (low t)) i j)
    (coeffO i j I.density)

theorem rep_xl (hi : InsOk x J d n I) (h : RepT x J n U t) :
    RepT x J n (Pressure.Xl d U) (PressureQuartic.XlL n I t) :=
  ⟨rep_sub (rep_add (rep_D hi.env h.1) (rep_mul (hi.k n) h.2.2)) (rep_mul (hi.τ n) h.2.1),
   rep_add (rep_D hi.env h.2.1) (rep_mul (hi.τ n) h.1),
   rep_sub (rep_add rep_one (rep_D hi.env h.2.2)) (rep_mul (hi.k n) h.1)⟩

theorem rep_jacobian (hi : InsOk x J d 4 I) (h : RepT x J 5 U t) (hij : i + j ≤ 4) :
    Rep x J 0 (Pressure.axial (Pressure.coeff (Pressure.jacResidual d U) i j))
      (jacobian I t i j) := by
  have hl : RepT x J 4 U (low t) :=
    ⟨rep_low (h.1.mono (by decide)), rep_low (h.2.1.mono (by decide)),
     rep_low (h.2.2.mono (by decide))⟩
  have a := rep_Xu (n := 4) h
  have b := rep_Xv (n := 4) h
  have c := rep_xl hi hl
  rw [Pressure.jacResidual, axial_coeff_sub, Pressure.det, axial_coeff_add, axial_coeff_add]
  exact rep_sub (rep_add (rep_add
    (rep_mulAt (rep_sub (rep_mul a.2.1 b.2.2) (rep_mul a.2.2 b.2.1)) c.1 hij 0)
    (rep_mulAt (rep_sub (rep_mul a.2.2 b.1) (rep_mul a.1 b.2.2)) c.2.1 hij 0))
    (rep_mulAt (rep_sub (rep_mul a.1 b.2.1) (rep_mul a.2.1 b.1)) c.2.2 hij 0))
    (rep_coeff hi.density hij)

/-- Integrating v^j divides by j+1. The constant term is zero. -/
def integral (I : Ins) (t : TTab) (i : ℕ) : ℕ → OTab
  | 0 => zeroO
  | j + 1 => mulO 0 I.k (scaleO (j + 1) (jacobian I t i j))

theorem rep_integral {b : OTab} (hi : InsOk x J d 4 I) (h : RepT x J 5 U t)
    (hc : check (integral I t) b = true) :
    Rep x J B (Pressure.axial d.k * Pressure.integralV
      (Pressure.degreePart (Pressure.jacResidual d U) 4)) b := by
  refine rep_five hi.env.guards ?_ ?_ hc
  · intro i j hij
    rw [Pressure.axial, coeff_C_mul]
    cases j with
    | zero => rw [coeff_integralV_zero, mul_zero]
    | succ j =>
      funext l
      rw [Pi.mul_apply, coeff_integralV, Pressure.degreePart, coeff_homogeneousComponent,
        degree_key, ite_eq_right (by omega)]
      simp
  · intro i j hij
    rw [coeff_key, Pressure.axial, Pressure.axial, coeff_C_mul]
    cases j with
    | zero =>
      rw [coeff_integralV_zero, mul_zero, map_zero]
      exact rep_zero
    | succ j =>
      have he : (Pressure.integralV (Pressure.degreePart (Pressure.jacResidual d U) 4)).coeff
          (key i (j + 1)) = fun l => Pressure.coeff (Pressure.jacResidual d U) i j l / ((j + 1 : ℕ) : ℝ) := by
        funext l
        rw [coeff_integralV, Pressure.degreePart, coeff_homogeneousComponent,
          degree_key, ite_eq_left (by omega), Pressure.coeff]
        push_cast
        rfl
      rw [he, C_mul]
      exact rep_mul (hi.k 0) (rep_scaleO (Nat.succ_ne_zero j) (rep_jacobian hi h (by omega)))


def radialU (I : Ins) := subO (shiftUO I.radial) (shiftVO I.angular)
def radialV (I : Ins) := addO (shiftVO I.radial) (shiftUO I.angular)

theorem rep_radialU (hi : InsOk x J d n I) :
    Rep x J n (Pressure.u * Pressure.radial d - Pressure.v * Pressure.angular d.profiles)
      (radialU I) :=
  rep_sub ((rep_shiftU hi.radial).mono (by have := hi.pos; omega))
    ((rep_shiftV hi.angular).mono (by have := hi.pos; omega))

theorem rep_radialV (hi : InsOk x J d n I) :
    Rep x J n (Pressure.v * Pressure.radial d + Pressure.u * Pressure.angular d.profiles)
      (radialV I) :=
  rep_add ((rep_shiftV hi.radial).mono (by have := hi.pos; omega))
    ((rep_shiftU hi.angular).mono (by have := hi.pos; omega))

def dot4 (p q : TTab) :=
  addO (addO (mulO 4 p.N q.N) (mulO 4 p.L q.L)) (mulO 4 p.T q.T)

theorem rep_dot4 {V : Pressure.Triple} {v : TTab}
    (h : RepT x J 4 U t) (h' : RepT x J 4 V v) :
    Rep x J 4 (Pressure.dot U V) (dot4 t v) :=
  rep_add (rep_add (rep_mul h.1 h'.1) (rep_mul h.2.1 h'.2.1)) (rep_mul h.2.2 h'.2.2)

def euler (I : Ins) (t : TTab) :=
  let w := WO 4 I t
  addO (shiftUO (subO (dot4 w (XuO t)) (mulO 4 I.density (radialU I))))
    (shiftVO (subO (dot4 w (XvO t)) (mulO 4 I.density (radialV I))))

theorem rep_euler5 (hi : InsOk x J d 4 I) (h : RepT x J 5 U t) :
    Rep x J 5 (Pressure.euler d U) (euler I t) := by
  have hw := rep_W hi (h.mono (by decide))
  exact rep_add (rep_shiftU (rep_sub (rep_dot4 hw (rep_Xu h)) (rep_mul hi.density (rep_radialU hi))))
    (rep_shiftV (rep_sub (rep_dot4 hw (rep_Xv h)) (rep_mul hi.density (rep_radialV hi))))

def longitudinal (I : Ins) (t : TTab) (i j : ℕ) :=
  subO (dotAt (wind I t) (PressureQuartic.XlL 5 I t) i j) (mulAtO i j I.density I.longitudinal)

theorem rep_longitudinal (hi : InsOk x J d 5 I) (h : RepT x J 5 U t) (hij : i + j = 5) :
    Rep x J 0 (Pressure.axial (Pressure.coeff (Pressure.longResidual d U) i j))
      (longitudinal I t i j) := by
  rw [Pressure.longResidual, axial_coeff_sub]
  exact rep_sub (rep_dotAt (rep_wind hi h) (rep_xl hi h) hij.le)
    (rep_mulAt hi.density hi.longitudinal hij.le 0)

def tangentAt (I : Ins) (t : TTab) :=
  scaled (cstO 5 [(1, 0)]) (fun i j => coeffO i j (euler I t))

def normalAt (I : Ins) (t : TTab) := scaled I.k2i (longitudinal I t)

def checkEuler := check (tangentAt inputs5 s.X) s.tangent
def checkNormal := check (normalAt inputs5 s.Y) s.normal
def checkBinormal := check (integral inputs5 s.Z) s.binormal

/-- The three fifth-order increments, with the Jacobian evaluated at order four. -/
theorem rep_increments (hi : InsOk x J d 5 I) (h : RepT x J B U t) {tt a b : OTab}
    (ht : check (tangentAt I t) tt = true)
    (ha : check (normalAt I ⟨t.N, t.L, subO t.T tt⟩) a = true)
    (hb : check (integral I ⟨addO t.N a, t.L, subO t.T tt⟩) b = true) :
    RepT x J B (Pressure.beforeFree d 5 U) ⟨addO t.N a, subO t.L b, subO t.T tt⟩ := by
  have G := hi.env.guards
  have hi4 := hi.mono (k := 4) (by decide) (by decide)
  have he := rep_euler5 hi4 (h.mono (by decide))
  let V : Pressure.Triple :=
    ⟨U.N, U.L, U.T - Pressure.scalar (1 / ((5 : ℕ) : ℝ)) * Pressure.degreePart (Pressure.euler d U) 5⟩
  have hV : RepT x J B V ⟨t.N, t.L, subO t.T tt⟩ :=
    ⟨h.1, h.2.1, rep_sub h.2.2 (rep_scaled G
      (c := fun _ => 1 / ((5 : ℕ) : ℝ)) (rep_scalar_inv (m := 5) (by decide))
      (fun _ _ hij => rep_coeff he hij.le) ht)⟩
  let Z' : Pressure.Triple :=
    ⟨V.N + Pressure.axial (fun l => 1 / (2 * d.k l)) *
      Pressure.degreePart (Pressure.longResidual d V) 5, V.L, V.T⟩
  have hZ : RepT x J B Z' ⟨addO t.N a, t.L, subO t.T tt⟩ :=
    ⟨rep_add hV.1 (rep_scaled G (hi.k2i 0)
      (fun _ _ hij => rep_longitudinal hi (hV.mono (by decide)) hij) ha), hV.2.1, hV.2.2⟩
  exact ⟨hZ.1, rep_sub hZ.2.1 (rep_integral hi4 (hZ.mono (by decide)) hb), hZ.2.2⟩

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

/-- Cancel the two signed derivatives before performing guard reduction. -/
def entry (i j : ℕ) : OTab :=
  let w := wind inputs5 s.shape
  termAtO 5 i j (subO (dotAt w (XuO s.shape) i (j + 1))
    (mulAtO i (j + 1) inputs5.density (radialU inputs5)))
    (subO (dotAt w (XvO s.shape) (i + 1) j)
      (mulAtO (i + 1) j inputs5.density (radialV inputs5)))

def checkColumn (j N : ℕ) (p : CPoly) : Bool := eqvO (s.entry (4 - j) j) (cstO N p)

/-- The last pivot changes only columns zero and one. -/
theorem column_of_check (hi : InsOk (jets d) J d 5 inputs5)
    (hf : RepT (jets d) J B (pre d 5) s.shape) {j N : ℕ} {p : CPoly}
    (hj : 2 ≤ j) (hj5 : j < 5) (hc : s.checkColumn j N p = true)
    {l : ℝ} (hl : l ∈ J) : val (jets d) l p = N * Pressure.C d 5 j l := by
  have hw := rep_wind hi (hf.mono (by decide))
  have hu : Rep (jets d) J 0
      (Pressure.axial (Pressure.coeff (Pressure.Pu d (pre d 5)) (4 - j) (j + 1)))
      (subO (dotAt (wind inputs5 s.shape) (XuO s.shape) (4 - j) (j + 1))
        (mulAtO (4 - j) (j + 1) inputs5.density (radialU inputs5))) := by
    rw [Pressure.Pu, axial_coeff_sub]
    exact rep_sub (rep_dotAt hw (rep_Xu (hf.mono (by decide))) (by omega))
      (rep_mulAt hi.density (rep_radialU hi) (by omega) 0)
  have hv : Rep (jets d) J 0
      (Pressure.axial (Pressure.coeff (Pressure.Pv d (pre d 5)) (4 - j + 1) j))
      (subO (dotAt (wind inputs5 s.shape) (XvO s.shape) (4 - j + 1) j)
        (mulAtO (4 - j + 1) j inputs5.density (radialV inputs5))) := by
    rw [Pressure.Pv, axial_coeff_sub]
    exact rep_sub (rep_dotAt hw (rep_Xv (hf.mono (by decide))) (by omega))
      (rep_mulAt hi.density (rep_radialV hi) (by omega) 0)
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
