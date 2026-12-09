module

public import QS.Statements.TParts_witness_moving
import QS.Proofs.TStar4RowsOnly
import QS.Proofs.TStarPrimes
import QS.Proofs.TStarChartDomain
import Mathlib.RingTheory.AlgebraicIndependent.Transcendental
import Mathlib.RingTheory.Algebraic.Basic
import Mathlib.SetTheory.Cardinal.Order

/-! The witness is the zero ideal, at X91's constants `moving`, where `D η` does not vanish at a
point (`QS.TStar4RowsOnly.proof`). The chart ring is a domain in which `t` and `a` are
algebraically independent (`QS/Proofs/TStarChartDomain.lean`). -/

namespace QS

open TStar

public theorem TParts_witness_moving.proof : TParts_witness_moving := by
  obtain ⟨k, hk, p, -, i, hi⟩ := TStar4RowsOnly.proof
  have hdom : IsDomain ChartRing := isDomain_chartRing
  have hprime : (⊥ : Ideal ChartRing).IsPrime := Ideal.isPrime_bot
  refine ⟨k, hk, ⊥, hprime, ?_, ⟨i, ?_⟩, ?_, ?_⟩
  · intro f hf
    rw [Ideal.mem_bot.mp hf, map_zero]
    exact Ideal.zero_mem _
  · intro h
    exact hi (by rw [Ideal.mem_bot.mp h, map_zero])
  · rw [trdegMod_eq_trdeg_quotient]
    have hinj : Function.Injective (Ideal.Quotient.mkₐ ℂ (⊥ : Ideal ChartRing)) :=
      (RingHom.injective_iff_ker_eq_bot (Ideal.Quotient.mk (⊥ : Ideal ChartRing))).mpr
        Ideal.mk_ker
    have hc : Function.Injective (![Coord.t, Coord.a] : Fin 2 → Coord) := by decide
    have h1 : AlgebraicIndependent ℂ (coord ∘ ![Coord.t, Coord.a]) :=
      algebraicIndependent_coord.comp _ hc
    have h2 : AlgebraicIndependent ℂ
        (Ideal.Quotient.mkₐ ℂ (⊥ : Ideal ChartRing) ∘ (coord ∘ ![Coord.t, Coord.a])) :=
      h1.map' hinj
    simpa using h2.cardinalMk_le_trdeg
  · rintro ⟨c, hc⟩
    refine algebraicIndependent_coord.transcendental .t ?_
    rw [sub_eq_zero.mp (Ideal.mem_bot.mp hc)]
    exact isAlgebraic_algebraMap c

end QS
