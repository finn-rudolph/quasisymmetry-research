module

public import QS.Lib.PressureInputShape
public import QS.Defs.RankOneRows
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum

/-! M232. **The rank-one recursion of `QS/Defs/RankOneRows.lean` on coefficient tables** (M205's table
framework `QS/Lib/PressureInputTable.lean`, as in `PressureInputShape` for the pressure recursion).

Every definition of the shape recursion of `RankOneRows` has a table version with the same structure and order
of operations: `metricO`, `advectO`, `velocityO`, `E1O`, `E2O`, `normO`, `areaO`, `residualO`, `triangularO`,
`addFreeO`, `shapeO`, `rowO`. The triple operations `XuO`, `XvO`, `detO` are M205's. The free functions are
those of L (`b = 0`, `selectFree = f`).

The inputs (`RIns`) are tables for `K = k²`, `1/K`, `L₀ = Dk/k`, `τ`, `τ/K`, `Ds`, the free functions `f m`,
the potential `H` and `invF` (exact), and the sources `longitudinal` and `lambda` at a total degree `n`
(`RInsOk`), with the rate list of the derivative. `rep_shape` represents the shape through degree `m ≤ n`
exactly (at degree `B`), and `rep_row` the row `R_{mi}` of `QS.RankOne.Data.row` for `i < m ≤ n`.

The tables of the sources (`potential`, `invF`, `sources`, `longitudinal`, `lambda`) are in
`RankMixedTableSources`. A pilot instance (variables, rates, `Env`) is not here; with it, a kernel evaluation
(`finalCheck`) gives the rows as certificate polynomials in jets, as for M205's rows of 19
(see `swarm/M232/result.md`). -/

@[expose] public section

namespace QS.RankMixed.Tab

open QS QS.Cert QS.PressureInput

attribute [local semireducible] QS.PressureInput.Rep

noncomputable section

/-- The input tables of the rank-one recursion. -/
structure RIns where
  rs : List (ℕ × CPoly)
  cs : List ℕ
  K : OTab
  Ki : OTab
  L : OTab
  τ : OTab
  τK : OTab
  Ds : OTab
  f : ℕ → OTab
  H : OTab
  invF : OTab
  q : OTab
  lam : OTab

/-- The input tables represent the inputs of `d` in L (`b = 0`), the sources through degree `n`. -/
structure RInsOk (x : ℕ → ℝ → ℝ) (J : Set ℝ) (d : RankOne.Data) (n : ℕ) (I : RIns) : Prop where
  pos : 1 ≤ n
  le : n + 2 ≤ B
  env : Env x J I.rs I.cs
  hb : d.c.b = 0
  K : ∀ m, Rep x J m (Pressure.axial d.K) I.K
  Ki : ∀ m, Rep x J m (Pressure.axial fun l => (d.K l)⁻¹) I.Ki
  L : ∀ m, Rep x J m (Pressure.axial d.L₀) I.L
  τ : ∀ m, Rep x J m (Pressure.axial d.τ) I.τ
  τK : ∀ m, Rep x J m (Pressure.axial fun l => d.τ l / d.K l) I.τK
  Ds : ∀ m, Rep x J m (Pressure.axial (deriv d.s)) I.Ds
  f : ∀ k m, Rep x J m (Pressure.axial (d.f k)) (I.f k)
  H : Rep x J B d.potential I.H
  invF : Rep x J B RankOne.Data.invF I.invF
  q : Rep x J n d.longitudinal I.q
  lam : Rep x J n d.lambda I.lam

/-! ### Table versions of `QS/Defs/RankOneRows.lean` -/

/-- The arclength derivative followed by the guard reduction and the gcd normalization. -/
def rDR (I : RIns) (t : OTab) : OTab := divO (redO (DO I.rs I.cs t))

def metricO (n : ℕ) (I : RIns) (a b : TTab) : OTab :=
  addO (addO (mulR n (mulR n I.Ki a.N) b.N) (mulR n (mulR n I.K a.L) b.L)) (mulR n a.T b.T)

