# M285 result: proof of B3 `QS.InnerFilling`

**No GAP. `QS.InnerFilling.proof` is proved**, with no `sorry` and no named open lemma of its own. Its only
inherited obligation is B1 (`QS.FillingBand.proof`), which is still `sorry` on this branch. Lane M283 has proved
it on branch `M283`. I built the combination locally: with M283's `QS/Proofs/FillingBand.lean` in place,
`#print axioms QS.InnerFilling.proof` gives only `propext`, `Classical.choice` and `Quot.sound` (see Checks). The
new solid-torus argument of `statements/InnerFilling.md` is now checked by the kernel against the frozen
definitions. X316 REVIEW ("B3 / P3") asked for a proof referee for this step.

## Per statement

| Declaration | State | Axioms (`#print axioms`) |
|---|---|---|
| `QS.InnerFilling.proof` (B3) | **proved**, except for the inherited `QS.FillingBand.proof` | `propext`, `sorryAx`, `Classical.choice`, `Quot.sound`; the three standard ones with M283's B1 |
| new `QS.InnerSolid.isOpenSolidTorus_inner` (the solid torus) | proved | `propext`, `Classical.choice`, `Quot.sound` |
| new `QS.SmoothFlow.exists_solIcc_of_compact` (global existence) | proved | the same three |

Files (all new or previously a stub):
- `lean-pressure/QS/Proofs/InnerFilling.lean`: `QS.InnerFilling.proof`. Every field of `IsAngularFilling`
  except the solid is a restriction (`leaf_inner`, `inside_inner`: for `t < t₁` the level and `D_t` do not
  change).
- `lean-pressure/QS/Proofs/InnerFillingSolid.lean`: the solid torus.
- `lean-pressure/QS/Lib/SmoothFlowBand.lean`: general ODE lemmas, on top of lane M198's `QS/Lib/SmoothFlow*.lean`.

The bridge imports only the frozen statement, `QS.Proofs.FillingBand` (B1), the M198 flow library,
`QS.Lib.Vector3` (for `contDiffOn_gradient`) and Mathlib. It does not import `QS.Proofs.AngularRigidity`, as plan §5
requires.

## GAPs

None. Each step of the English proof went through as written:
- the compact bands `D_b \ int D_{a/2}`;
- existence of the flow while the label stays in `(0, c)`;
- smoothness;
- `h` is a diffeomorphism `(0, t₁) → (0, c)`;
- the map is the identity near `Γ`;
- the restriction of the remaining fields;
- nonconstant profiles.

## Where the route departs from the source

1. **Direction of the diffeomorphism.** The English builds `U₁ → U`, `x ↦ Φ_{h(s x) - s x}(x)`. I build its
   inverse `down : U → U₁`, `x ↦ Φ_{-(s x - dn (s x))}(x)` (backward flow, `dn = h⁻¹`), and the identity on `Γ`.
   Its inverse is `upMap`, the English map. The parametrization of `U₁` is `down ∘ F` for the given `F` of `U`
   (`isOpenSolidTorus_of_map`). This way no 3D inverse function theorem is needed. The derivative of `down` is
   invertible because `upMap ∘ down = id` near `x` (chain rule, then finite dimension). Both maps are smooth.
2. **The label map.** `up t = t + (c - t₁) χ t` with `χ t = smoothTransition ((t - t₁/3)/(t₁/3))` on all of ℝ.
   It is the identity for `t ≤ t₁/3`, equals `t + c - t₁` for `t ≥ 2t₁/3`, and has `up' ≥ 1`, so it is an
   increasing bijection of ℝ. Its inverse `dn` is smooth by Mathlib's `Homeomorph.contDiff_symm_deriv`
   (`exists_reparam`). This is the English `h`, with the bump in `(t₁/3, 2t₁/3)`.
