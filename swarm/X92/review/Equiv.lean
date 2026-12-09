module

public import QS.Statements.N
public import QS.Statements.N_witness_pair
public import QS.Statements.N_witness_elliptic
public import QS.Statements.N_witness_elliptic_vacuum
public import QS.X90.Statements.N
public import QS.X90.Statements.N_witness_pair
public import QS.X90.Statements.N_witness_elliptic
public import QS.X90.Statements.N_witness_elliptic_vacuum
import QS.Proofs.NCircle
import Mathlib.Tactic.NormNum

/-! X92's careful referee: X92's `QS.N` (lane X92, commit 486b4a2) is equivalent to X90's
`QS.N` (the uncommitted working-tree files of `~/Code/mhd_wt/X90/lean/QS/`, copied here under
the namespace `QS.X90`). The witnesses are compared too: `pair` and `elliptic_vacuum` are
equivalent; X90's `elliptic` implies X92's (X90 asks for nonzero curl at the elliptic point of
the curve, X92 somewhere in the neighbourhood). -/

@[expose] public section

namespace QS.Equiv

open scoped ContDiff

/-! ### The two curve structures are the same data -/

/-- X92's closed curve, read as X90's. -/
def toX90 (Γ : QS.ClosedCurve) : QS.X90.ClosedCurve where
  γ := Γ.point
  period := Γ.period
  period_pos := Γ.period_pos
  periodic := Γ.periodic
  contDiff := Γ.contDiff
  injOn := Γ.embedded
  regular := Γ.regular

/-- X90's closed curve, read as X92's. -/
def ofX90 (Γ : QS.X90.ClosedCurve) : QS.ClosedCurve where
  point := Γ.γ
  period := Γ.period
  period_pos := Γ.period_pos
  periodic := Γ.periodic
  embedded := Γ.injOn
  contDiff := Γ.contDiff
  regular := Γ.regular

theorem toX90_ofX90 (Γ : QS.X90.ClosedCurve) : toX90 (ofX90 Γ) = Γ := rfl

theorem ofX90_toX90 (Γ : QS.ClosedCurve) : ofX90 (toX90 Γ) = Γ := rfl

/-! ### The vector calculus agrees -/

theorem E3_eq : QS.E3 = QS.X90.E3 := rfl

theorem cross_eq (v w : QS.E3) : QS.E3.cross v w = QS.X90.cross v w := rfl

theorem div_eq (F : QS.E3 → QS.E3) (p : QS.E3) : QS.E3.div F p = QS.X90.div F p := rfl

theorem curl_eq (F : QS.E3 → QS.E3) (p : QS.E3) : QS.E3.curl F p = QS.X90.curl F p := rfl

theorem normalPlane_eq (Γ : QS.ClosedCurve) (t : ℝ) :
    Γ.normalPlane t = (toX90 Γ).normalPlane t := rfl

theorem axisBeta_eq (B u : QS.E3 → QS.E3) (p v w : QS.E3) :
    QS.axisBeta B u p v w = QS.X90.beta B u p v w := rfl

theorem ellipticAt_iff (Γ : QS.ClosedCurve) (B u : QS.E3 → QS.E3) (t : ℝ) :
    QS.EllipticAt Γ B u t ↔ QS.X90.EllipticAt (toX90 Γ) B u t := Iff.rfl

/-! ### The pair conditions agree, field by field -/

theorem pairConditions_iff (k : ℕ∞ω) (Γ : QS.ClosedCurve) (U : Set QS.E3)
    (B u : QS.E3 → QS.E3) :
    QS.PairConditions k Γ U B u ↔ QS.X90.SolenoidalAxisPair k (toX90 Γ) U B u :=
  ⟨fun h ↦ ⟨h.one_le, h.isOpen, h.contains, h.fieldRegular, h.witnessRegular, h.divB, h.divU,
      h.normalized, h.nonzero, h.tangent, h.parallel⟩,
    fun h ↦ ⟨h.one_le_k, h.isOpen, h.contains, h.contDiffB, h.contDiffU, h.divB, h.divU,
      h.normalized, h.nonzero, h.tangent, h.parallel⟩⟩

theorem isPair_iff (k : ℕ∞ω) (Γ : QS.ClosedCurve) (U : Set QS.E3) (B u : QS.E3 → QS.E3) :
    QS.IsPair k Γ U B u ↔ QS.X90.PairAlong k (toX90 Γ) U B u :=
  ⟨fun h ↦
    { toSolenoidalAxisPair := (pairConditions_iff k Γ U B u).1 h.toPairConditions
      commute := h.commute
      curlB := h.curlB },
   fun h ↦
    { toPairConditions := (pairConditions_iff k Γ U B u).2 h.toSolenoidalAxisPair
      curlB := h.curlB
      commute := h.commute }⟩

