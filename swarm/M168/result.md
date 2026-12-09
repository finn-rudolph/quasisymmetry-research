# M168 result: (N) and its definitions in Lean, written from scratch

Lane M168 (Claude Fable 5.2), 9 December 2026, branch `M168` from 4ae2258. Nothing of the lanes X90 and X92 was read.

**Outcome.** `QS.N` and its definitions are stated; the three witnesses are stated and proved; `lean/check.sh` passes
(`QS.N.proof` is the only new `sorry`). The English text [`lean/statements/N.md`](../../lean/statements/N.md) was
written and committed (a0be1a9) before any Lean (f20dc5e). Level: the witness proofs are checked by Lean; the
faithfulness of the statements is my own reading, internally checked, and waits for the referee.

## Files

The file names are the proposals of `lean/STATEMENTS.md`, kept unchanged. The rows are `draft M168`.

| Lean | File | Source |
|---|---|---|
| `QS.E3`, `cross`, `partialDeriv`, `curl`, `divergence` | `lean/QS/Defs/Space.lean` | `lean/README.md`, Conventions; `N.md`, Definitions |
| `QS.IsClosedCurve`, `tangentLine`, `normalPlane` | `lean/QS/Defs/Curves.lean` | `swarm/M156/composition.tex` §0, first sentence; `lean/README.md`, Conventions (Curves) |
| `QS.IsPair`, `beta`, `IsEllipticAt` | `lean/QS/Defs/Pairs.lean` | `swarm/M156/composition.tex` §0, (eq:pair) and "Ellipticity without ψ" |
| `QS.N` | `lean/QS/Statements/N.lean` | `swarm/M156/composition.tex` §0, Corollary 2, with B C^∞ and without the assumption (T); graph [2f15dd88]; `swarm/M126/BRIEF.md` |
| `QS.N_witness_pair` | `lean/QS/Statements/N_witness_pair.lean` | the brief; `N.md`, Witnesses |
| `QS.N_witness_elliptic` | `lean/QS/Statements/N_witness_elliptic.lean` | the brief (the dropped hypothesis is my choice: `curl B = 0`); `N.md`, Witnesses |
| `QS.N_witness_elliptic_vacuum` | `lean/QS/Statements/N_witness_elliptic_vacuum.lean` | the brief (the user, 8 Dec); `N.md`, Witnesses |

Proof files, all in `lean/QS/Proofs/`: `N.lean` (`sorry`), `N_witness_pair.lean`, `N_witness_elliptic.lean`,
`N_witness_elliptic_vacuum.lean` (proved), `N_witness_lemmas.lean` (shared lemmas), `N_defs.lean` (lemmas on the
definitions, used by no statement).

## The statement

`QS.N`, every definition unfolded: for every `γ : ℝ → E3` and `L : ℝ` such that `0 < L`, γ has the period L, γ is C¹,
γ is injective on `[0, L)` and `γ'(t) ≠ 0` for all t; for every set `N ⊆ E3` and all `B u : E3 → E3` such that N is
open, `γ(ℝ) ⊆ N`, B is C^∞ on N, u is C¹ on N, at every `x ∈ N`: `curl B x = 0`, `div B x = 0`, `div u x = 0`,
`DB(x)(u x) - Du(x)(B x) = 0`, `⟨u x, B x⟩ = 1`, and for every t: `B(γ t) ≠ 0`, `B(γ t) ∈ span{γ'(t)}`,
`u(γ t) ∈ span{B(γ t)}`; for every t: it is false that
`⟨D(B × u)(γ t) v, v⟩ > 0` for all nonzero `v ⊥ γ'(t)`, or `⟨D(B × u)(γ t) v, v⟩ < 0` for all nonzero `v ⊥ γ'(t)`.

## Ambiguities and the readings chosen

Marked **[changes the statement]** where another reading would give a different theorem.

1. **B in C^∞, not C⁶ [changes the statement; decided in the brief].** `QS.N` is Corollary 2 for a smaller class of
   pairs. The C⁶, C² and C¹ forms follow with Weyl's lemma, which is not in this lane.
2. **No hypothesis (T) [changes the statement; decided in the brief].** Corollary 2 says "Assume (T) at h_F ≠ 0";
   `QS.N` is unconditional.
