module

public import QS.Lib.PressureFastKey
public import QS.Lib.PressureInputPilot
public import QS.Data.RowLiftJetC32
public import QS.Data.RowLiftJetQ3
import QS.Lib.CertUnit
import QS.Lib.CertSum

/-! M209 benchmark (not part of the package): **the fast route in one kernel evaluation, without literals.**
M209's algorithm (`PressureFast{BF,TC,Row3}`: Euler residual from `Pu`, `Pv` one degree lower, single coefficients
of `Pu`, `Pv`, `W` of the shape of degree 3 by the update of `L`) from `pilotIns 3` through both final comparisons,
with no literal checkpoint (also the shape of degree 2 is recomputed, M205's `x2_check`), in one declaration.
It answers whether more memory (one check, ~6-8 GB expected) also makes the fast route faster.
The theorems `c32_fastone`, `q3_fastone` are the complete identities (same statements as M205's `c32_input`,
`q3_input`). The glue takes the check as a hypothesis (`*_of`), so it compiles without the evaluation.
Compile from `lean-pressure/` with
`lake env lean -DautoImplicit=false -DrelaxedAutoImplicit=false ../swarm/M209/bench/lean/FastOne.lean`. -/

namespace QS.PressureInput.M209FastOne

open QS QS.Cert QS.PressureRowModel QS.PressureInput

noncomputable section

def oneX2 : TTab := shapeO 3 (pilotIns 3) 2

def oneTT : OTab := mulO B (cstO 3 [(1, 0)]) (hcO 3 (eulerLowO 2 (pilotIns 3) oneX2))

def oneA : OTab := mulR B (pilotIns 3).k2i (hcO 3 (longO 3 (pilotIns 3) ⟨oneX2.N, oneX2.L, subO oneX2.T oneTT⟩))

def oneB : OTab := mulR B (pilotIns 3).k (intVO (Nat.factorial 3)
  (hcO (3 - 1) (jacO (3 - 1) (pilotIns 3) ⟨addO oneX2.N oneA, oneX2.L, subO oneX2.T oneTT⟩)))

def oneBF3 : TTab := ⟨addO oneX2.N oneA, subO oneX2.L oneB, subO oneX2.T oneTT⟩

def oneW3 : TTab := WO 3 (pilotIns 3) oneBF3

def oneTC : OTab :=
  termAtO 3 1 1 (PuAtOf 1 2 (pilotIns 3) oneW3 oneBF3) (PvAtOf 2 1 (pilotIns 3) oneW3 oneBF3)

def oneX3 : TTab := advAtO (pilotIns 3) 3 oneBF3 oneTC

def oneG3 : OTab := mulO B (freeAtO (pilotIns 3) 3 oneTC) (powO B uO 3)

def oneWX : TTab := WaddLO 3 (pilotIns 3) oneW3 oneG3

def oneC32 : OTab :=
  termAtO 3 0 2 (PuAtOf 0 3 (pilotIns 3) oneWX oneX3) (PvAtOf 1 2 (pilotIns 3) oneWX oneX3)

def oneQ3 : OTab :=
  termAtO 3 2 0 (PuAtOf 2 1 (pilotIns 3) oneWX oneX3) (PvAtOf 3 0 (pilotIns 3) oneWX oneX3)

def oneCheck : Bool :=
  scaleOk oneBF3.L && scaleOk oneG3 &&
  finalCheck 64 64 QS.RowLift.jet_C32_0 24 0 0 0 oneC32 &&
  finalCheck 64 64 QS.RowLift.jet_Q3_0 24 (256 ^ 2) 0 0 oneQ3

section Sound

variable {x : ℕ → ℝ → ℝ} {J : Set ℝ} {d : PressureData} {n : ℕ} {I : Ins}

/-- `rep_bf_splitE` with the three corrections computed, not compared with literals. -/
theorem rep_bf_direct (hI : InsOk x J d n I) {X : Pressure.Triple} {t : TTab} {m : ℕ} (h : RepT x J B X t)
    (hm : m ≤ n) (hm2 : 2 ≤ m) (hn : n + 2 ≤ B) {eu tt a b : OTab}
    (heu : Rep x J m (Pressure.euler d X) eu)
    (htt : mulO B (cstO m [(1, 0)]) (hcO m eu) = tt)
    (ha : mulR B I.k2i (hcO m (longO n I ⟨t.N, t.L, subO t.T tt⟩)) = a)
    (hb : mulR B I.k (intVO (Nat.factorial m)
      (hcO (m - 1) (jacO (m - 1) I ⟨addO t.N a, t.L, subO t.T tt⟩))) = b) :
    RepT x J B (Pressure.beforeFree d m X) ⟨addO t.N a, subO t.L b, subO t.T tt⟩ := by
  subst htt ha hb
  have G := hI.env.guards
  have hY : RepT x J B
      ⟨X.N, X.L, X.T - Pressure.scalar (1 / (m : ℝ)) * Pressure.degreePart (Pressure.euler d X) m⟩
      ⟨t.N, t.L, subO t.T (mulO B (cstO m [(1, 0)]) (hcO m eu))⟩ :=
    ⟨h.1, h.2.1, rep_sub h.2.2 (rep_mul (rep_scalar_inv (by omega)) (rep_hc (n' := B) heu le_rfl))⟩
  have hZ : RepT x J B
      ⟨X.N + Pressure.axial (fun l => 1 / (2 * d.k l)) * Pressure.degreePart (Pressure.longResidual d
        ⟨X.N, X.L, X.T - Pressure.scalar (1 / (m : ℝ)) * Pressure.degreePart (Pressure.euler d X) m⟩) m,
        X.L, X.T - Pressure.scalar (1 / (m : ℝ)) * Pressure.degreePart (Pressure.euler d X) m⟩
      ⟨addO t.N (mulR B I.k2i (hcO m (longO n I ⟨t.N, t.L, subO t.T (mulO B (cstO m [(1, 0)]) (hcO m eu))⟩))),
        t.L, subO t.T (mulO B (cstO m [(1, 0)]) (hcO m eu))⟩ :=
    ⟨rep_add hY.1 (rep_mulR G (hI.k2i B) (rep_hc (n' := B) (rep_long hI (hY.mono (by omega))) hm)),
      hY.2.1, hY.2.2⟩
  exact ⟨hZ.1, rep_sub hZ.2.1 (rep_mulR G (hI.k B) (rep_intV (n := 63)
    (rep_hc (rep_jac (hI.mono (k := m - 1) (by omega) (by omega)) (hZ.mono (by omega))) le_rfl))),
    hZ.2.2⟩

variable {d : PressureData} {J : Set ℝ}

theorem rep_oneBF3 (h : d.RegularOn J) (hR : d.RatesOn J) (hP : PilotRegime d) :
    RepT (vars d) J B (Pressure.beforeFree d 3 (Pressure.shape d 2)) oneBF3 := by
  have hI := pilotIns_ok h hR hP (n := 3) (by norm_num) (by norm_num)
  have hn : 3 + 2 ≤ B := by unfold B; norm_num
  have hX2 : RepT (vars d) J B (Pressure.shape d 2) oneX2 := rep_shape hI hn 2 (by norm_num)
  exact rep_bf_direct hI hX2 le_rfl (by norm_num) hn
    (rep_eulerLow (hI.mono (k := 2) (by norm_num) (by norm_num)) (hX2.mono (by unfold B; norm_num)))
    rfl rfl rfl

theorem rep_oneW3 (h : d.RegularOn J) (hR : d.RatesOn J) (hP : PilotRegime d) :
    RepT (vars d) J 3 (Pressure.W d (Pressure.beforeFree d 3 (Pressure.shape d 2))) oneW3 :=
  rep_W (pilotIns_ok h hR hP (n := 3) (by norm_num) (by norm_num))
    ((rep_oneBF3 h hR hP).mono (by unfold B; norm_num))

theorem rep_oneTC (h : d.RegularOn J) (hR : d.RatesOn J) (hP : PilotRegime d) :
    Rep (vars d) J B (Pressure.axial (Pressure.coeff
      (Pressure.terminal d (Pressure.beforeFree d 3 (Pressure.shape d 2)) 3) (3 - 1 - 1) 1)) oneTC := by
  have hI := pilotIns_ok h hR hP (n := 3) (by norm_num) (by norm_num)
  have hBF4 := (rep_oneBF3 h hR hP).mono (n := B) (m := 3 + 1) (by unfold B; norm_num)
  exact rep_termAt (m := 3) (i := 1) (j := 1) (by norm_num)
    (rep_PuAtOf hI (rep_oneW3 h hR hP) hBF4 (i := 1) (j := 2) (by norm_num) 0)
    (rep_PvAtOf hI (rep_oneW3 h hR hP) hBF4 (i := 2) (j := 1) (by norm_num) 0) B

theorem rep_oneX3 (h : d.RegularOn J) (hR : d.RatesOn J) (hP : PilotRegime d) :
    RepT (vars d) J B (Pressure.shape d 3) oneX3 :=
  rep_advAt (pilotIns_ok h hR hP (n := 3) (by norm_num) (by norm_num)) (rep_oneBF3 h hR hP)
    (rep_oneTC h hR hP) (by norm_num)

theorem rep_oneWX (hc : oneCheck = true) (h : d.RegularOn J) (hR : d.RatesOn J) (hP : PilotRegime d) :
    RepT (vars d) J 3 (Pressure.W d (Pressure.shape d 3)) oneWX := by
  have hI := pilotIns_ok h hR hP (n := 3) (by norm_num) (by norm_num)
  have hBF3 := (rep_oneBF3 h hR hP).mono (n := B) (m := 3) (by unfold B; norm_num)
  have hg : Rep (vars d) J 3 (Pressure.axial (Pressure.free d 3
      (Pressure.beforeFree d 3 (Pressure.shape d 2))) * Pressure.u ^ 3) oneG3 :=
    (rep_mul (rep_freeAt hI (rep_oneTC h hR hP) (by norm_num)) (rep_pow rep_u 3)).mono
      (by unfold B; norm_num)
  simp only [oneCheck, Bool.and_eq_true] at hc
  exact rep_WaddL hI hBF3 hc.1.1.1 (rep_oneW3 h hR hP) hg hc.1.1.2

/-- `coeff (axial c) 0 0 = c` (as in `PressureFastRow3`). -/
theorem coeff_axial_key00 (c : ℝ → ℝ) (l : ℝ) : (Pressure.axial c).coeff (key 0 0) l = c l := by
  have hk : key 0 0 = 0 := by simp [key]
  rw [hk, Pressure.axial, MvPolynomial.coeff_C, ite_eq_left rfl]

theorem c32_of (hc : oneCheck = true) (h : d.RegularOn J) (hR : d.RatesOn J) (hP : PilotRegime d) :
    ∀ l ∈ J, inputValue d QS.RowLift.jet_C32_0 l = 24 * Pressure.C d 3 2 l := by
  intro l hl
  have hI := pilotIns_ok h hR hP (n := 3) (by norm_num) (by norm_num)
  have hW := rep_oneWX hc h hR hP
  have hX4 := (rep_oneX3 h hR hP).mono (n := B) (m := 3 + 1) (by unfold B; norm_num)
  have hr := rep_termAt (m := 3) (i := 0) (j := 2) (by norm_num)
    (rep_PuAtOf hI hW hX4 (i := 0) (j := 3) (by norm_num) 0)
    (rep_PvAtOf hI hW hX4 (i := 1) (j := 2) (by norm_num) 0) 0
  have hg := pilot_guards h hl
  simp only [oneCheck, Bool.and_eq_true] at hc
  have hf := finalCheck_sound hr hc.1.2 (by norm_num) hl hg.1 hg.2
  rw [mono_zero, coeff_axial_key00] at hf
  have hv : val (vars d) l QS.RowLift.jet_C32_0 = inputValue d QS.RowLift.jet_C32_0 l := rfl
  rw [← hv, hf]
  unfold Pressure.C Pressure.column
  push_cast
  ring

theorem q3_of (hc : oneCheck = true) (h : d.RegularOn J) (hR : d.RatesOn J) (hP : PilotRegime d) :
    ∀ l ∈ J, inputValue d QS.RowLift.jet_Q3_0 l = 12 * Pressure.Q d 3 l := by
  intro l hl
  have hI := pilotIns_ok h hR hP (n := 3) (by norm_num) (by norm_num)
  have hW := rep_oneWX hc h hR hP
  have hX4 := (rep_oneX3 h hR hP).mono (n := B) (m := 3 + 1) (by unfold B; norm_num)
  have hr := rep_termAt (m := 3) (i := 2) (j := 0) (by norm_num)
    (rep_PuAtOf hI hW hX4 (i := 2) (j := 1) (by norm_num) 0)
    (rep_PvAtOf hI hW hX4 (i := 3) (j := 0) (by norm_num) 0) 0
  have hg := pilot_guards h hl
  simp only [oneCheck, Bool.and_eq_true] at hc
  have hf := finalCheck_sound hr hc.2 (by norm_num) hl hg.1 hg.2
  rw [mono_unit, coeff_axial_key00] at hf
  have hv : val (vars d) l QS.RowLift.jet_Q3_0 = inputValue d QS.RowLift.jet_Q3_0 l := rfl
  rw [← hv, hf]
  unfold Pressure.Q Pressure.C Pressure.column
  have hn : vars d 2 l = d.profiles.n := rfl
  rw [hn]
  push_cast
  ring

end Sound

/-! ### The evaluation (cluster only) -/

theorem one_check : oneCheck = true := by decide +kernel

theorem c32_fastone {d : PressureData} {J : Set ℝ} (h : d.RegularOn J) (hR : d.RatesOn J)
    (hP : PilotRegime d) : ∀ l ∈ J, inputValue d QS.RowLift.jet_C32_0 l = 24 * Pressure.C d 3 2 l :=
  c32_of one_check h hR hP

theorem q3_fastone {d : PressureData} {J : Set ℝ} (h : d.RegularOn J) (hR : d.RatesOn J)
    (hP : PilotRegime d) : ∀ l ∈ J, inputValue d QS.RowLift.jet_Q3_0 l = 12 * Pressure.Q d 3 l :=
  q3_of one_check h hR hP

end

end QS.PressureInput.M209FastOne