3. **No global flow object.** `timeMap W Ω τ x` is the value at `τ` of a chosen solution on `[0, τ]`. Uniqueness
   (M198's `eqOn_Icc_of_ode`) identifies it with any solution (`timeMap_eq`). `contDiffAt_timeMap` gives
   smoothness of `x ↦ timeMap W Ω (T x) x` for smooth `T ≥ 0`: M198's `flow_smooth` along the trajectory from
   `x₀`, then uniqueness. Backward flow is the flow of `-W` (`IsSolIcc.reverse` gives the inverse relations).
4. **Global existence** (`exists_solIcc_of_compact`, general). Suppose `f` grows at unit rate along `W` and the
   band `f x ≤ f ≤ f x + T` of `Ω` is compact. Then the solution from `x` exists on `[0, T]`. Proof: a uniform
   local time on the compact band, from M198's `exists_local_flow` and `IsCompact.induction_on`, then induction
   with `IsSolIcc.concat`. It is applied to `(W, s)` and to `(-W, -s)` (`Band.fwd_sol`, `Band.bwd_sol`).

## Proposed changes to frozen statements

None.

## What I noticed

- **What B3 takes from B1:**
  - `J = (0, c)`, used for `I₁`, for the bands, and for `a/2 ∈ J`;
  - `V` open;
  - leafwise pressure, the only use of the MHD argument;
  - `IsEquilibrium U B p`, which also follows directly from `IsMagnetohydrostatic` and `nonzero`.
- **The variation hypothesis is used only for the field `angular`** (nonconstant profiles). For every attained
  `t₁`, the solid, label, enclosure and shrinking fields of the strict sublevel hold without it.
- **Stronger conclusion.** The parametrization of `U₁` is `down ∘ F`, and `down` is the identity on `D_{t₁/3}`.
  So the new solid parametrization agrees with the given one near the axis.
- **Reusable lemmas:**
  - `QS/Lib/SmoothFlowBand.lean`: `IsSolIcc` with `mono`, `unique`, `reverse`, `first_integral` and `concat`;
    `timeMap`, `timeMap_eq`, `exists_uniform_local`, `exists_solIcc_of_compact` and `contDiffAt_timeMap`. These
    are global flows along a function with compact bands, general `E`.
  - In `InnerFillingSolid.lean`:
    - `isOpenSolidTorus_of_map`: a smooth bijection with invertible derivative carries `IsOpenSolidTorus`;
    - `Band` with `fwd_sol`/`bwd_sol`: flows of `±∇s/|∇s|²` on a regular band with compact bands;
    - `band_of_filling`: compact bands of a quasisymmetric filling from its enclosure condition;
    - `exists_reparam`.
- **`open Classical in`** is used for the two `if` definitions `down` and `upMap`. `check.py`'s filter accepts
  it, and several files under `QS/` use it. M283 avoided it with an indicator.
- The brief names `LevelMap` and `JointBoozerFamily` as candidates for reuse. I did not need them: the flow route
  needs only the M198 library.

## Checks

The proof-writer checks of `lean-pressure/README.md` (Proof checks, step 1), at `36acac6`, with cores 0-1 and a
4 GB scope:

```sh
swarm/sw lean-pressure M285 lake build QS.Proofs.InnerFilling QS.Proofs.InnerFilling_witness
swarm/sw lean-pressure M285 lake lean scratch/M285.lean   # #print axioms of the three declarations above
```

- Both targets and their new dependencies `QS.Lib.SmoothFlowBand` and `QS.Proofs.InnerFillingSolid` build from
  the cache. My files produce no warnings. Each new module elaborates in about 2-4 s.
- The forbidden-construct filter of `check.py` (`check.forbidden`) on the three files: no hits.
- **Combination with B1:** I temporarily replaced `QS/Proofs/FillingBand.lean` by
  `git show M283:lean-pressure/QS/Proofs/FillingBand.lean`, rebuilt `QS.Proofs.InnerFilling` and printed the
  axioms. `QS.InnerFilling.proof` depends on `propext`, `Classical.choice` and `Quot.sound` only. I then restored
  the file; it is not committed here. M283 changes only that file, so the merge does not conflict with this
  branch.
- No frozen file was edited. This branch changes only the three Lean files above and `swarm/M285/`.
- I did not run the full `check.sh`: the brief rules out a local clean build, because of the 52 stale heavy
  targets. That run is the orchestrator's batch check (Proof checks, step 3).
