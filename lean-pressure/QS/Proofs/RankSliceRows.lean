module

public import QS.Defs.BinormalMoments
public import QS.Defs.RankOneRows
import Mathlib.Tactic.Linarith

/-! Companion 15, part one: the two moment laws from the third-degree rows `R₃₂`, `R₃₁`
(X157/constant (2)–(3), X157/REVIEW §3, X177/result §15).

The exact computation is the open lemma `row_identities`; `moment_laws` follows from it.

**What `row_identities` says.** In L (`h = 1`, `b = j = 0`) with `e = d₃ = 0`, on the whole line,
with the tilt law, `R₂₀ = 0` (which prescribes `Df₂`) and constant energy `E`, at every point with
`r = x² + y² > 0`:
`R₃₂ = 4 (Φ - S'')` and `R₃₁ = 8 (Ψ - 𝒯') + 2 m R₃₂`,
with `Φ = w [p₁ + 2p₂ m + p₃ (m² + w⁻²)]`, `Ψ = w [p₀ + 2p₁ m + p₂ (m² + w⁻²)] - S'`,
`g = 2E² - 2I²E`, `λ = 2I`, `C = 2I - P` and `(p₀,p₁,p₂,p₃) = (3H₃₁/4, H₂₂/2, 3H₁₃/4, 3H₀₄)`.

**Evidence (exact, internally checked).** `swarm/M233/rowcheck.py` re-implements the Lean
definitions of `RankOneSources.lean` and `RankOneRows.lean` (`potential`, `sources`,
`longitudinal`, `lambda`, `metric`, `advect`, `velocity`, `E₁`, `E₂`, the three solves of
`triangular`, `shape`, `row`) in sympy, independently of X157/disk.py, with the axial derivative a
derivation on jet symbols. Control: with free jets and symbols `d₃, e, j` it reproduces 12's
recentered identity `R₂₁ = 4E' + K(d₃ - 2se + s²j) + j/K` and `R₂₀ = R₃₀ = 0`. Main: with
`Dk = kx`, `Dm = 1 + 2y/K`, `Dx = (2y - V)y - K/4`, `Dy = (V - 2y)x` (free `V, V', …`, which
encodes `E' = 0` where `r > 0`, X157/constant §1) and `Df_m = -initial m 0 / (mK)`, both
identities hold exactly (`swarm/M233/rowcheck.txt`). These are X157's `R₃₂ = 4(Φ - S'')`,
`R₃₁ = 8(Ξ - F)` (momcheck.py), now in the normalization of the Lean rows. The profile
derivatives `P₁, A₁`, the cubic `a₃` and the quintic coefficients do not occur.

**Size** (`rowcheck.py size`, free jets, tilt law substituted, `Df₂, Df₃` free): `R₃₁` has 113
monomials over `3k⁴` in `x, …, x'''`, `y, …, y'''`, `s`, `f₂, f₂', f₂''`; `R₃₂` has 90 monomials over
`6k²` in jets up to `x'''`, `y⁗`, `f₂'''`. Neither contains `f₃`, so `R₃₀ = 0` is not needed.

**What a Lean proof needs.** The symbolic evaluation of `row 3 1`, `row 3 2` (and of `row 2 0` for
`Df₂`) as polynomials in the jets of `k, τ, s, f₂`, the product rule for
`Pressure.D` on smooth coefficients, and the substitution above at a point with `r > 0`, where
`V = 2y - ((x' + w/4)y - y'x)/r` is smooth. The natural route is lane M225's proof of 12's
recentered `R₂₁` (branch M225: `RankDiskJet` coefficient calculus for degree ≤ 2,
`RankDiskRecenter`, transfer `RankDisk.Rep` into M201's differential ring `smooth J`, then
`field_simp; ring`), extended to degree ≤ 3; alternatively the certificate technique of the
row-3 pressure evaluation (M205, `QS/Lib/PressureInputRow3*.lean`). -/

namespace QS.RankSlice

/-- The exact third-degree row identities of companion 15 at a point with `r > 0` (open: the
symbolic evaluation of `R₃₂, R₃₁` described in the module docstring; exact evidence in
`swarm/M233/rowcheck.py`). -/
public theorem row_identities (d : RankOne.Data) (E : ℝ) (hL : d.c.InL) (he : d.c.e = 0)
    (hd : d.c.d₃ = 0) (reg : d.RegularOn Set.univ) (ric : d.RiccatiOn Set.univ)
    (r20 : ∀ l, d.row 2 0 l = 0) (hE : ∀ l, d.energy l = E)
    (l : ℝ) (hr : 0 < Moments.r d.L₀ d.y l) :
    d.row 3 2 l = 4 * (d.K l * (d.c.higher 2 2 / 2 + 2 * (3 * d.c.higher 1 3 / 4) * (-d.s) l +
          3 * d.c.higher 0 4 * ((-d.s) l ^ 2 + (d.K l)⁻¹ ^ 2)) -
        deriv (deriv (Moments.S E d.L₀ d.y)) l) ∧
    d.row 3 1 l = 8 * (d.K l * (3 * d.c.higher 3 1 / 4 + 2 * (d.c.higher 2 2 / 2) * (-d.s) l +
          3 * d.c.higher 1 3 / 4 * ((-d.s) l ^ 2 + (d.K l)⁻¹ ^ 2)) -
        deriv (Moments.S E d.L₀ d.y) l -
        deriv (Moments.T E (2 * E ^ 2 - 2 * d.c.I ^ 2 * E) (2 * d.c.I) (2 * d.c.I - d.c.P)
          d.K d.L₀ d.y (-d.s)) l) + 2 * (-d.s) l * d.row 3 2 l := sorry

/-- The moment laws of companion 15 at a point with `r > 0`, from the lower rows. -/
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
        deriv (Moments.S E d.L₀ d.y) l := by
  obtain ⟨_, _, _, r31, r32⟩ := low l (Set.mem_univ l)
  obtain ⟨h32, h31⟩ := row_identities d E hL he hd reg ric
    (fun t => (low t (Set.mem_univ t)).1) hE l hr
  rw [r32] at h32 h31
  rw [r31] at h31
  constructor <;> linarith

end QS.RankSlice