def advectO (n : ℕ) (I : RIns) (a : OTab) : OTab :=
  addO (subO (mulR n I.q (rDR I a)) (mulR n (dvO I.H) (duO a)))
    (mulR n (addO (duO I.H) (mulR n (mulR n I.q I.Ds) uO)) (dvO a))

def velocityO (n : ℕ) (I : RIns) (U : TTab) : TTab :=
  ⟨addO (advectO n I U.N) (mulR n I.q (addO (subO (mulR n (negO I.L) U.N)
      (mulR n (mulR n I.K I.τ) U.L)) (mulR n I.K U.T))),
    addO (advectO n I U.L) (mulR n I.q (addO (mulR n I.L U.L) (mulR n I.τK U.N))),
    addO (advectO n I U.T) (mulR n I.q (subO oneO U.N))⟩

def E1O (n : ℕ) (I : RIns) (U : TTab) : OTab :=
  addO (metricO n I (velocityO n I U) (XuO U)) (mulR n (mulR n I.lam I.invF) vO)

def E2O (n : ℕ) (I : RIns) (U : TTab) : OTab :=
  subO (metricO n I (velocityO n I U) (XvO U)) (mulR n (mulR n I.lam I.invF) uO)

def normO (n : ℕ) (I : RIns) (U : TTab) : OTab :=
  subO (metricO n I (velocityO n I U) (velocityO n I U)) I.invF

def areaO (n : ℕ) (I : RIns) (U : TTab) : OTab :=
  subO (detO n (XuO U) (XvO U) (velocityO n I U)) (mulR n I.q I.invF)

def residualO (n : ℕ) (I : RIns) (U : TTab) (m : ℕ) : OTab :=
  hcO (m - 1) (subO (duO (E2O n I U)) (dvO (E1O n I U)))

def triangularO (n : ℕ) (I : RIns) (m : ℕ) (U : TTab) : TTab :=
  let w := mulO B (cstO m [(1, 0)]) (hcO m (addO (mulO n uO (E1O n I U)) (mulO n vO (E2O n I U))))
  let V : TTab := ⟨U.N, U.L, subO U.T w⟩
  let nn := mulO B (cstO 2 [(1, 0)]) (hcO m (normO n I V))
  let Z : TTab := ⟨addO V.N nn, V.L, V.T⟩
  ⟨Z.N, subO Z.L (intVO (Nat.factorial m) (hcO (m - 1) (areaO n I Z))), Z.T⟩

def addFreeO (m : ℕ) (U : TTab) (F : OTab) : TTab := ⟨U.N, addO U.L (mulO B F (powO B uO m)), U.T⟩

def shapeO (n : ℕ) (I : RIns) : ℕ → TTab
  | 0 => ⟨zeroO, zeroO, zeroO⟩
  | 1 => ⟨uO, vO, zeroO⟩
  | m + 2 => addFreeO (m + 2) (triangularO n I (m + 2) (shapeO n I (m + 1))) (I.f (m + 2))

/-- The row `R_{mi}`. -/
def rowO (n : ℕ) (I : RIns) (m i : ℕ) : OTab := coeffO (m - 1 - i) i (residualO n I (shapeO n I m) m)

/-! ### Soundness -/

section Sound

variable {x : ℕ → ℝ → ℝ} {J : Set ℝ} {d : RankOne.Data} {n : ℕ} {I : RIns}

theorem rep_rDR (hI : RInsOk x J d n I) {k : ℕ} {f : Pressure.Poly} {t : OTab} (h : Rep x J k f t) :
    Rep x J k (Pressure.D f) (rDR I t) :=
  rep_div (rep_red hI.env.guards (rep_D hI.env h))

theorem rep_half {k : ℕ} : Rep x J k (Pressure.scalar (1 / 2)) (cstO 2 [(1, 0)]) :=
  rep_axial fun l _ => by
    rw [val_one]
    norm_num