/-! ### The main statement -/

/-- **X92's `QS.N` and X90's `QS.N` are equivalent.** -/
theorem N_iff : QS.N ↔ QS.X90.N := by
  constructor
  · intro h Γ U B u hp t
    exact h (ofX90 Γ) U B u ((isPair_iff ∞ (ofX90 Γ) U B u).2 hp) t
  · intro h Γ U B u hp t
    exact h (toX90 Γ) U B u ((isPair_iff ∞ Γ U B u).1 hp) t

/-! ### The witnesses -/

theorem N_witness_pair_iff : QS.N_witness_pair ↔ QS.X90.N_witness_pair := by
  constructor
  · rintro ⟨Γ, U, B, u, h⟩
    exact ⟨toX90 Γ, U, B, u, (isPair_iff ∞ Γ U B u).1 h⟩
  · rintro ⟨Γ, U, B, u, h⟩
    exact ⟨ofX90 Γ, U, B, u, (isPair_iff ∞ (ofX90 Γ) U B u).2 h⟩

theorem N_witness_elliptic_vacuum_iff :
    QS.N_witness_elliptic_vacuum ↔ QS.X90.N_witness_elliptic_vacuum := by
  constructor
  · rintro ⟨Γ, U, B, u, hc, hcurl, hbr, t, he⟩
    exact ⟨toX90 Γ, U, B, u, t,
      { toSolenoidalAxisPair := (pairConditions_iff ∞ Γ U B u).1 hc, curlB := hcurl }, hbr, he⟩
  · rintro ⟨Γ, U, B, u, t, hc, hbr, he⟩
    exact ⟨ofX90 Γ, U, B, u,
      (pairConditions_iff ∞ (ofX90 Γ) U B u).2 hc.toSolenoidalAxisPair, hc.curlB, hbr, t, he⟩

/-- X90's ellipticity witness implies X92's: X90 asks for curl B ≠ 0 at the elliptic point
`Γ.γ t` itself, X92 only at some point of `U`. -/
theorem N_witness_elliptic_of_X90 : QS.X90.N_witness_elliptic → QS.N_witness_elliptic := by
  rintro ⟨Γ, U, B, u, t, hc, hcurl, he⟩
  exact ⟨ofX90 Γ, U, B, u, (pairConditions_iff ∞ (ofX90 Γ) U B u).2 hc.toSolenoidalAxisPair,
    hc.commute, ⟨Γ.γ t, hc.contains ⟨t, rfl⟩, hcurl⟩, t, he⟩

/-- The converse holds after strengthening X92's curl clause to the elliptic point. -/
theorem N_witness_elliptic_X90_iff :
    QS.X90.N_witness_elliptic ↔
      ∃ (Γ : QS.ClosedCurve) (U : Set QS.E3) (B u : QS.E3 → QS.E3) (t : ℝ),
        QS.PairConditions ∞ Γ U B u ∧ (∀ x ∈ U, VectorField.lieBracket ℝ u B x = 0) ∧
        QS.E3.curl B (Γ.point t) ≠ 0 ∧ QS.EllipticAt Γ B u t := by
  constructor
  · rintro ⟨Γ, U, B, u, t, hc, hcurl, he⟩
    exact ⟨ofX90 Γ, U, B, u, t,
      (pairConditions_iff ∞ (ofX90 Γ) U B u).2 hc.toSolenoidalAxisPair, hc.commute, hcurl, he⟩
  · rintro ⟨Γ, U, B, u, t, hc, hcomm, hcurl, he⟩
    exact ⟨toX90 Γ, U, B, u, t,
      { toSolenoidalAxisPair := (pairConditions_iff ∞ Γ U B u).1 hc, commute := hcomm },
      hcurl, he⟩

/-- X92's own elliptic example (`QS.CircleExample`: the unit circle, B = K/s + w, u = K) meets
X90's stronger form: its curl is (0, 3, 0) at the elliptic point (1, 0, 0). Uses one lemma,
`CircleExample.curl_nonzero_at_axis`, added to `QS/Proofs/NCircle.lean` in this scratch worktree. -/
theorem X90_N_witness_elliptic_of_X92_example : QS.X90.N_witness_elliptic :=
  N_witness_elliptic_X90_iff.2 ⟨CircleExample.circle, CircleExample.domain,
    CircleExample.magnetic 1, CircleExample.generator 0, 0, CircleExample.conditions 1 0 (by norm_num),
    CircleExample.commute 1, CircleExample.curl_nonzero_at_axis,
    CircleExample.elliptic 1 0 (by norm_num)⟩

end QS.Equiv
