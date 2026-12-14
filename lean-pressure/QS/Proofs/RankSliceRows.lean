module

public import QS.Defs.BinormalMoments
public import QS.Defs.RankOneRows

/-! Companion 15, part one: the two moment laws from the third-degree rows `R₃₂`, `R₃₁`
(X157/constant (2)–(3), X157/REVIEW §3, X177/result §15).

This is the one exact computation of part one. It is left open here as `moment_laws`.

**What it says.** In L (`h = 1`, `b = j = 0`) with `e = d₃ = 0`, on the whole line, with the tilt
law and the lower rows `R₂₀ = R₂₁ = R₃₀ = R₃₁ = R₃₂ = 0` and constant energy `E`, at every point
with `r = x² + y² > 0`:
`D²S = w [p₁ + 2p₂ m + p₃ (m² + w⁻²)]` and `D𝒯 = w [p₀ + 2p₁ m + p₂ (m² + w⁻²)] - DS`,
with `g = 2E² - 2I²E`, `λ = 2I`, `C = 2I - P` and `(p₀,p₁,p₂,p₃) = (3H₃₁/4, H₂₂/2, 3H₁₃/4, 3H₀₄)`.

**The computation (X157/momcheck.py, lmom.py, disk.py, output momcheck.txt).** In the
normalization of disk.py, with `S, Φ = wP_t(m)/3 + p₃ν, Ξ = wP(m) + νP_tt(m)/6`, `ν = 1/w`,
`F = (νG - Cy)' - 2νy S'`, the two rows are
`R₃₂ = 4 (Φ - S'')` and `R₃₁ = 8 (Ξ - F)`
as identities in the free jets `w, x, y, v, v', v''` with `νw = 1`, after the substitution
`x' = (2y - v)y - w/4`, `y' = (v - 2y)x` (valid where `r > 0` and `E' = 0`, with
`v = 2y - ((x' + w/4)y - y'x)/r`), `d₃ = e = 0`, `s = -m` and `Dm = 1 + 2νy`. The free
functions `f₂, f₃` do not occur in `R₃₂, R₃₁` once `Df₂` is prescribed by `R₂₀ = 0` (disk.py sets
`Df_m = -r·R⁰_{m0}/m`; in Lean this is `FreeIdentitiesOn.change` with `X = 0`). The profile
derivatives `P₁, A₁` do not occur. Then `R₃₂ = 0` is the first law and
`T' = F - S' - mS''`, `Ξ - mΦ = w[p₀ + 2p₁m + p₂(m² + ν²)]` give the second from `R₃₁ = 0`.

**Inputs.** The Lean rows `RankOne.Data.row 3 i` are the coefficients of the degree-two part of
the raw curl of `shape 3` (X177 reviewed the encoding against disk.py as FAITHFUL). A Lean proof
needs the symbolic evaluation of `row 3 1` and `row 3 2` as polynomials in the jets of
`k, τ, s, f₂, f₃` (through order three in `l`), the product rule for `Pressure.D` on smooth
coefficients, and the substitutions above. It is of the size of the row-3 evaluation of the
pressure project (M205, `QS/Lib/PressureInputRow3*.lean`), with a generated certificate. The
factors `4` and `8` above are disk.py's; the statement below uses only that both rows vanish,
so it does not depend on the normalization of the Lean rows. -/

namespace QS.RankSlice

/-- The moment laws of companion 15 at a point with `r > 0`, from the lower rows (open: the exact
evaluation of `R₃₂, R₃₁` described in the module docstring). -/
public theorem moment_laws (d : RankOne.Data) (E : ℝ) (hL : d.c.InL) (he : d.c.e = 0)
    (hd : d.c.d₃ = 0) (reg : d.RegularOn Set.univ) (ric : d.RiccatiOn Set.univ)
    (low : d.LowerRowsOn Set.univ) (hE : ∀ l, d.energy l = E) (l : ℝ)
    (hr : 0 < Moments.r d.L₀ d.y l) :
    deriv (deriv (Moments.S E d.L₀ d.y)) l =
        d.K l * (d.c.higher 2 2 / 2 + 2 * (3 * d.c.higher 1 3 / 4) * (-d.s) l +
          3 * d.c.higher 0 4 * ((-d.s) l ^ 2 + (d.K l)⁻¹ ^ 2)) ∧
      deriv (Moments.T E (2 * E ^ 2 - 2 * d.c.I ^ 2 * E) (2 * d.c.I) (2 * d.c.I - d.c.P)
          d.K d.L₀ d.y (-d.s)) l =
        d.K l * (3 * d.c.higher 3 1 / 4 + 2 * (d.c.higher 2 2 / 2) * (-d.s) l +
          3 * d.c.higher 1 3 / 4 * ((-d.s) l ^ 2 + (d.K l)⁻¹ ^ 2)) -
        deriv (Moments.S E d.L₀ d.y) l := sorry

end QS.RankSlice
