module

public import QS.Proofs.RankTransverseSpec

/-! Lane M231. The two local steps of 13 (`statements/TransverseKernelRigidity.md`)
that remain open, in the forms X157 proves (`RankTransverseSpec`). They are the
moving and the constant-curvature halves of X157/algebraic.md with poles.md,
bounded.md, fast.md and linear.md (X157/transverse steps 2 and 5, X157/REVIEW §2
"Algebraic norm and constant curvature" and "Poles and periodicity" items 1–4).

Inputs needed by a proof, in order:
1. the exact reduction of the rows `R₂₀, R₃₂, R₃₀, R₄₃` of `QS.Defs.RankOneRows` to
   the four corrected equations `[Q]₄ = 0, [C]₅ = 0, [M]₄ + 6KD₄ + 2E_P = 0,
   [N]₇ − 12K²XD₄/5 − 2K(X+2p)E_P/5 = 0` of X157/disk (2), with `D₄ = H₄₀` in V,
   `E_P = P(3 − 2b₂₀)/4`, `b₂₀ = e/4`, `b₁₁ = j/3` (certificate: X157/vcheck.py,
   transcript vcheck.txt; the recurrence itself against X157/disk.py: X177/compare.py);
2. analyticity of the polar flow on `G > 0` (pivots `8G/3`, `−G`) and the algebraic
   closure of the germ (X157/algebraic.md);
3. the pole analysis (X157/poles.md, fast.md, linear.md, bounded.md), with the raw
   rows `R₄₂, R₄₀` for the bounded tests and `D₄ = H₄₀ ≥ 0`, `H₅₀ = 0` if `D₄ = 0`. -/

public section

namespace QS.RankTransverse

/-- Open: X157/transverse step 2 with algebraic.md, poles.md, bounded.md, fast.md,
linear.md and the exact reduction of the rows (X157/vcheck.py). -/
theorem movingInvariants : MovingInvariants := sorry

/-- Open: X157/algebraic.md §Constant curvature with the finite-place argument of
poles.md, and the same row reduction. -/
theorem constantInvariants : ConstantInvariants := sorry

end QS.RankTransverse
