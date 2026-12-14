# M230 result: `QS.ZeroMoment.trace_core` (companion 09, X156 (3) on the core)

**GAP: none.** `trace_core` is proved with no open lemma. The proof does not assume rigidity
in 10 and does not use the quartic. It holds unchanged when `exists_quartic` returns zero
coefficients.

## Per statement

**`QS.ZeroMoment.trace_core` (`QS/Proofs/ZeroMomentPhysics.lean`): proved.** The proof is
`trace_identity H hη hlam l` (`QS/Proofs/ZeroMomentTrace.lean`). `#print axioms` gives
`propext`, `Classical.choice` and `Quot.sound`. The statement and its consumers are unchanged.
In `ZeroMomentPhysics`, only the theorem's proof, its docstring, the module docstring and one
private import (`QS.Proofs.ZeroMomentTrace`) changed.

The statement is `4 · d/dl (r + w/4) = Vλ(η l)`, i.e. `4E' = Vλ`, with:
- `r = x² + y²`, where `x = k'/k` and `y = τ − λ/2` (`Moments.r (xf η) (yf η lam)`);
- `w = k²` (`wf η`);
- `d/dl` along the unit-speed core `η`, so `η' = B(η)`;
- `Vλ = dλ(V)`, `V = T × κ` (`Moments.Vlambda`).

`swarm/sw lean-pressure M230 check.sh` (cores 8-11, 4096 MB scope) **passes** on commit
`e5b755f`, exit 0. The Lean files there are those of `a8dc307`.
- Hashes: 173 rows, 131 frozen.
- Forbidden constructs: 0 hits.
- Build: exit 0.
- Axioms: 10040 declarations checked.

Status table for the consumers:

| Proof | Named `sorry` dependencies |
|---|---|
| `QS.ZeroHessianMoments.proof` | `QS.ZeroMoment.first_moment`, `QS.ZeroMoment.second_moment` (was three, with `trace_core`) |
| `QS.ZeroHessianCircle.proof` | `QS.PeriodicMoment.IsMixedArcState.false_of_place_mw`, the same two |

No new open lemmas. Every lemma in the new modules is sorry-free, including the extension
below.

## The proof (new modules, prefix `ZeroMomentTrace`)

Notation:
- `β = D_B B = DB·B` (`fieldAccel`), `ζ = ⟨β, B⟩`, `F = |B|²`;
- `(T, N, L)` is the Frenet frame of `η`, with `k`, `τ` its curvature and torsion;
- `λ` is the constant value of `parallelCurrentCoeff` on `Γ`.

1. **`β` is a gradient** (`ZeroMomentTraceField`). By force balance, `β = ∇(F/2 + p)` on all of
   `U` (`inner_fieldAccel`, `fieldAccel_eq_gradient`). Hence `Dβ` is self-adjoint
   (`inner_fderiv_fieldAccel_symm`). Also on `U`:
   - `Dβ u = D²B(u, B) + DB(DB u)` (`fderiv_fieldAccel_apply`);
   - `tr D²B(v, ·) = d(div B)(v) = 0` (`traceCLM_fderiv_divergence_free`);
   - `tr Dβ = tr (DB)²` (`traceCLM_fderiv_fieldAccel`).
2. **Exact identity on `U`** (`ZeroMomentTraceCore.laplacian_accel_field`). Fix any oriented
   orthonormal frame `u ∈ {t, n, t × n}` and let `ΔB = Σ_u D²B(u, u)`. Then

   `Σ_u D²ζ(u, u) = d(tr (DB)²)(B) + d(Σ_u |DB u|²)(B) + 2 Σ_u ⟨DB DB u, DB u⟩ + ⟨β, ΔB⟩`.

   The first term comes from the third-order symmetry `⟨D²β(u, u), B⟩ = ⟨D²β(B, u), u⟩`
   (`inner_fderiv_fderiv_symm`, by step 1) and from `tr Dβ = tr (DB)²`.
