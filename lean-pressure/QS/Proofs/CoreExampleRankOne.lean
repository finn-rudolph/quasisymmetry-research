module

public import QS.Defs.RankExamples

/-! Lane M214. The two rank-one controls of S6 lines 972–980 (`statements/PrimitiveRanks.md`,
Witnesses) as fillings of 06. -/

@[expose] public section

namespace QS.CoreExample

open FillingExample

/-- The vertical control `Ψ_v` of S6 is a rank-one filling with vertical Hessian. -/
theorem hasRankOneFilling_vertical (p₀ : ℝ) :
    HasRankOneFilling verticalPrimitive (fun _ => north) p₀ := sorry

/-- The radial control `Ψ_r` of S6 is a rank-one filling with radial Hessian. -/
theorem hasRankOneFilling_radial (p₀ : ℝ) : HasRankOneFilling radialPrimitive id p₀ := sorry

end QS.CoreExample
