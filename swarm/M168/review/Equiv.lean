module

public import QS.Statements.N
public import QS.Statements.N_witness_pair
public import QS.Statements.N_witness_elliptic
public import QS.Statements.N_witness_elliptic_vacuum
public import QS.X92.N
public import QS.X92.N_witness_pair
public import QS.X92.N_witness_elliptic
public import QS.X92.N_witness_elliptic_vacuum
import QS.Proofs.N_witness_elliptic
import Mathlib.LinearAlgebra.Span.Defs

/-! The careful referee of M168: M168's `QS.N` and its witnesses against X92's (copied from branch `swarm`,
b1beb6c, into `QS/X92/` with the namespace `QS.X92`). -/

namespace QS.EquivX92

open scoped ContDiff

/-! ### The vector calculus is the same, definitionally -/

public theorem cross_eq (v w : E3) : QS.cross v w = QS.X92.E3.cross v w := rfl

public theorem divergence_eq (F : E3 → E3) (x : E3) : QS.divergence F x = QS.X92.E3.div F x := rfl

public theorem curl_eq (F : E3 → E3) (x : E3) : QS.curl F x = QS.X92.E3.curl F x := rfl

public theorem beta_eq (B u : E3 → E3) (p v w : E3) : QS.beta B u p v w = QS.X92.axisBeta B u p v w := rfl

/-! ### Curves: a pair `(γ, L)` with `IsClosedCurve γ L` is a bundled `ClosedCurve` -/

public def toX92 (γ : ℝ → E3) (L : ℝ) (h : IsClosedCurve γ L) : QS.X92.ClosedCurve where
  point := γ
  period := L
  period_pos := h.period_pos
  periodic := h.periodic
  embedded := h.injOn
  contDiff := h.contDiff
  regular := h.deriv_ne_zero

public theorem ofX92 (Γ : QS.X92.ClosedCurve) : IsClosedCurve Γ.point Γ.period :=
  ⟨Γ.period_pos, Γ.periodic, Γ.contDiff, Γ.embedded, Γ.regular⟩

public theorem tangentLine_eq (Γ : QS.X92.ClosedCurve) (t : ℝ) :
    QS.tangentLine Γ.point t = Γ.tangentLine t := rfl

public theorem normalPlane_eq (Γ : QS.X92.ClosedCurve) (t : ℝ) :
    QS.normalPlane Γ.point t = Γ.normalPlane t := rfl

public theorem isEllipticAt_iff (Γ : QS.X92.ClosedCurve) (B u : E3 → E3) (t : ℝ) :
    QS.IsEllipticAt Γ.point B u t ↔ QS.X92.EllipticAt Γ B u t := Iff.rfl

/-! ### Pairs, for every regularity index k -/

theorem parallel_iff (a b : E3) : a ∈ Submodule.span ℝ {b} ↔ ∃ c : ℝ, a = c • b := by
  rw [Submodule.mem_span_singleton]
  exact ⟨fun ⟨c, hc⟩ => ⟨c, hc.symm⟩, fun ⟨c, hc⟩ => ⟨c, hc.symm⟩⟩

public theorem isPair_iff (k : WithTop ℕ∞) (Γ : QS.X92.ClosedCurve) (N : Set E3) (B u : E3 → E3) :
    QS.IsPair k Γ.point N B u ↔ QS.X92.IsPair k Γ N B u := by
  constructor
  · intro h
    exact
      { one_le := h.one_le, isOpen := h.isOpen, contains := h.curve_subset,
        fieldRegular := h.contDiffOn_B, witnessRegular := h.contDiffOn_u,
        divB := h.div_B, divU := h.div_u, normalized := h.inner_eq_one,
        nonzero := h.B_ne_zero, tangent := h.B_tangent,
        parallel := fun t => (parallel_iff _ _).1 (h.u_parallel t),
        curlB := h.curl_B, commute := h.bracket }
  · intro h
    exact
      { one_le := h.one_le, isOpen := h.isOpen, curve_subset := h.contains,
        contDiffOn_B := h.fieldRegular, contDiffOn_u := h.witnessRegular,
        curl_B := h.curlB, div_B := h.divB, div_u := h.divU, bracket := h.commute,
        inner_eq_one := h.normalized, B_ne_zero := h.nonzero, B_tangent := h.tangent,
        u_parallel := fun t => (parallel_iff _ _).2 (h.parallel t) }