3. **`ζ` is cubic** (`Setting.fderiv_fderiv_accel_field`). `ζ = BF/2` and 06 gives
   `|BF| ≤ C·dist³`, so `D²ζ = 0` at every core point (M229's `cubic_fderiv_fderiv`). The left
   side of step 2 therefore vanishes on `Γ`.
4. **Frame data on the core** (`ZeroMomentTraceCore`). In `(T, N, L)` the matrix of `DB` is:
   - `DB T = kN` (`fderiv_field_tangent`);
   - `DB N = kT − xN + (λ − τ)L` (M216's `fderiv_field_normal`);
   - `DB L = −τN + xL` (M216's `fderiv_field_binormal`).

   From this, `frame_sums` gives:
   - `tr (DB)² = 2k² + 2x² − 2τ(λ − τ)`;
   - `Σ|DB u|² = 2k² + 2x² + τ² + (λ − τ)²`;
   - `Σ⟨DB DB u, DB u⟩ = −3k²x`.
5. **`⟨β, ΔB⟩ = −Vλ` on the core** (`inner_fieldAccel_laplacian`). This uses
   `Vλ = k(⟨D²B(L, N), L⟩ − ⟨D²B(L, L), N⟩)` (`Vlambda_param`), which comes from
   `λF = ⟨curl B, B⟩`, `curl B = λB` and `dF(L) = 0` on `Γ`. It also uses `tr D²B = 0` and the
   symmetry of `D²B`.
6. **Assembly** (`fderiv_trace_param`, then `ZeroMomentTrace.trace_identity`).
   - Steps 2–5 give `d(tr (DB)² + Σ|DB u|²)(B) = 6k²x + Vλ`.
   - Along `η`, `tr (DB)² + Σ|DB u|² = 4k² + 4x² + (2τ − λ)² = 4r + 4w = 4E + 3w`
     (`traceSq_param`, `frobFrame_param`).
   - With `w' = 2kk' = 2k²x`, this gives `4E' = 6k²x + Vλ − 3w' = Vλ`.

## Reusable field identities for the two moment equations

Everything is exact on `U` unless the row says "core". Core rows need only `Setting`.

| Identity | Lemma (module) |
|---|---|
| `β = ∇(F/2 + p)`; `Dβ` self-adjoint | `fieldAccel_eq_gradient`, `inner_fderiv_fieldAccel_symm` (TraceField) |
| `Dβ u = D²B(u, B) + DB DB u`; `tr Dβ = tr (DB)²`; `tr D²B(v, ·) = 0` | `fderiv_fieldAccel_apply`, `traceCLM_fderiv_fieldAccel`, `traceCLM_fderiv_divergence_free` (TraceField) |
| `Σ_u D²ζ(u, u) = d(tr (DB)² + Σ|DB u|²)(B) + 2Σ⟨DB DB u, DB u⟩ + ⟨β, ΔB⟩` | `laplacian_accel_field` (TraceCore) |
| `B × β = |B|³ V` | `cross_field_fieldAccel` (TraceCurrent) |
| `ΔB = −curl curl B`; `curl J = λJ + ∇λ × B + curl G`, with `G = F⁻¹ B × ∇p` (`pressureCurrent`) | `laplacianFrame_eq`, `curl_curl_field` (TraceCurrent) |
| `⟨β, ΔB⟩ = −|B|³Vλ − λ²⟨β, B⟩ − λ⟨β, G⟩ − ⟨β, curl G⟩` | `inner_fieldAccel_laplacianFrame` (TraceCurrent) |
| core: `G`, `DG`, `D²G` vanish; `⟨β, B⟩` and `d⟨β, B⟩` vanish | `Setting.flat_pressureCurrent`, `Setting.flat_accel_field` (TraceCurrent) |
| core: `⟨β, ΔB⟩ + |B|³Vλ` vanishes to first order | `Setting.flat_accel_laplacianFrame` (TraceCurrent) |
| core: `d⟨β, ΔB⟩(v) = −d(Vλ)(v) − 3Vλ⟨β, v⟩ = −d(Vλ)(v) − 3k⟨N, v⟩Vλ` | `Setting.fderiv_inner_accel_laplacianFrame`, `fderiv_inner_accel_laplacianFrame_param` (TraceCurrent) |
| core: `D²ζ = 0`; the matrix of `DB` in `(T, N, L)` | `Setting.fderiv_fderiv_accel_field`, `fderiv_field_tangent` (TraceCore) |
| general calculus | `traceCLM`, `curlCLM`, `hasFDerivAt_curl`, `hasFDerivAt_divergence`, `fderiv_fderiv_inner`, `inner_fderiv_fderiv_symm`, `trace_frame_eq`, `frobenius_frame_eq` (TraceCalculus); `curl_congr`, `curl_add`, `curl_smul`, `sum_frame_bilin`, `curlCLM_comp_curlCLM` (TraceCurl) |

**How this feeds X156 (8).** In this route, X156 (4)/(8) is the transverse derivative of
`laplacian_accel_field` at a core point. Its last term is now explicit,
`fderiv_inner_accel_laplacianFrame_param`:
- With `v = V`: `V⟨β, ΔB⟩ = −V²λ`, because `⟨N, V⟩ = 0`. This is the `V²λ` of the first row.
- With `v = Z = W − mV`, where `W = N/k`: `Z⟨β, ΔB⟩ = −ZVλ − 3Vλ`, because `⟨N, Z⟩ = 1/k`.

What the moment lanes still need, in this route (I did not formalize either):
- **(a) The left side.** The transverse derivative `Σ_u D³ζ(v, u, u)`. This is the cubic part of
  `BF`, X156's `VΔξ` and `ZΔξ`, and it is where the quartic of `Ψ` enters.
- **(b) The rest of the right side.** The transverse derivative at the core of
  `d(tr (DB)² + Σ|DB u|²)(B) + 2Σ⟨DB DB u, DB u⟩`, written in `E`, `S`, `m`, `w`, `x`, `y`. This
  needs transverse `D²B` on the core (X156 (2)) and the third-order symmetry of step 2 one order
  higher.

## Where the route departs from the source

- **Working with `B`, not `T`.** X156 (3) computes with `T`, `f = log|B|`, `ξ = Tf` and `Δξ`.
  Here the computation uses `B` itself.
  - `β = D_B B` is an exact gradient (of `F/2 + p`), which gives the self-adjointness.
  - `ζ = ⟨β, B⟩ = BF/2` takes the role of `ξ`. Since `ζ` is cubic, its whole Hessian vanishes on
    `Γ`; X156 only needs `Δξ = O₁`.
- **The second-order frame X156 (2) is not needed for the trace.** Third derivatives of `B`
  cancel through the symmetry of `D²β` and `div B = 0`. Only two things enter: the first-order
  frame (`DB` on `Γ`) and the two combinations of `D²B` in `Vlambda_param`. This corrects
  M216's estimate that (3) needs (2).
- **Normalization.** The frozen theorem's normalization is used unchanged: `d/dl` along the
  unit-speed core, `E = r + w/4`, `V = T × κ` (so `|V| = k`). It agrees with X156 (3),
  `4E' = Vλ`.

## Hypotheses actually used

`trace_core` uses these parts of `Setting`:
- `IsEquilibrium`, `Γ ⊆ U` and `|B| = 1` on `Γ`;
- `∇p = 0` on `Γ`;
- `λ` constant on `Γ` (`hlam`) and `k > 0` (`curvature_pos`);
- from 06, only the cubic bound on `|BF|`, plus whatever M216's `frame_core`,
  `fderiv_field_normal` and `fderiv_field_binormal` use.

It does not use:
- the quartic, `Ψ`'s fourth jet, or the `cubic` field of `HasZeroRankData`;
- `linear_return`, or the `Ψ`, `A` and Boozer parts of the estimates;
- anything from 10.

The current extension (TraceCurrent) also uses the cubic bound on `‖dp‖`.

## Proposed changes to frozen statements

None.

## What I noticed

- **A core identity.** On the core, `tr (DB)² − |DB|² = −λ²`. This follows from the frame matrix.
- **An independent check of step 5.** At core points `inner_fieldAccel_laplacianFrame` gives
  `⟨β, ΔB⟩ = −Vλ`, because there `|B| = 1`, `⟨β, B⟩ = 0`, `G = 0` and `curl G = 0`. This agrees
  with the frame computation `inner_fieldAccel_laplacian`, which goes a different way.
- **`innerSL` and `simp`.** In this module setup, `simp only [innerSL_apply_apply]` does not
  rewrite `innerSL ℝ a b` to `inner ℝ a b` on `E3`, but `exact` accepts the two as defeq. So
  `FlatTwo.bilin_right (innerSL ℝ : E3 →L[ℝ] E3 →L[ℝ] ℝ) ha hb` closes a goal about
  `fun z => inner ℝ (a z) (b z)` directly.
- **Duplication.** `Setting.cubic_bound` (TraceCurrent) repeats the bound-extraction argument
  of `Setting.fderiv_fderiv_accel_field` (TraceCore) and of M229's `Setting.exists_cubic_bounds`.
  A later cleanup can merge them.
