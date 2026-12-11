module

public import QS.Proofs.CurveNoPoleIClearing
import QS.Proofs.CurveNoPoleISourceFields
import QS.Proofs.CurveNoPoleISourceSound
import QS.Proofs.CurveNoPoleIJetS6
import QS.Proofs.EightRowsAreFour
import QS.Proofs.CurveNoPoleISourceR0
import QS.Proofs.CurveNoPoleISourceR1
import QS.Proofs.CurveNoPoleISourceR2
import QS.Proofs.CurveNoPoleISourceR3
import QS.Proofs.CurveNoPoleISourceR4
import QS.Proofs.CurveNoPoleISourceR5
import QS.Proofs.CurveNoPoleISourceR6
import QS.Proofs.CurveNoPoleISourceR7

public section
namespace QS.CurveNoPoleIProof
open TStar Cert Cert.Place HahnSeries LaurentSeries

theorem source_zero {k : Constants ℂ} {ψ : ChartRing →ₐ[ℂ] Series} {V : Series} (hg : IsGerm k ψ V) :
    ∀ c ∈ clearings, ψ (c.source.qeval (clearingLetters k false)) = 0 := by
  let := charZero_of_injective_ringHom (C : ℂ →+* Series).injective
  have row (i : Fin 8) (hc : SourceRow.compare i = true) :
      ψ ((SourceRow.certificate i).source.qeval (clearingLetters k false)) = 0 :=
    (SourceRow.source_value k ψ (packed_s6 k) i hc).trans (hg.1 _ ((EightRowsAreFour.proof k).2 i))
  simp only [clearings,List.forall_mem_cons]
  exact ⟨row 0 SourceRow.compare0,
    row 1 SourceRow.compare1,
    row 2 SourceRow.compare2,
    row 3 SourceRow.compare3,
    row 4 SourceRow.compare4,
    row 5 SourceRow.compare5,
    row 6 SourceRow.compare6,
    row 7 SourceRow.compare7,
    SourceField.source_zero k ψ 0,
    SourceField.source_zero k ψ 1,
    SourceField.source_zero k ψ 2,
    SourceField.source_zero k ψ 3,
    by simp⟩

theorem Canonical.solution {ch k ψ V} (h : Canonical ch k ψ V) :
    FiniteSolution ch (seriesPoint ch k ψ V) := h.finiteSolution (source_zero h.germ)

end QS.CurveNoPoleIProof