theorem rep_metric (hI : RInsOk x J d n I) {a b : Pressure.Triple} {ta tb : TTab}
    (ha : RepT x J n a ta) (hb : RepT x J n b tb) : Rep x J n (d.metric a b) (metricO n I ta tb) := by
  have hG := hI.env.guards
  exact rep_add (rep_add (rep_mulR hG (rep_mulR hG (hI.Ki n) ha.1) hb.1)
    (rep_mulR hG (rep_mulR hG (hI.K n) ha.2.1) hb.2.1)) (rep_mulR hG ha.2.2 hb.2.2)

theorem rep_advect (hI : RInsOk x J d n I) {a : Pressure.Poly} {t : OTab} (h : Rep x J (n + 1) a t) :
    Rep x J n (d.advect a) (advectO n I t) := by
  have hG := hI.env.guards
  have hH : Rep x J (n + 1) d.potential I.H := hI.H.mono (by have := hI.le; omega)
  exact rep_add (rep_sub (rep_mulR hG hI.q (rep_rDR hI (h.mono (by omega))))
      (rep_mulR hG (rep_dv hH) (rep_du h)))
    (rep_mulR hG (rep_add (rep_du hH) (rep_mulR hG (rep_mulR hG hI.q (hI.Ds n)) rep_u)) (rep_dv h))

