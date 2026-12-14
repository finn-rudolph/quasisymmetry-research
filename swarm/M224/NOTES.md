STATUS 14:07 | now: result.md written for bbc8d2b (check PASS); next trying the leaf chart port (M228 CoreControlLevel/Leaf to f) with fallback to bbc8d2b | since last: small solid proved from the Hessian (star data, M214 star solid, M228 meridian chart ported), leaf charts reduced to M214's rotChart form; INBOX read | next: port the level radius and leaf chart, stop by 17:00 for the final check
# M224 notes

## State (14:08, commit bbc8d2b)

`QS.ZeroHessianMoments_witness.proof` (`lean-pressure/QS/Proofs/ZeroHessianMoments_witness.lean`)
builds with exactly two named `sorry` lemmas:

- `exists_meridianLabel : ∃ D f, IsMeridianLabel D f` (`ZeroMomentExampleMeridian`), X154 (88) at
  k = 2 in `(t, z) = (R², z)`:
  - `4t ∂ₜₜ(f²) + ∂zz(f²) = 16 t f` on an open `D ∋ (1,0)` in `t > 0`, with `f` smooth;
  - `f(1,0) = 0`, `df(1,0) = 0` and `D²f(1,0)(a,b) = a₁b₁/2 + 2a₂b₂`.
- `exists_rotChart_of_star h hs hε ht : ∃ X, LeafRotChart (leaf …) (rankOneField (prim ε v)) v X`
  (`ZeroMomentExampleLeaf`). This is M214's `rotChart_*` for this label, for every star data
  `(r, b)` and both signs: on each leaf, an equivariant chart (orbit `(1, 0, 1)`) with constant
  poloidal Boozer row.

History of the open lemmas:
- 13:25: `exists_signedLabel` and `exists_signedSolid`.
- 13:40: `exists_signedLabel` was proved from `exists_meridianLabel`.
- 13:45: `exists_signedSolid` was split into star data (proved), `exists_meridianChart_of_star`
  and `exists_signedCharts_of_star`.
- 13:55: `exists_meridianChart_of_star` was proved (port of M228's `CoreControlMeridian`).
- 14:05: `exists_signedCharts_of_star` was proved from `exists_rotChart_of_star`.

Modules (all new, namespace `QS.ZeroMomentExample`):

| module | content |
|---|---|
| `ZeroMomentExampleLabel` | `IsSignedLabel`, `SignedSolid`, `SignedCharts` |
| `ZeroMomentExampleCircle` | η = (cos, sin, 0): Frenet data (k = 1, N = −η, L = e_z, τ = 0), closed curve, range Γ |
| `ZeroMomentExampleField` | B = rankOneField(εv²): smooth, B·K = 1, B = K on Γ, rotation equivariance |
| `ZeroMomentExampleBalance` | curl B = 16εvK, force balance with p = p₀ − 32v³/3 (ε² = 1), div rankOneField Ψ = 0, IsEquilibrium |
| `ZeroMomentExampleCurrent` | λ = 16εv/F, λ = dλ = 0 on Γ, V = e_z on Γ, d(Vλ)(w) = 32ε w₂ on Γ |
| `ZeroMomentExampleQuartic` | iteratedFDeriv on the diagonal = iterated directional derivative; D⁴(εv²)[d⁴] = 6ε(D²v[d,d])² |
| `ZeroMomentExampleMoments` | HasPhysicalMoments with E = 1/4, λ₀ = γ = 0, m ≡ 1, (α,β) = (4ε,−4ε), quartic ε(4,−2,4/3,−1,1) |
| `ZeroMomentExampleFilling` | rank-zero signature, regular label, extended action, IsAngularFilling, HasCoreData |
| `ZeroMomentExampleMeridian` | `mer x = (R², z)`; `curl rankOneField(g ∘ mer) = ((4t g_tt + g_zz)/t) K`; meridian label ⇒ signed label |
| `ZeroMomentExampleStar` | Taylor star data (`exists_starData`, b = r²/16); `IsStarData.signedSolid` (port of M214's `rankOneGeometry_of_star`) |
| `ZeroMomentExampleChart` | the meridian section is a smooth disk (port of M228's `CoreControlMeridian` and `CoreControlInverse`) |
| `ZeroMomentExampleLeaf` | `LeafRotChart`; toroidal row `(1, 2εt)`, phase, varying strength (Taylor bound `|df| ≤ M|k|`); assembly `IsMeridianLabel.exists_signedSolid` |

Notes for a successor:
- `prim ε v = fun x => ε * v x ^ 2` and `pres p₀ v = fun x => p₀ - 32 * v x ^ 3 / 3` are defeq
  to the witness's `let`s. In modules importing M214/M192, `prim` is ambiguous with
  `FillingExample.prim`. Write `ZeroMomentExample.prim` there.
- check.sh: build `QS.Lib.PressureQuarticStagePuN` alone first. Then run with `LEAN_NUM_THREADS=1`
  and `SW_TIMEOUT=3600`.
- `$TMPDIR` is shared with other sessions; use unique file names.
- Proving `exists_rotChart_of_star` means porting M228's `CoreControlLevel` and `CoreControlLeaf`
  (about 750 lines) from `Axi` to `f`, with the primitive `2εt v` on the leaf. For `ε = -1`, run
  the reparametrization with the weight `-w`.

## INBOX 13:26 (read 13:30)

- PuN exit 137: built `QS.Lib.PressureQuarticStagePuN` alone with `LEAN_NUM_THREADS=1` (OK, 23 s),
  then check.sh with `LEAN_NUM_THREADS=1`.
- M228's charts: the meridian chart was ported (`ZeroMomentExampleChart`). The leaf chart is
  the remaining open lemma, stated in M214's `rotChart` form so that the port applies directly.