/-! ### The statements -/

/-- M168's `QS.N` and X92's `QS.N` are equivalent. -/
public theorem N_iff : QS.N ↔ QS.X92.N := by
  constructor
  · intro h Γ U B u hp t
    exact h Γ.point Γ.period (ofX92 Γ) U B u ((isPair_iff _ Γ U B u).2 hp) t
  · intro h γ L hγ N B u hp t
    exact h (toX92 γ L hγ) N B u ((isPair_iff _ (toX92 γ L hγ) N B u).1 hp) t

public theorem N_witness_pair_iff : QS.N_witness_pair ↔ QS.X92.N_witness_pair := by
  constructor
  · rintro ⟨γ, L, N, B, u, hγ, hp⟩
    exact ⟨toX92 γ L hγ, N, B, u, (isPair_iff _ (toX92 γ L hγ) N B u).1 hp⟩
  · rintro ⟨Γ, U, B, u, hp⟩
    exact ⟨Γ.point, Γ.period, U, B, u, ofX92 Γ, (isPair_iff _ Γ U B u).2 hp⟩

/-- The vacuum witnesses say the same. -/
public theorem N_witness_elliptic_vacuum_iff :
    QS.N_witness_elliptic_vacuum ↔ QS.X92.N_witness_elliptic_vacuum := by
  constructor
  · rintro ⟨γ, L, N, B, u, hγ, hN, hsub, hB, hu, hcurl, hdivB, hdivu, hin, hne, htan, hpar, hbr, t, he⟩
    exact ⟨toX92 γ L hγ, N, B, u,
      { one_le := by decide, isOpen := hN, contains := hsub, fieldRegular := hB, witnessRegular := hu,
        divB := hdivB, divU := hdivu, normalized := hin, nonzero := hne, tangent := htan,
        parallel := fun t => (parallel_iff _ _).1 (hpar t) },
      hcurl, hbr, t, he⟩
  · rintro ⟨Γ, U, B, u, hc, hcurl, hbr, t, he⟩
    exact ⟨Γ.point, Γ.period, U, B, u, ofX92 Γ, hc.isOpen, hc.contains, hc.fieldRegular,
      hc.witnessRegular, hcurl, hc.divB, hc.divU, hc.normalized, hc.nonzero, hc.tangent,
      fun t => (parallel_iff _ _).2 (hc.parallel t), hbr, t, he⟩

/-- M168's non-vacuum witness implies X92's: M168 asks ellipticity at every point, X92 at one point. -/
public theorem N_witness_elliptic_imp : QS.N_witness_elliptic → QS.X92.N_witness_elliptic := by
  rintro ⟨γ, L, N, B, u, hγ, hN, hsub, hB, hu, hdivB, hdivu, hbr, hin, hne, htan, hpar, hcurl, he⟩
  exact ⟨toX92 γ L hγ, N, B, u,
    { one_le := by decide, isOpen := hN, contains := hsub, fieldRegular := hB, witnessRegular := hu,
      divB := hdivB, divU := hdivu, normalized := hin, nonzero := hne, tangent := htan,
      parallel := fun t => (parallel_iff _ _).1 (hpar t) },
    hbr, hcurl, 0, he 0⟩

/-- The converse holds only because M168's witness is proved (`QS.N_witness_elliptic.proof`): as
statements, X92's (one point) does not give M168's (every point) without a new example. -/
public theorem N_witness_elliptic_iff : QS.N_witness_elliptic ↔ QS.X92.N_witness_elliptic :=
  ⟨N_witness_elliptic_imp, fun _ => QS.N_witness_elliptic.proof⟩

end QS.EquivX92