theorem rep_velocity (hI : RInsOk x J d n I) {U : Pressure.Triple} {t : TTab}
    (h : RepT x J (n + 1) U t) : RepT x J n (d.velocity U) (velocityO n I t) := by
  have hG := hI.env.guards
  have h' := h.mono (Nat.le_succ n)
  exact ⟨rep_add (rep_advect hI h.1) (rep_mulR hG hI.q (rep_add (rep_sub
      (rep_mulR hG (rep_neg (hI.L n)) h'.1) (rep_mulR hG (rep_mulR hG (hI.K n) (hI.τ n)) h'.2.1))
      (rep_mulR hG (hI.K n) h'.2.2))),
    rep_add (rep_advect hI h.2.1) (rep_mulR hG hI.q (rep_add (rep_mulR hG (hI.L n) h'.2.1)
      (rep_mulR hG (hI.τK n) h'.1))),
    rep_add (rep_advect hI h.2.2) (rep_mulR hG hI.q (rep_sub rep_one h'.1))⟩

theorem rep_E1 (hI : RInsOk x J d n I) {U : Pressure.Triple} {t : TTab} (h : RepT x J (n + 1) U t) :
    Rep x J n (d.E₁ U) (E1O n I t) := by
  have hG := hI.env.guards
  exact rep_add (rep_metric hI (rep_velocity hI h) (rep_Xu h))
    (rep_mulR hG (rep_mulR hG hI.lam (hI.invF.mono (by have := hI.le; omega))) rep_v)

theorem rep_E2 (hI : RInsOk x J d n I) {U : Pressure.Triple} {t : TTab} (h : RepT x J (n + 1) U t) :
    Rep x J n (d.E₂ U) (E2O n I t) := by
  have hG := hI.env.guards
  exact rep_sub (rep_metric hI (rep_velocity hI h) (rep_Xv h))
    (rep_mulR hG (rep_mulR hG hI.lam (hI.invF.mono (by have := hI.le; omega))) rep_u)

theorem rep_norm (hI : RInsOk x J d n I) {U : Pressure.Triple} {t : TTab} (h : RepT x J (n + 1) U t) :
    Rep x J n (d.normResidual U) (normO n I t) :=
  rep_sub (rep_metric hI (rep_velocity hI h) (rep_velocity hI h))
    (hI.invF.mono (by have := hI.le; omega))

theorem rep_area (hI : RInsOk x J d n I) {U : Pressure.Triple} {t : TTab} (h : RepT x J (n + 1) U t) :
    Rep x J n (d.areaResidual U) (areaO n I t) := by
  have hG := hI.env.guards
  exact rep_sub (rep_det hG (rep_Xu h) (rep_Xv h) (rep_velocity hI h))
    (rep_mulR hG hI.q (hI.invF.mono (by have := hI.le; omega)))

theorem rep_residual (hI : RInsOk x J d n I) {U : Pressure.Triple} {t : TTab} {m : ℕ}
    (h : RepT x J (n + 1) U t) (hm : m ≤ n) {n' : ℕ} :
    Rep x J n' (d.residual U m) (residualO n I t m) := by
  obtain ⟨k, rfl⟩ : ∃ k, n = k + 1 := ⟨n - 1, by have := hI.pos; omega⟩
  exact rep_hc (rep_sub (rep_du (rep_E2 hI h)) (rep_dv (rep_E1 hI h))) (by omega)

theorem rep_triangular (hI : RInsOk x J d n I) {U : Pressure.Triple} {t : TTab} {m : ℕ}
    (h : RepT x J B U t) (hm : m ≤ n) (hm1 : 1 ≤ m) :
    RepT x J B (d.triangular m U) (triangularO n I m t) := by
  have hle := hI.le
  have hY : RepT x J B
      ⟨U.N, U.L, U.T - Pressure.scalar (1 / (m : ℝ)) *
        Pressure.degreePart (Pressure.u * d.E₁ U + Pressure.v * d.E₂ U) m⟩
      ⟨t.N, t.L, subO t.T (mulO B (cstO m [(1, 0)])
        (hcO m (addO (mulO n uO (E1O n I t)) (mulO n vO (E2O n I t)))))⟩ :=
    ⟨h.1, h.2.1, rep_sub h.2.2 (rep_mul (rep_scalar_inv (by omega))
      (rep_hc (rep_add (rep_mul rep_u (rep_E1 hI (h.mono (by omega))))
        (rep_mul rep_v (rep_E2 hI (h.mono (by omega))))) hm))⟩
  have hZ := And.intro (rep_add hY.1 (rep_mul rep_half
    (rep_hc (n' := B) (rep_norm hI (hY.mono (by omega))) hm))) hY.2
  exact ⟨hZ.1, rep_sub hZ.2.1 (rep_intV (n := 63)
    (rep_hc (rep_area hI (RepT.mono hZ (by omega))) (by omega))), hZ.2.2⟩

theorem rep_addFree {U : Pressure.Triple} {t : TTab} {m : ℕ} {f : ℝ → ℝ} {F : OTab}
    (h : RepT x J B U t) (hf : Rep x J B (Pressure.axial f) F) :
    RepT x J B (RankOne.Data.addFree m U f) (addFreeO m t F) :=
  ⟨h.1, rep_add h.2.1 (rep_mul hf (rep_pow rep_u m)), h.2.2⟩

theorem rep_shape (hI : RInsOk x J d n I) : ∀ m, m ≤ n → RepT x J B (d.shape m) (shapeO n I m)
  | 0, _ => ⟨rep_zero, rep_zero, rep_zero⟩
  | 1, _ => ⟨rep_u, rep_v, rep_zero⟩
  | m + 2, hm => by
    have hsel : d.selectFree (m + 2) (d.triangular (m + 2) (d.shape (m + 1))) = d.f (m + 2) := by
      funext l
      simp [RankOne.Data.selectFree, hI.hb]
    show RepT x J B (RankOne.Data.addFree (m + 2) (d.triangular (m + 2) (d.shape (m + 1)))
      (d.selectFree (m + 2) (d.triangular (m + 2) (d.shape (m + 1))))) _
    rw [hsel]
    exact rep_addFree (rep_triangular hI (rep_shape hI (m + 1) (by omega)) hm (by omega))
      (hI.f (m + 2) B)

/-- **The row `R_{mi}` of `QS.RankOne.Data.row`** for `i < m ≤ n`, as a constant table. -/
theorem rep_row (hI : RInsOk x J d n I) {m i : ℕ} (hm : m ≤ n) (hi : i < m) {n' : ℕ} :
    Rep x J n' (Pressure.axial (d.row m i)) (rowO n I m i) :=
  rep_coeff (rep_residual (n' := m - 1) hI ((rep_shape hI m hm).mono (by have := hI.le; omega)) hm)
    (by omega)

end Sound

end

end QS.RankMixed.Tab
