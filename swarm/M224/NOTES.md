STATUS 13:40 | now: full check.sh running (LEAN_NUM_THREADS=1 after building PressureQuarticStagePuN alone, per ORCH) | since last: exists_signedLabel proved from the open meridian PDE lemma exists_meridianLabel (cylindrical current formula for axisymmetric primitives, ZeroMomentExampleMeridian); INBOX 13:26 read | next: check.sh to PASS, then work toward exists_signedSolid (star-shaped levels from the Hessian), result.md
# M224 notes

## State (13:25)

`QS.ZeroHessianMoments_witness.proof` (`lean-pressure/QS/Proofs/ZeroHessianMoments_witness.lean`)
builds. It uses exactly two named `sorry` lemmas:

- (13:40) `exists_meridianLabel : ∃ D f, IsMeridianLabel D f` in `ZeroMomentExampleMeridian` —
  X154 (88) at k = 2 in `(t, z) = (R², z)`: `4t ∂ₜₜ(f²) + ∂zz(f²) = 16 t f` on an open `D ∋ (1,0)`
  in `t > 0`, `f` smooth, `f(1,0) = 0`, `df(1,0) = 0`, `D²f(1,0)(a,b) = a₁b₁/2 + 2a₂b₂`. It gives
  `exists_signedLabel` with `v = f ∘ mer` (proved).
- formerly open, now proved: `exists_signedLabel : ∃ W v, IsSignedLabel W v` — X154 (87)–(89) at k = 2. `IsSignedLabel`
  records: open rotation-invariant `W ⊇ Γ` in `q > 0`; `v` smooth and rotation invariant;
  `curl (rankOneField (v²)) = 16 v K` on `W`; on `Γ`: `v = 0`, `dv = 0`,
  `D²v(w₁,w₂) = 2(⟨x,w₁⟩⟨x,w₂⟩ + w₁₂ w₂₂)`.
- `exists_signedSolid h : ∃ W b, W ⊆ W₀ ∧ SignedSolid v W b ∧ ∀ ε = ±1, SignedCharts v W b ε` —
  the small solid (open solid torus, image `(0,b)`, regular, compact connected leaves, enclosed,
  shrinking) and per-leaf primitive representations with the rotation as angular orbit.

Proved modules (all new, namespace `QS.ZeroMomentExample`):

| module | content |
|---|---|
| `ZeroMomentExampleLabel` | the two structures and the two open lemmas |
| `ZeroMomentExampleCircle` | η = (cos, sin, 0): Frenet data (k = 1, N = −η, L = e_z, τ = 0), closed curve, range Γ |
| `ZeroMomentExampleField` | B = rankOneField(εv²): smooth, B·K = 1, B = K on Γ, rotation equivariance (gradient_rot, cross_rot) |
| `ZeroMomentExampleBalance` | curl B = 16εvK, force balance with p = p₀ − 32v³/3 (ε² = 1), div rankOneField Ψ = 0 for any C² Ψ off the z-axis, IsEquilibrium |
| `ZeroMomentExampleCurrent` | λ = 16εv/F, λ = dλ = 0 on Γ, V = e_z on Γ, d(Vλ)(w) = 32ε w₂ on Γ |
| `ZeroMomentExampleQuartic` | iteratedFDeriv on the diagonal = iterated directional derivative; D⁴(εv²)[d⁴] = 6ε(D²v[d,d])² where v = dv = 0 |
| `ZeroMomentExampleMoments` | HasPhysicalMoments with E = 1/4, λ₀ = γ = 0, m ≡ 1, (α,β) = (4ε,−4ε), quartic ε(4,−2,4/3,−1,1) |
| `ZeroMomentExampleFilling` | rank-zero signature, regular label, extended action, IsAngularFilling, HasCoreData |
| `ZeroMomentExampleMeridian` | `mer x = (R², z)`; `curl rankOneField(g ∘ mer) = ((4t g_tt + g_zz)/t) K`; meridian label ⇒ signed label |

Notes for a successor:
- `prim ε v = fun x => ε * v x ^ 2` and `pres p₀ v = fun x => p₀ - 32 * v x ^ 3 / 3` are defeq
  to the witness's `let`s.
- The full `check.sh` needs `SW_TIMEOUT=3600` the first time (whole worktree build).

## INBOX 13:26 (read 13:30)

- PuN exit 137: built `QS.Lib.PressureQuarticStagePuN` alone with `LEAN_NUM_THREADS=1` (OK, 23 s),
  then check.sh with `LEAN_NUM_THREADS=1`.
- M228's meridian and leaf charts (`CoreControl*`, branch M228) are generic in M214's `Axi`
  (primitive polynomial of degree 6 in `z` with coefficient functions of `t`), with label =
  primitive. Not importable as is for 09: our label `v` is a general smooth function from the
  open meridian lemma, the field is `rankOneField(εv²)` (primitive ≠ label), and for `ε = -1` the
  primitive has a maximum on Γ. A follow-up would generalize `IsStar`/`IsBoundary` and the charts
  from `Axi` to a smooth `g(t, z)` with a field primitive `Φ(g)`.
