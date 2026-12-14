# M243 result: transverse derivative of the core trace identity (companion 09, part (b))

**GAP: none.** Part (b) of [M230's list](../M230/result.md#reusable-field-identities-for-the-two-moment-equations)
is proved in Lean with no open lemma, for both directions `V` and `Z = W - mV`, in any fixed
oriented orthonormal frame `(t, n, t × n)`:

- `transverse_first`: `dΩ(V) = -8 S''`;
- `transverse_second`: `dΩ(W - mV) = -8 𝒯'`, with the constants of 09
  (`Moments.T E (2E² - λ²E/2) λ (λ - γ/2) w x y m`).

Here `Ω = omegaFrame B t n = d(tr (DB)²)(B) + d(Σ_u |DB u|²)(B) + 2 Σ_u ⟨DB DB u, DB u⟩`. This is
M242's `traceRest B t n`, the same expression; both definitions are `@[expose]`, so
`traceRest B t n = omegaFrame B t n` holds by `rfl`. These are exactly the two identities M242's
`first_moment_of_traceRest` and `second_moment_of_traceRest` take as hypothesis `hb` (see the
INBOX of 17:11). With them, `first_moment` and `second_moment` follow, up to the import issue in
"What I noticed". The two consumers and every existing module are unchanged.

`swarm/sw lean-pressure M243 check.sh` (cores 14-15, 4096 MB scope) **passes**, exit 0, on commit
`c7b0053`, the last Lean commit:
- Hashes: 174 rows, 136 frozen, 659 project files.
- Forbidden constructs: 0 hits.
- Build: exit 0; 59 declarations use `sorry`, none in the `MomentTransverse` modules.
- Axioms: 11673 declarations checked.

The status of 09 and 11 is unchanged: `QS.ZeroHessianMoments.proof` and
`QS.ZeroHessianCircle.proof` still depend on `first_moment` and `second_moment`, which are left
for the integration step.

## Per statement

No frozen statement was assigned for a full proof. `QS.ZeroMoment.first_moment` and
`QS.ZeroMoment.second_moment` (`QS/Proofs/ZeroMomentPhysics.lean`) are unchanged and still
`sorry`; the brief said not to edit them. This lane adds no open lemma: every declaration in the
six new modules is proved.

The main public theorems (namespace `QS.ZeroMoment`):

| Theorem (module) | Statement at `η l` (`V = kL`, `W = N/k`, `w = k²`, `y = τ - λ/2`) | Hypotheses |
|---|---|---|
| `transverse_first` (Rows) | `fderiv ℝ (omegaFrame B t n) (η l) (Moments.V B (η l)) = -8 * deriv (deriv (Moments.S E (xf η) (yf η lam))) l` | `H`, `hη`, `hlam`, `hE` of `first_moment`; `‖t‖ = ‖n‖ = 1`, `⟨t, n⟩ = 0` |
| `transverse_second` (Rows) | `fderiv ℝ (omegaFrame B t n) (η l) (Moments.W η l - m l • Moments.V B (η l)) = -8 * deriv (Moments.T E (2 * E ^ 2 - lam ^ 2 * E / 2) lam (lam - γ / 2) (wf η) (xf η) (yf η lam) m) l` | `H`, `hη`, `hlam`, `hγ`, `hE`, `hm` of `second_moment` (in its exact form, `hγ` on `Γ` via `normalField`); frame as above |
| `omega_first`, `omega_second` (Rows) | the same, inside the section; `omega_second` takes `hγ` along `η` as `dλ(W) = γ` | |
| `second_frame_tangent` (Second) | `D²B(T, T)`, `D²B(T, N)`, `D²B(T, L)` in `(T, N, L)` | `H`, `hη`, `hlam` |
| `second_frame_normal` (Normal) | `D²B(N, N)`, `D²B(N, L)`, `D²B(L, L)` in `(T, N, L)`, in `k, x, x', x'', τ, τ', τ'', λ, dλ(N)` | `H`, `hη`, `hlam` |
| `fieldAccel_frame_param` (Normal) | `Dβ T`, `Dβ N`, `Dβ L` for `β = D_B B` | `H`, `hη`, `hlam` |
| `fderiv_lapAccel_param` (Omega) | `d(Σ_u D²ζ(u, u))(v) = dΩ(v) - d(Vλ)(v) - 3Vλ k⟨N, v⟩` | `H`, `hη`, frame |

Smaller reusable lemmas:
- `inner_fderiv_fderiv_fieldAccel_symm`: `⟨D²β(a, b), c⟩ = ⟨D²β(c, a), b⟩` on `U`.
- `Setting.curlCLM_fderiv_fderiv`: `d(curl B)(a) = λ DB a + dλ(a) B` on `Γ`.
- `hasDerivAt_fderiv_curve`: `(DX u)' = D²X(T, u) + DX u'` along `η`.
- `fderiv_omegaFrame_curve`: `dΩ(v) = (dΦ(v))' - dΦ(v') + dΦ(DB v) + 2 dΦ₃(v)` along `η`.
- `sqFrame_param`: `Φ = 4E + 3w` on the core.
- `sqFrame_V_eq`: `dΦ(V) = -8S' - 6(wτ)'`.
- `cubeFrame_V_eq`: `dΦ₃(V) = 3(wτ)''`.
- `sqFrame_W_eq`, `cubeFrame_W_eq`: the `W` rows.
- `energy_relations`: `E' = 0` and `E'' = 0`, written out in `x, τ, k`.
- `jets_smooth`: smoothness of `k, x, x', x'', τ, τ', τ'', w` (Jets).

New modules, all under `lean-pressure/QS/Proofs/`:
- `MomentTransverseOmega.lean`: definitions `omegaFrame`, `sqFrame`, `cubeFrame`, `lapAccel`; the
  commutation along `η`; the link to M230's trace identity.
- `MomentTransverseJets.lean`: jets of the curve.
- `MomentTransverseSecond.lean`: the mixed second-order frame `D²B(T, ·)`.
- `MomentTransverseNormal.lean`: `Dβ` on the core, the `D²β` symmetry, `d(curl B)` on `Γ`, and
  the transverse second-order frame.
- `MomentTransverseSums.lean`: frame sums of `dΦ`, `dΦ₃` and their values along `V` and `W`.
- `MomentTransverseRows.lean`: the two evaluations and the consumer-shaped statements.

None of them imports `ZeroMomentPhysics` or `ZeroMomentTransport`, so the consumer module can
import them without a cycle.

### How the consumers follow (for the integrator)

Take `t = deriv η l` and `n = Frenet.normal η l`, with:
- `ht := hη.norm_deriv H.unit l`;
- `hn := Frenet3.norm_normal (H.curvature_pos hη) l`;
- `htn := Frenet3.inner_tangent_normal (H.contDiff_param hη) (hη.norm_deriv H.unit) (H.curvature_pos hη) l`.

Any fixed frame works. Then

```lean
first_moment H hη hlam hE hm hQ l :=
  MomentForcing.first_moment_of_traceRest H hη hQ l ht hn htn
    (transverse_first H hη hlam hE ht hn htn l)          -- traceRest = omegaFrame by rfl
second_moment H hη hlam hγ hE hm hQ l :=
  MomentForcing.second_moment_of_traceRest H hη hQ l ht hn htn
    (transverse_second H hη hlam hγ hE hm ht hn htn l)
```

The exact argument lists of M242's lemmas are theirs; only `hb` comes from here. I did not compile
this composition, since M242's modules are not on this branch.

## The proof

Notation: `x = k'/k`, `τ`, `y = τ - λ/2`, `w = k²` along `η`; `(T, N, L)` is the Frenet frame;
`Φ = tr (DB)² + Σ|DB u|²` (`sqFrame`); `Φ₃ = Σ⟨DB DB u, DB u⟩` (`cubeFrame`).

1. **Commute with `B` along the core** (`fderiv_omegaFrame_curve`). For a curve field `v(l)`, at `η l`:
   - `d(dΦ(B))(v) = (dΦ(v))' - dΦ(v') + dΦ(DB v)`, by the symmetry of `D²Φ` and `B = T` on `η`;
   - so `dΩ(v) = (dΦ(v))' - dΦ(v') + dΦ(DB v) + 2dΦ₃(v)`.
   - For `V = kL` we have `V' = DB V` (`omega_V_param`).
   - For `W = N/k` we have `DB W - W' = 2T - (2y/w)V` (`omega_W_param`).
2. **The second-order frame of `B` on the core.**
   - Mixed terms (`second_frame_tangent`): `D²B(T, u) = (DB u)' - DB u'` along `η`, from the
     first-order frame (`fderiv_field_tangent/normal/binormal`).
   - Transverse terms (`second_frame_normal`), nine components. The `T` components come from the
     curl rows: `d(curl B)(a) = λ DB a + dλ(a) B`, since `G` and `DG` vanish on `Γ`. The `N`
     components come from `D²ζ = 0` (06) via `⟨D²β(a, b), T⟩ = ⟨D²β(T, a), b⟩` and
     `D²β(T, a) = (Dβ a)' - Dβ a'`. Here `Dβ` comes from `Dβ u = D²B(u, B) + DB DB u`
     (`fieldAccel_frame_param`). The `L` components come from `d(div B) = 0` and the axial curl
     row (`dλ(N)` enters `D²B(N, N)` only).
3. **Frame sums** (`frame_sums_deriv`, `fderiv_sqFrame_V/W`, `fderiv_cubeFrame_V/W`). `dΦ(v)`
   and `dΦ₃(v)` are polynomials in the components of `DB` and `D²B(v, ·)`, and `v = N, L` gives
   explicit curve expressions.
4. **Rows.** With constant energy (`hE`, `r = E - w/4`, giving `E' = E'' = 0`) we get:
   - `dΦ(V) = -8S' - 6(wτ)'` and `dΦ₃(V) = 3(wτ)''`. So `dΩ(V) = (dΦ(V))' + 2dΦ₃(V) = -8S''`.
   - With `dλ(W) = γ` and `m' = 2y/w`, the `W` row combines with the `V` row into `-8𝒯'`.

   The polynomial identities were found and checked in sympy (`swarm/M243/sym/`); in Lean they are
   `linear_combination` with explicit multiples of the energy relations.

## Where the route departs from the source

- **Commuting with `B` instead of transverse derivatives of curve quantities.** X156 (4)–(6) works
  with `T`, `f = log|B|`, `ξ = Tf`. It evaluates `VE`, `ZE` through the transverse derivatives (5)
  of `log k`, `x`, `y`, extended off the core, which come from the frame (2) and the brackets. Here
  `Ω` is an explicit field expression in `B`, differentiated at a core point in a fixed frame. The
  transverse derivative is moved past `B` along `η` (step 1). Then only curve derivatives and the
  second-order frame of `B` at the core enter. No extension of `k, x, y, m` off the core is used;
  `m` enters only as a function of `l`.
- **The second-order frame from `D²ζ = 0`.** X156 (2) gives the transverse `D²B` from its own
  expansion. Here it is derived from four facts: the curl rows, `div B = 0`, the cubic flatness of
  `ζ = ⟨D_B B, B⟩` (06), and the third-order symmetry of `D²β` (`β` a gradient). I did not compare
  it term by term with X156 (2). Two checks come out of the same data, `k·dλ(L) = 4E'` (M230's
  trace identity) and `Φ = 4E + 3w`, and both rows reproduce X156's `-8S''` and `-8𝒯'`.
- **General energy.** The `V` row holds before using constant energy as
  `dΩ(V) = -8S'' - 4λE''` (sympy; the Lean statement uses `hE`).

## Hypotheses actually used

- **`transverse_first`** uses `Setting`, `IsAxisParam`, constant `λ` on `Γ`, and `hE`. From
  `Setting` it uses:
  - `IsEquilibrium`;
  - `|B| = 1` on `Γ` and `k > 0`;
  - smoothness of `η`;
  - `G = DG = 0` on `Γ` (`flat_pressureCurrent`);
  - `D²ζ = 0` on `Γ` (`fderiv_fderiv_accel_field`).

  It does not use `hm`, `hQ`, `Vλ = 0`, or any quartic.
- **`transverse_second`** uses these plus `hγ` and `hm`; not `hQ`.
- Neither uses M242's results; part (a) and part (b) are independent.

## Proposed changes to frozen statements

None.

## What I noticed

- **Import cycle for the final wiring (not mathematical).**
  - M242's `MomentForcingTrace` imports `ZeroMomentTransport`, for `binormal_current`: `Vλ = 0`.
  - `ZeroMomentTransport` imports `ZeroMomentPhysics`, for `trace_core`.
  - So `first_moment`/`second_moment` cannot be proved in place in `ZeroMomentPhysics` by calling
    `first_moment_of_traceRest`.

  Options: move `trace_core` (and `bracket_second_order`) into a module that `ZeroMomentPhysics`
  and `ZeroMomentTransport` both import, or prove the two rows in a downstream module and make the
  consumers' statements re-exports. My modules avoid both `ZeroMomentTransport` and
  `ZeroMomentPhysics`, so they are not part of the cycle.
- **Total derivative.** `dΦ₃(V) = 3(wτ)''` and `dΦ(V) = -8S' - 6(wτ)'`, so the `(wτ)` terms cancel
  in `dΩ(V) = (dΦ(V))' + 2dΦ₃(V)`.
- **Where `dλ` enters.** `G₁ = dλ(N) = k dλ(W) = kγ` appears only in the `L` component of
  `D²B(N, N)`. So the `V` row has no `dλ` at all, and the `W` row only `γ`, through `dΦ(W)`.
  `dλ(L)` is fixed by `k dλ(L) = 4E'` (M230) and does not enter either row.
- **Lean pitfalls.**
  - `set` does not abbreviate hypotheses created after it. Rewriting new hypotheses with `← hdef`
    before `simp` keeps the frame algebra in a few atoms, so `linear_combination` closes each
    component in one step.
  - `HasDerivAt.smul` gives `c x • f' + c' • f x` (in that order).
  - Use the `fun_mul`/`fun_add` forms to avoid Pi-form derivatives.