3. **Ellipticity at one point, through β_p [decided in the brief; flagged as asked].** `IsEllipticAt` uses
   `β_p(v, w) = ⟨D(B × u)(p) v, w⟩` on the normal plane, as in "Ellipticity without ψ", and no primitive ψ. The graph
   entry [2f15dd88] and `swarm/M126/BRIEF.md` ask for a definite Hessian of ψ, `dψ = (B × u)·dx`, on the normal planes
   at every point. Where such a ψ exists, `Hess ψ_p = β_p` (the source's remark; not formalized). So `QS.N`, which
   excludes ellipticity at a single point, implies the every-point form, and is the stronger statement.
4. **"Definite".** Read as positive definite or negative definite, and stated on the quadratic form `v ↦ β_p(v, v)`:
   positive on all nonzero normal vectors, or negative on all of them. For a symmetric form this is the usual notion.
   For a pair β is symmetric at every point of N; this is proved (`IsPair.beta_symm` in `N_defs.lean`), from
   `curl (B × u) = [u, B] + (div u) B - (div B) u` (`curl_cross`). For fields that are not a pair β need not be
   symmetric, and the definition then asks definiteness of its symmetric part. In both elliptic witnesses β is
   symmetric at the points of the circle: `curl (B × u)` vanishes there (in the vacuum witness `[u, B]` is a
   multiple of z).
5. **A closed curve is a parametrization.** The source's Γ is a set. In Lean a curve is a pair `(γ, L)` with
   `IsClosedCurve γ L`, the form fixed in `lean/README.md`; Γ is `Set.range γ`, a point of Γ is `γ t`, and the
   tangent line and normal plane are taken at the parameter t (`ℝ γ'(t)` and its orthogonal complement). `QS.N`
   quantifies over all parametrizations of all curves. This is the same as quantifying over curves, because every
   embedded closed C¹ curve has such a parametrization and the conditions depend on γ only through Γ, the point and
   its tangent line. That the tangent line does not depend on the parametrization is standard and not formalized;
   nothing in the definitions needs it.
6. **"Embedded closed C¹ curve".** Read as a C¹ submanifold diffeomorphic to a circle: one loop, with nonvanishing
   velocity. A periodic injective C¹ immersion of a circle is an embedding, so `IsClosedCurve` says exactly this. A
   curve with several components is not covered by the definition; a pair along such a curve restricts to a pair
   along each component, so nothing is lost for (N).
7. **The regularity index k.** The source defines C^k pairs for `k ≥ 2`. `IsPair` takes `k : WithTop ℕ∞` (an
   integer, `∞` or `ω`) and has the field `1 ≤ k`, as the brief decided; for `k = 0` there is no pair. `QS.N` and the
   witnesses use `k = ∞`, so this does not touch them. `IsPair.mono` (`N_defs.lean`): a C^k pair is a C^k' pair for
   `1 ≤ k' ≤ k`. The later Weyl step reads `IsPair 1 γ N B u → IsPair ∞ γ N B u`.
8. **"u ∥ B on Γ".** Read as `u(p) ∈ ℝ B(p)`. With `B(p) ≠ 0` this is linear dependence, and `u·B = 1` then gives
   `u(p) = B(p)/|B(p)|²`; the readings `u × B = 0` and "same direction" give the same pairs.
9. **"B ≠ 0 and tangent to Γ".** Read pointwise on Γ: `B(p) ≠ 0` and `B(p) ∈ T_pΓ` for every p in Γ.
10. **"Vector fields on N".** `B` and `u` are total functions `E3 → E3`, and only their values on N enter (next
    section). N is any open set containing the curve; it need not be connected or a tube.
11. **Signs.** `[u, B] = DB(u) - Du(B)` (Mathlib's `VectorField.lieBracket ℝ u B`), `e₀ × e₁ = e₂`,
    `curl F = (∂₁F₂ - ∂₂F₁, ∂₂F₀ - ∂₀F₂, ∂₀F₁ - ∂₁F₀)`. (N) uses only the vanishing of the bracket and of the curl,
    and definiteness of either sign, so no sign convention changes the statement (`isEllipticAt_swap`: `B × u` and
    `u × B` give the same notion).

## How the Lean represents things

- **Derivatives.** Fréchet derivatives: `fderiv ℝ` for fields, `deriv` for the curve. `partialDeriv F x j i` is the
  i-th component of `fderiv ℝ F x` applied to the j-th basis vector, that is `∂ⱼFᵢ(x)`. C^k on N is
  `ContDiffOn ℝ k · N` with N open. `∞` is `((⊤ : ℕ∞) : WithTop ℕ∞)`, smooth, not analytic.
- **Junk derivatives are excluded by the hypotheses.** `fderiv` is 0 where a function is not differentiable. In
  `IsPair`, `curl`, `divergence` and the bracket are evaluated at points of N only; B is C^k with `1 ≤ k` and u is C¹
  on the open set N, so both are differentiable there. The field `one_le` is what excludes the case `k = 0`, in which
  `curl B = 0` could hold as junk. In `QS.N`, `β` is evaluated at `γ t ∈ N`, where `B × u` is C¹. `deriv γ t` is the
  true derivative because γ is C¹.
- **`IsEllipticAt` outside a pair.** If `B × u` is not differentiable at `γ t` then `β = 0` and the curve is not
  elliptic there. If `γ'(t) = 0` the "normal plane" is all of `E3`; `IsClosedCurve` excludes it.
- **Values off the domain.** Fields are total functions; the conditions constrain them on N only. Because N is open,
  the derivatives at points of N depend only on the restriction to N. Quantifying over total functions is the same
  as quantifying over fields on N (extend by 0).
- **No other junk.** The definitions contain no division, inverse, root, logarithm, norm or subtraction in ℕ. The
  witness fields divide by `s = x² + y²`, which is positive on their N; the value `x / 0 = 0` on the z-axis is not
  used.
- **Inner product and cross product.** `inner ℝ v w` on `E3` is `v₀w₀ + v₁w₁ + v₂w₂` (`NWitness.inner_eq`); `cross`
  is Mathlib's `crossProduct` carried to `E3` (`NWitness.cross_eq` gives its components).
- **A name.** In `QS.N` the bound variable `N : Set E3` (the source's letter) shadows the name of the statement
  inside its own body. This is harmless; a referee who prefers another letter can ask for it.

## Witnesses

All three are proved (`lean/check.sh`: `proved`), with the examples of `N.md`: the unit circle
`γ(t) = (cos t, sin t, 0)`, `L = 2π`, N the complement of the z-axis, `s = x² + y²`, `K = (-y, x, 0)`.

- **`QS.N_witness_pair`**: `∃ γ L N B u, IsClosedCurve γ L ∧ IsPair ∞ γ N B u`. Example `B = K/s`, `u = K`.
- **`QS.N_witness_elliptic`** (my choice of the dropped hypothesis: `curl B = 0`): every condition of a C^∞ pair but
  `curl B = 0`, written out; `curl B ≠ 0` at a point of N; the curve is elliptic at **every** point. Example `u = K`,
  `B = ((-y - xz)/s, (x - yz)/s, s - 1)`, an axisymmetric field with a current; `B × u = -∇ψ`,
  `ψ = (s - 1)²/4 + z²/2`; `curl B = (3, 0, 0)` at `(0, 1, 0)`. The statement asks ellipticity at every point, which
  is the stronger form and the notion of [2f15dd88].
- **`QS.N_witness_elliptic_vacuum`** (the brief's candidate, confirmed): every condition of a C^∞ pair but
  `[u, B] = 0`, written out; `[u, B] ≠ 0` at a point of N; the curve is elliptic at a point. Example `B = K/s`,
  `u = K + (xz, yz, 1 - s - z²)`; `[u, B] = (0, -2, 0)` at `(1, 0, 1)`; `β(v, v) = -2v₀² - v₂²` on the normal plane
  at `(1, 0, 0)`. The example is in fact elliptic at every point of the circle (the script below); the statement asks
  one point, as the brief says.

Together the last two say that (N) needs both the vacuum condition and the bracket condition.

The two elliptic witnesses list the remaining pair conditions explicitly, instead of through `IsPair`. That each
list is complete is proved: `N_witness_elliptic.complete` and `N_witness_elliptic_vacuum.complete` derive, from the
witness statement itself, data for which the dropped condition alone gives `IsPair ∞`.

The clauses "`curl B ≠ 0` at a point" and "`[u, B] ≠ 0` at a point" follow from the other clauses once (N) is
proved. They are stated so that each witness says by itself which hypothesis fails.

Exact check of the formulas outside Lean: `swarm/M168/check_witnesses.py` (sympy, 28 checks, output
`check_witnesses.txt`). The worktree has no `.venv`, so it was run from the main checkout:
`cd ~/Code/mhd && swarm/sw run M168 ~/Code/mhd_wt/M168/swarm/M168/check_witnesses.py`.

## Checks of the definitions (proved, `lean/QS/Proofs/`)

- `NWitness.curl_K`: `curl (-y, x, 0) = (0, 0, 2)`; `NWitness.divergence_id`: `div (x, y, z) = 3`;
  `NWitness.cross_single_zero_one`: `e₀ × e₁ = e₂`.
- `curl_cross`: `curl (B × u) = [u, B] + (div u) B - (div B) u` for fields differentiable at the point. So `cross`,
  `curl`, `divergence` and Mathlib's bracket fit together with their signs, in all components.
- `IsPair.curl_cross_eq_zero`, `IsPair.beta_symm`: for a pair, `B × u` is curl-free on N and β is symmetric there, as
  the source says.
- `mem_tangentLine_iff`, `mem_normalPlane_iff`, `isEllipticAt_swap`, `IsPair.mono`.

## What is not stated, and the fit with later use

- Nothing the brief asked for is missing, and no library was lacking.
- Not in this lane, by the brief: Weyl's lemma, the C¹ form of (N), (T).
- Fit: a proof of `QS.N` from (T) gets B in C^∞ and can lower it with `IsPair.mono`; I see no hypothesis that a user
  could not supply. The identification of `β_p` with the Hessian of ψ, needed only to compare with [2f15dd88], is not
  formalized.

## Remarks on the process

- `swarm/sw run` does not work inside a lane worktree: it looks for `.venv` in the worktree. `swarm/sw lean` works.
- The check after the last change to a Lean file (commit 6dd50e8): `lean/check.sh` PASS, output in
  `swarm/M168/check.txt`; `QS.N_witness_pair`, `QS.N_witness_elliptic`, `QS.N_witness_elliptic_vacuum` proved;
  `QS.N` `sorry`.
- Time: 09:54 to 10:19 of the 3 h allowed.
